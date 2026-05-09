"""
extract_citations.py — plumbing helper for citation verification.

Given a markdown filing, extract every legal citation along with the surrounding
context (the proposition the cite is being used for and any quoted passage
attached to it). Output is JSON suitable for feeding to fetch_case_text.py
and to an AI verification context.

This script DOES NOT make any judgment about whether a citation is good. It
only finds citations and grabs context around them.

Citation patterns recognized (extend for your jurisdiction):
  - Regional reporter:    967 P.2d 100           |  872 A.3d 320, 330
  - Federal reporter:     410 U.S. 113           |  102 F.4th 1208
  - Colorado neutral:     2024 COA 128           |  2022 CO 57
  - C.R.S. statutes:      C.R.S. § 13-17-102     |  § 14-10-122(1)(a)
  - C.R.C.P. rules:       C.R.C.P. 6(b)(2)       |  C.R.C.P. 16.2(h)(2)
  - C.R.E. rules:         C.R.E. 901             |  C.R.E. 1006
  - C.A.R. rules:         C.A.R. 28(a)(7)(B)

To adapt for other jurisdictions, add patterns to CITATION_PATTERNS below.
The patterns above are Colorado-focused because that's where this toolkit
was first built; federal patterns work everywhere.

Usage:
  python extract_citations.py path/to/filing.md
  python extract_citations.py path/to/filing.md --json   # default
  python extract_citations.py path/to/filing.md --csv

Output JSON shape:
  {
    "filing": "path/to/filing.md",
    "citations": [
      {
        "citation": "410 U.S. 113",
        "kind": "regional",
        "line": 77,
        "context_before": "...",
        "quoted_passage": "...",
        "context_after": "..."
      },
      ...
    ]
  }

Quoted passages are detected when the citation is preceded by a string in
double quotes (curly or straight) within ~600 characters. They are reported
verbatim so a downstream AI (or human) can grep for them in the opinion
text returned by fetch_case_text.py.

This script is part of the pro-se-ai-toolkit:
https://github.com/Traviseric/pro-se-ai-toolkit

⚠️ Not legal advice. See DISCLAIMER.md.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path


CITATION_PATTERNS = [
    ("regional", re.compile(
        r"\b\d{1,4}\s+(?:P\.(?:2d|3d)?|F\.(?:2d|3d|4th)?|F\.\s*Supp\.(?:\s*[23]d)?|"
        r"U\.S\.|S\.\s*Ct\.|L\.\s*Ed\.(?:\s*2d)?|N\.E\.(?:2d)?|N\.W\.(?:2d)?|"
        r"S\.E\.(?:2d)?|S\.W\.(?:2d|3d)?|So\.(?:2d|3d)?|A\.(?:2d|3d)?)\s+\d{1,5}"
        r"(?:,\s*\d{1,5}(?:[-\u2013]\d{1,5})?)?",
    )),
    ("colorado_print", re.compile(
        r"\b\d{1,4}\s+Colo\.(?:\s*App\.)?\s+\d{1,5}",
    )),
    ("colorado_neutral", re.compile(
        r"\b(?:19|20)\d{2}\s+(?:COA|CO)\s+\d{1,4}",
    )),
    ("crs", re.compile(
        # Colorado Revised Statutes. Adapt for your jurisdiction's statute format.
        r"(?:C\.R\.S\.\s*)§\s*\d{1,3}(?:-\d{1,3})+(?:\([0-9a-zA-Z]+\))*"
        r"|"
        r"(?<!C\.R\.C\.P\.\s)(?<!C\.R\.M\.\s)(?<!Rule\s)(?<!§\s)§\s*\d{1,3}-\d{1,3}-\d{1,4}(?:\([0-9a-zA-Z]+\))*",
    )),
    ("crcp", re.compile(
        r"\bC\.R\.C\.P\.\s*\d{1,3}(?:\.\d{1,3})?(?:\([0-9a-zA-Z]+\))*",
    )),
    ("cre", re.compile(
        r"\bC\.R\.E\.\s*\d{3,4}(?:\([0-9a-zA-Z]+\))*",
    )),
    ("car", re.compile(
        r"\bC\.A\.R\.\s*\d{1,3}(?:\([0-9a-zA-Z]+\))*",
    )),
    ("crm", re.compile(
        r"\bC\.R\.M\.\s*\d{1,3}(?:\([0-9a-zA-Z]+\))*",
    )),
    ("frcp", re.compile(
        r"\bFed\.\s*R\.\s*Civ\.\s*P\.\s*\d{1,3}(?:\([0-9a-zA-Z]+\))*"
        r"|"
        r"\bF\.R\.C\.P\.\s*\d{1,3}(?:\([0-9a-zA-Z]+\))*",
    )),
    ("fre", re.compile(
        r"\bFed\.\s*R\.\s*Evid\.\s*\d{3,4}(?:\([0-9a-zA-Z]+\))*"
        r"|"
        r"\bF\.R\.E\.\s*\d{3,4}(?:\([0-9a-zA-Z]+\))*",
    )),
]


_QUOTE_RE = re.compile(
    r"[\u201c\"]([^\u201c\u201d\"]{8,1200})[\u201d\"]",
)


def _line_for(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _trim(s: str, n: int) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= abs(n):
        return s
    return s[-abs(n):] if n > 0 else s[:abs(n)]


def _find_quoted_passage(text: str, cite_start: int, look_back: int = 600) -> str | None:
    window = text[max(0, cite_start - look_back):cite_start]
    matches = list(_QUOTE_RE.finditer(window))
    if not matches:
        return None
    # Prefer the longest quoted passage in the window (most likely the one
    # the cite supports); fall back to the last (closest to the cite).
    best = max(matches, key=lambda m: len(m.group(1)))
    return re.sub(r"\s+", " ", best.group(1)).strip()


def extract(text: str) -> list[dict]:
    found: list[dict] = []
    seen_offsets: set[tuple[int, int]] = set()

    for kind, pattern in CITATION_PATTERNS:
        for m in pattern.finditer(text):
            key = (m.start(), m.end())
            if key in seen_offsets:
                continue
            seen_offsets.add(key)

            cite = re.sub(r"\s+", " ", m.group(0)).strip()
            context_before = _trim(text[max(0, m.start() - 300):m.start()], -300)
            context_after = _trim(text[m.end():m.end() + 300], 300)
            quoted = _find_quoted_passage(text, m.start())

            found.append({
                "citation": cite,
                "kind": kind,
                "line": _line_for(text, m.start()),
                "offset": m.start(),
                "context_before": context_before,
                "context_after": context_after,
                "quoted_passage": quoted,
            })

    found.sort(key=lambda c: c["offset"])
    for c in found:
        del c["offset"]
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract legal citations from a markdown filing.")
    parser.add_argument("filing", help="Path to the .md filing")
    parser.add_argument("--csv", action="store_true", help="Emit CSV instead of JSON")
    parser.add_argument("--unique", action="store_true",
                        help="Emit each unique citation only once (keep first occurrence)")
    args = parser.parse_args()

    path = Path(args.filing)
    if not path.exists():
        print(f"error: {path} does not exist", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    citations = extract(text)

    if args.unique:
        seen: set[str] = set()
        unique = []
        for c in citations:
            if c["citation"] in seen:
                continue
            seen.add(c["citation"])
            unique.append(c)
        citations = unique

    if args.csv:
        w = csv.writer(sys.stdout)
        w.writerow(["citation", "kind", "line", "quoted_passage", "context_before", "context_after"])
        for c in citations:
            w.writerow([c["citation"], c["kind"], c["line"],
                        c.get("quoted_passage") or "",
                        c["context_before"], c["context_after"]])
    else:
        out = {"filing": str(path), "citations": citations}
        print(json.dumps(out, indent=2, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    sys.exit(main())
