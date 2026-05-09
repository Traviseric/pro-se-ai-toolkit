"""
fetch_case_text.py — plumbing helper for citation verification.

Given a citation string, retrieve the verbatim opinion text from the most
reliable free source available and cache it locally. This script DOES NOT
make any judgment about whether the case supports a proposition or a quote
— that's an LLM job. It only fetches.

Sources, in order of preference:
  1. Local cache (re-use prior fetches)
  2. static.case.law (Caselaw Access Project static archive — pre-2018)
  3. CourtListener search API (snippet only, no auth required)
  4. CourtListener opinion API (full text, requires free API key)

Cache layout (configurable via --cache-dir):
  <cache-dir>/
    by_cite/<reporter-slug>/<volume>/<page>.json   raw fetched JSON
    by_cite/<reporter-slug>/<volume>/<page>.txt    plain opinion text
    neutral/<court>/<year>/<num>.json              neutral cites (e.g., 2024 COA 128)
    neutral/<court>/<year>/<num>.txt
    INDEX.json                                     citation -> path map

Usage:
  python fetch_case_text.py "410 U.S. 113"
  python fetch_case_text.py "2024 COA 128"
  python fetch_case_text.py --batch citations.txt
  python fetch_case_text.py "410 U.S. 113" --cache-dir /path/to/_CITATION_SOURCES/saved_sources

Exits 0 on success and prints the path to the .txt file. Exits non-zero on
failure with an error message on stderr.

Environment:
  COURTLISTENER_TOKEN    optional; if set, used for the v4 opinion endpoint
                         to retrieve full text (not just snippets).

This script is part of the pro-se-ai-toolkit:
https://github.com/Traviseric/pro-se-ai-toolkit

⚠️ Not legal advice. See DISCLAIMER.md.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


DEFAULT_CACHE_DIR = Path.cwd() / "_CITATION_SOURCES" / "cache"
USER_AGENT = "pro-se-ai-toolkit/1.0 (citation verification helper)"

REPORTER_SLUGS = {
    "P.2d": "p2d",
    "P.3d": "p3d",
    "P.": "p",
    "F.2d": "f2d",
    "F.3d": "f3d",
    "F.4th": "f4th",
    "F.": "f",
    "F. Supp.": "f-supp",
    "F. Supp. 2d": "f-supp2d",
    "F. Supp. 3d": "f-supp3d",
    "U.S.": "us",
    "S. Ct.": "s-ct",
    "L. Ed.": "l-ed",
    "L. Ed. 2d": "l-ed2d",
    "Colo.": "colo",
    "Colo. App.": "colo-app",
    "N.E.": "ne",
    "N.E.2d": "ne2d",
    "N.W.": "nw",
    "N.W.2d": "nw2d",
    "S.E.": "se",
    "S.E.2d": "se2d",
    "S.W.": "sw",
    "S.W.2d": "sw2d",
    "S.W.3d": "sw3d",
    "So.": "so",
    "So.2d": "so2d",
    "So.3d": "so3d",
    "A.": "a",
    "A.2d": "a2d",
    "A.3d": "a3d",
}

PARALLEL_CITE_RE = re.compile(
    r"(?P<vol>\d{1,4})\s+(?P<rep>[A-Za-z][A-Za-z\.\s]*?[A-Za-z\.])\s+(?P<page>\d{1,5})"
)

REGIONAL_RE = re.compile(
    r"^(?P<vol>\d{1,4})\s+(?P<rep>P\.(?:2d|3d)?|F\.(?:2d|3d|4th)?|F\.\s*Supp\.(?:\s*[23]d)?|"
    r"U\.S\.|S\.\s*Ct\.|L\.\s*Ed\.(?:\s*2d)?|N\.E\.(?:2d)?|N\.W\.(?:2d)?|"
    r"S\.E\.(?:2d)?|S\.W\.(?:2d|3d)?|So\.(?:2d|3d)?|A\.(?:2d|3d)?)\s+(?P<page>\d{1,5})$",
    re.IGNORECASE,
)

# Neutral cites — extend for your jurisdiction (e.g., 2024 COA 128 for Colorado App)
NEUTRAL_RE = re.compile(
    r"^(?P<year>\d{4})\s+(?P<court>[A-Z]{2,4})\s+(?P<num>\d{1,4})$",
    re.IGNORECASE,
)


def _http_get(url: str, headers: dict | None = None, timeout: float = 15.0) -> tuple[int, bytes]:
    req = Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urlopen(req, timeout=timeout) as resp:
            return resp.getcode(), resp.read()
    except HTTPError as exc:
        return exc.code, exc.read() if exc.fp else b""
    except URLError as exc:
        raise RuntimeError(f"network error for {url}: {exc.reason}") from exc


def _normalize_reporter(rep: str) -> str:
    rep = re.sub(r"\s+", " ", rep.strip())
    rep = rep.replace(" ", "")
    return {
        "p.": "P.",
        "p.2d": "P.2d",
        "p.3d": "P.3d",
        "f.": "F.",
        "f.2d": "F.2d",
        "f.3d": "F.3d",
        "f.4th": "F.4th",
        "u.s.": "U.S.",
    }.get(rep.lower(), rep)


def _slugify_reporter(rep: str) -> str | None:
    return REPORTER_SLUGS.get(_normalize_reporter(rep))


def _load_index(cache_dir: Path) -> dict:
    idx_path = cache_dir / "INDEX.json"
    if idx_path.exists():
        return json.loads(idx_path.read_text(encoding="utf-8"))
    return {}


def _save_index(cache_dir: Path, idx: dict) -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    (cache_dir / "INDEX.json").write_text(
        json.dumps(idx, indent=2, sort_keys=True), encoding="utf-8"
    )


def _cache_paths_regional(cache_dir: Path, rep_slug: str, vol: str, page: str) -> tuple[Path, Path]:
    base = cache_dir / "by_cite" / rep_slug / vol
    base.mkdir(parents=True, exist_ok=True)
    return base / f"{page}.json", base / f"{page}.txt"


def _cache_paths_neutral(cache_dir: Path, court: str, year: str, num: str) -> tuple[Path, Path]:
    base = cache_dir / "neutral" / court.lower() / year
    base.mkdir(parents=True, exist_ok=True)
    return base / f"{num}.json", base / f"{num}.txt"


def _extract_text_from_static_case_law(payload: dict) -> str:
    parts: list[str] = []
    for op in payload.get("casebody", {}).get("opinions", []) or []:
        text = op.get("text") or ""
        if text:
            parts.append(text)
    return "\n\n".join(parts).strip()


def _try_static_case_law(rep_slug: str, vol: str, page: str) -> dict | None:
    page_padded = page.zfill(4)
    for suffix in ("01", "02", "03"):
        url = f"https://static.case.law/{rep_slug}/{vol}/cases/{page_padded}-{suffix}.json"
        code, body = _http_get(url)
        if code == 200 and body:
            try:
                return json.loads(body.decode("utf-8"))
            except json.JSONDecodeError:
                continue
    return None


def _try_courtlistener_search(citation: str) -> dict | None:
    url = (
        "https://www.courtlistener.com/api/rest/v4/search/?type=o&"
        f"citation={quote(citation)}"
    )
    code, body = _http_get(url, headers={"Accept": "application/json"})
    if code == 200:
        return json.loads(body.decode("utf-8"))
    return None


def _try_courtlistener_opinion(opinion_id: int) -> dict | None:
    token = os.environ.get("COURTLISTENER_TOKEN")
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Token {token}"
    url = f"https://www.courtlistener.com/api/rest/v4/opinions/{opinion_id}/"
    code, body = _http_get(url, headers=headers)
    if code == 200:
        return json.loads(body.decode("utf-8"))
    return None


def _strip_html(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def fetch_regional(citation: str, cache_dir: Path, force: bool = False) -> dict:
    m = REGIONAL_RE.match(citation.strip())
    if not m:
        raise ValueError(f"not a regional reporter cite: {citation!r}")
    vol, rep, page = m.group("vol"), m.group("rep"), m.group("page")
    rep_slug = _slugify_reporter(rep)
    if rep_slug is None:
        raise ValueError(f"unknown reporter: {rep!r}")

    json_path, txt_path = _cache_paths_regional(cache_dir, rep_slug, vol, page)
    if not force and txt_path.exists():
        return {
            "citation": citation,
            "source": "cache",
            "json_path": str(json_path) if json_path.exists() else None,
            "text_path": str(txt_path),
            "size": txt_path.stat().st_size,
        }

    payload = _try_static_case_law(rep_slug, vol, page)
    if payload is not None:
        text = _extract_text_from_static_case_law(payload)
        if text:
            json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
            txt_path.write_text(text, encoding="utf-8")
            idx = _load_index(cache_dir)
            idx[citation] = {"text_path": str(txt_path), "source": "static.case.law"}
            _save_index(cache_dir, idx)
            return {
                "citation": citation,
                "source": "static.case.law",
                "json_path": str(json_path),
                "text_path": str(txt_path),
                "size": len(text),
            }

    cl = _try_courtlistener_search(citation)
    if cl and cl.get("count", 0) > 0:
        wanted = re.sub(r"\s+", "", citation.lower())
        result = None
        for r in cl["results"]:
            for c in r.get("citation", []) or []:
                if re.sub(r"\s+", "", c.lower()) == wanted:
                    result = r
                    break
            if result:
                break
        if result is None:
            result = cl["results"][0]

        for parallel_cite in result.get("citation", []) or []:
            if parallel_cite == citation:
                continue
            pm = PARALLEL_CITE_RE.match(parallel_cite.strip())
            if not pm:
                continue
            p_slug = _slugify_reporter(pm.group("rep"))
            if p_slug is None:
                continue
            p_vol, p_page = pm.group("vol"), pm.group("page")
            payload = _try_static_case_law(p_slug, p_vol, p_page)
            if payload is not None:
                text = _extract_text_from_static_case_law(payload)
                if text:
                    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
                    txt_path.write_text(text, encoding="utf-8")
                    idx = _load_index(cache_dir)
                    idx[citation] = {
                        "text_path": str(txt_path),
                        "source": f"static.case.law (via parallel cite {parallel_cite})",
                    }
                    _save_index(cache_dir, idx)
                    return {
                        "citation": citation,
                        "source": f"static.case.law (parallel: {parallel_cite})",
                        "json_path": str(json_path),
                        "text_path": str(txt_path),
                        "size": len(text),
                    }

        opinion_id = None
        for op in result.get("opinions", []) or []:
            if op.get("id"):
                opinion_id = op["id"]
                break
        snippet_text = ""
        for op in result.get("opinions", []) or []:
            snippet_text += "\n\n" + (op.get("snippet") or "")
        snippet_text = snippet_text.strip()

        full_text = ""
        if opinion_id:
            op_payload = _try_courtlistener_opinion(opinion_id)
            if op_payload:
                full_text = _strip_html(op_payload.get("plain_text") or op_payload.get("html") or "")

        text = full_text or snippet_text
        if text:
            json_path.write_text(json.dumps(cl, indent=2), encoding="utf-8")
            txt_path.write_text(text, encoding="utf-8")
            idx = _load_index(cache_dir)
            idx[citation] = {
                "text_path": str(txt_path),
                "source": "courtlistener" + (" (snippet only)" if not full_text else ""),
            }
            _save_index(cache_dir, idx)
            return {
                "citation": citation,
                "source": "courtlistener",
                "json_path": str(json_path),
                "text_path": str(txt_path),
                "size": len(text),
                "warning": None if full_text else (
                    "CourtListener snippet only — set COURTLISTENER_TOKEN env var "
                    "for full opinion text."
                ),
            }

    raise RuntimeError(
        f"could not retrieve {citation!r} from any source. "
        f"Tried static.case.law (slug={rep_slug}, vol={vol}, page={page}) and "
        f"CourtListener. Manual fallback: search "
        f"https://www.courtlistener.com/?q={quote(citation)}"
    )


def fetch_neutral(citation: str, cache_dir: Path, force: bool = False) -> dict:
    m = NEUTRAL_RE.match(citation.strip())
    if not m:
        raise ValueError(f"not a recognized neutral cite: {citation!r}")
    year, court, num = m.group("year"), m.group("court").upper(), m.group("num")

    json_path, txt_path = _cache_paths_neutral(cache_dir, court, year, num)
    if not force and txt_path.exists():
        return {
            "citation": citation,
            "source": "cache",
            "json_path": str(json_path) if json_path.exists() else None,
            "text_path": str(txt_path),
            "size": txt_path.stat().st_size,
        }

    cl = _try_courtlistener_search(citation)
    if cl and cl.get("count", 0) > 0:
        result = cl["results"][0]
        snippet_text = ""
        opinion_id = None
        for op in result.get("opinions", []) or []:
            if op.get("id") and not opinion_id:
                opinion_id = op["id"]
            snippet_text += "\n\n" + (op.get("snippet") or "")
        snippet_text = snippet_text.strip()

        full_text = ""
        if opinion_id:
            op_payload = _try_courtlistener_opinion(opinion_id)
            if op_payload:
                full_text = _strip_html(op_payload.get("plain_text") or op_payload.get("html") or "")

        text = full_text or snippet_text
        if text:
            json_path.write_text(json.dumps(cl, indent=2), encoding="utf-8")
            txt_path.write_text(text, encoding="utf-8")
            idx = _load_index(cache_dir)
            idx[citation] = {
                "text_path": str(txt_path),
                "source": "courtlistener" + (" (snippet only)" if not full_text else ""),
            }
            _save_index(cache_dir, idx)
            return {
                "citation": citation,
                "source": "courtlistener",
                "json_path": str(json_path),
                "text_path": str(txt_path),
                "size": len(text),
                "warning": None if full_text else (
                    "Snippet only. Set COURTLISTENER_TOKEN for full opinion text, "
                    "or download the official PDF from your jurisdiction's court archive."
                ),
            }

    raise RuntimeError(
        f"could not retrieve {citation!r}. Manual fallback: search "
        f"https://www.courtlistener.com/?q={quote(citation)} or download the "
        f"official PDF from your jurisdiction's court archive."
    )


def fetch(citation: str, cache_dir: Path, force: bool = False) -> dict:
    citation = citation.strip()
    if NEUTRAL_RE.match(citation):
        return fetch_neutral(citation, cache_dir, force=force)
    if REGIONAL_RE.match(citation):
        return fetch_regional(citation, cache_dir, force=force)
    raise ValueError(
        f"unrecognized citation format: {citation!r}. Supported: regional reporter "
        f"(e.g. '410 U.S. 113') and neutral cite (e.g. '2024 COA 128')."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch verbatim opinion text for a citation.")
    parser.add_argument("citation", nargs="?", help="Citation string, e.g. '410 U.S. 113'")
    parser.add_argument("--batch", help="Path to a file with one citation per line")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR),
                        help=f"Cache directory (default: {DEFAULT_CACHE_DIR})")
    parser.add_argument("--force", action="store_true", help="Bypass cache")
    parser.add_argument("--json", action="store_true", help="Emit JSON result(s) on stdout")
    args = parser.parse_args()

    if not args.citation and not args.batch:
        parser.error("provide a citation or --batch FILE")

    cache_dir = Path(args.cache_dir).resolve()

    citations: list[str] = []
    if args.citation:
        citations.append(args.citation)
    if args.batch:
        for line in Path(args.batch).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                citations.append(line)

    results: list[dict] = []
    failures = 0
    for cite in citations:
        try:
            r = fetch(cite, cache_dir, force=args.force)
            results.append(r)
            if not args.json:
                msg = f"OK  {cite}  -> {r['text_path']}  ({r['size']:,} bytes, {r['source']})"
                if r.get("warning"):
                    msg += f"\n    WARNING: {r['warning']}"
                print(msg)
            time.sleep(0.3)  # be polite to the API
        except Exception as exc:
            failures += 1
            results.append({"citation": cite, "error": str(exc)})
            if not args.json:
                print(f"FAIL {cite}  -> {exc}", file=sys.stderr)

    if args.json:
        print(json.dumps(results, indent=2))

    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
