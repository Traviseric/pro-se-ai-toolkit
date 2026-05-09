# CourtListener API — Working Pattern

**Purpose:** A handoff document for any pro se litigant or AI agent that needs to use [CourtListener](https://www.courtlistener.com/) correctly without mistaking citation lookup for filing clearance.

CourtListener is a free, comprehensive case law database. Their REST API lets you look up citations and download full opinion text. With token authentication, it's the most reliable free legal research source available — and it's the foundation of the verification gate in this toolkit.

> ⚠️ **Read first:** [DISCLAIMER.md](../DISCLAIMER.md). CourtListener citation lookup confirms a citation *exists*. It does not confirm that a quote, proposition, or case is *actually used correctly* in your filing. Existence ≠ filing readiness. The full filing gate is in [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md).

---

## What CourtListener Citation Lookup Can And Can't Tell You

| Question | Citation lookup answers? |
|---|---|
| Does this citation resolve to a real case in CourtListener? | ✅ Yes |
| What is the case name and decision date? | ✅ Yes |
| Where is the full opinion text? | ✅ Yes (returns API URL to opinion endpoint) |
| Does the quoted language appear in the case? | ❌ No — you must compare the quote against the saved opinion text |
| Does the case actually support the legal proposition? | ❌ No — human/LLM review of the saved opinion required |
| Is the case still good law? | ❌ No — see [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md) |
| Is the filing ready to sign? | ❌ No — full gate in [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md) |

---

## Required Authentication

CourtListener requires token authentication for citation lookup. Without a token, you'll get HTTP 401:

```json
{"detail":"Authentication credentials were not provided."}
```

**Get a free token:** sign up at https://www.courtlistener.com/sign-in/ and visit https://www.courtlistener.com/help/api/rest/ for the token in your account profile.

The header format is exact — the word `Token` and the space after it are required:

```text
Authorization: Token <your-token-here>
```

Set the token as an environment variable. **Never commit the raw token to a repo, paste it into a filing, or include it in a manifest.**

```bash
# Mac/Linux
export COURTLISTENER_TOKEN='your-token-here'

# Windows (PowerShell)
$env:COURTLISTENER_TOKEN = 'your-token-here'

# Windows (PowerShell, persistent)
[System.Environment]::SetEnvironmentVariable('COURTLISTENER_TOKEN', 'your-token-here', 'User')
```

---

## Minimal Working Request

### PowerShell

```powershell
$headers = @{
  Authorization = "Token $env:COURTLISTENER_TOKEN"
  Accept = 'application/json'
}

Invoke-RestMethod `
  -Method Post `
  -Uri 'https://www.courtlistener.com/api/rest/v4/citation-lookup/' `
  -Headers $headers `
  -Body @{ text = 'Roe v. Wade, 410 U.S. 113 (1973)' }
```

### curl

```bash
curl -X POST "https://www.courtlistener.com/api/rest/v4/citation-lookup/" \
  --header "Authorization: Token $COURTLISTENER_TOKEN" \
  --header "Accept: application/json" \
  --data "text=Roe v. Wade, 410 U.S. 113 (1973)"
```

### Direct volume / reporter / page lookup

```bash
curl -X POST "https://www.courtlistener.com/api/rest/v4/citation-lookup/" \
  --header "Authorization: Token $COURTLISTENER_TOKEN" \
  --data "volume=410" \
  --data "reporter=U.S." \
  --data "page=113"
```

### Expected successful response shape

```json
[
  {
    "citation": "410 U.S. 113",
    "normalized_citations": ["410 U.S. 113"],
    "status": 200,
    "error_message": "",
    "clusters": [
      {
        "case_name": "Roe v. Wade",
        "date_filed": "1973-01-22",
        "absolute_url": "/opinion/108713/roe-v-wade/"
      }
    ]
  }
]
```

**Treat `status: 200` as `citation_exists`, not `safe_to_file`.**

---

## Smoke Test (run after setup)

```powershell
if (-not $env:COURTLISTENER_TOKEN) { throw 'Set COURTLISTENER_TOKEN first.' }

$result = Invoke-RestMethod `
  -Method Post `
  -Uri 'https://www.courtlistener.com/api/rest/v4/citation-lookup/' `
  -Headers @{
    Authorization = "Token $env:COURTLISTENER_TOKEN"
    Accept = 'application/json'
  } `
  -Body @{ text = 'Roe v. Wade, 410 U.S. 113 (1973)' }

$result | ConvertTo-Json -Depth 8
```

**Pass condition:** at least one returned citation has `status: 200` and at least one `clusters` entry.

**If HTTP 401:** the token is missing, malformed, expired, or the header omitted the required `Token ` prefix.

---

## Status Codes

CourtListener citation lookup returns per-citation statuses:

| Status | Meaning | Filing impact |
|---|---|---|
| `200` | Citation found | Existence confirmed; filing gate still required |
| `300` | Valid citation, multiple possible matches | Human must select the right cluster — **not a pass** |
| `400` | Citation-like text, but reporter is invalid | Likely typo or fabricated reporter |
| `404` | Valid parsed citation, but not found in CourtListener | Either fabricated, very recent, or sealed — investigate |
| `429` | Too many citations in one request | Rate limit; batch smaller |

**Any status other than `200` blocks automated clearance.** `300` is not a pass — it's an ambiguity the reviewer must resolve.

---

## Downloading the Opinion Text

After a successful citation lookup, the response includes a `clusters[*].absolute_url` field. To download the full opinion text:

1. Fetch the cluster: `GET https://www.courtlistener.com/api/rest/v4/clusters/<id>/`
2. The cluster response includes `sub_opinions[*]` — each is an opinion within the cluster.
3. Fetch each sub-opinion: `GET https://www.courtlistener.com/api/rest/v4/opinions/<id>/`
4. The opinion response includes `plain_text` (preferred) and `html_with_citations` fields.

Save the result to your filing's `_CITATION_SOURCES/<case_slug>/` folder:

```text
_CITATION_SOURCES/<case_slug>/
├── source.json           # Metadata: case name, citation, source, hash, date
├── opinion.txt           # Plain text of the opinion
├── opinion.md            # Optional markdown rendering for review
└── raw_source.json       # Raw API response for forensic record
```

Hash the `opinion.txt` file with SHA-256 and record the hash in `source.json` and the citation manifest. The hash protects against the source changing between verification and filing.

---

## Fallback: Caselaw Access Project (CAP)

For older cases not in CourtListener, the [Caselaw Access Project](https://case.law/) provides a static archive at `static.case.law`:

```text
https://static.case.law/<reporter>/<volume>/cases/<page>-NN.json
```

CAP static files are **source files**, not a search system. Use them when CourtListener returns 404 and you have a known static URL. Save the JSON locally and treat it as the verified source.

The older CAP API endpoint `https://api.case.law/v1/cases/?cite=...` is **deprecated for filing verification** — it redirects or serves documentation instead of dependable case JSON. Do not build a filing gate around it.

---

## Filing Gate Boundary

After CourtListener resolves a citation, the verification work is just beginning:

1. Save the raw API response to `_CITATION_SOURCES/<case_slug>/raw_source.json`.
2. Save the actual opinion text or official PDF.
3. Compute and record SHA-256 of the saved source.
4. Search every quoted passage verbatim in the saved source text.
5. Read the cited section and confirm the legal proposition.
6. Check subsequent history — see [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md).
7. Complete `citation_manifest.csv` and `fact_claim_manifest.csv`.
8. Run the pre-filing gate (see [PRE_FILING_CHECKLIST.md](PRE_FILING_CHECKLIST.md)).
9. Human sign-off on every row.

Full process: [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md).

---

## When Asking An LLM To Analyze A Source

Always supply the source text directly. Never let the LLM verify a citation from memory.

**Required prompt structure:**

```text
SOURCE TEXT (verified, hash recorded):
<paste the full saved opinion or relevant section>

FILING SENTENCE TO VERIFY:
<paste the exact sentence from the filing that cites this source>

CITATION MANIFEST ROW:
<paste the manifest row including pin cite>

VERIFICATION QUESTION:
<one of: quote match, legal proposition, rule fit, subsequent history,
factual source support>

INSTRUCTIONS:
Do not answer from memory. Use only the supplied source text. If the source
text does not contain the quoted language or does not support the filing's
proposition, respond BLOCKED and explain the mismatch. If the source supports
the filing's claim, respond PASS and quote the supporting language with pin
cite.
```

The "do not answer from memory" instruction is load-bearing. Without it, models will fill gaps with plausible-sounding content that may or may not be in the source — and that's exactly the failure mode that triggers AI sanctions.

---

## External References

- CourtListener REST API documentation: https://www.courtlistener.com/help/api/rest/
- CourtListener citation lookup: https://www.courtlistener.com/help/api/rest/v4/citation-lookup/
- Caselaw Access Project: https://case.law/
- Free Law Project (CourtListener's parent organization): https://free.law/
