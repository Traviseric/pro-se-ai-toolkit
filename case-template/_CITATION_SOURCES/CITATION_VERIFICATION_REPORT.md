# Citation Verification Report

**Filing:**
**Draft checked:**
**Filing SHA-256:**
**Date checked:**
**Reviewer:**
**Final status:** `PASS / BLOCKED`

> Use this template to produce a per-filing verification report. Every cite, every quote, every proposition, every short-form reference, every authority's good-law status. The report stays in the filing folder for audit; the court does not see it unless you choose to submit it.

---

## Authority Inventory

| ID | Authority | Type | Source saved? | Source quality | Status |
|---|---|---|---|---|---|
| A1 |  | Case / Statute / Rule | Yes / No | Official / CourtListener / CAP Static / Secondary | PASS / BLOCKED |

Every `Yes` in `Source saved?` requires a local path and SHA-256 in `citation_manifest.csv`. **Remote URLs alone do not count as saved sources.**

---

## Citation Checks

| ID | Filing sentence or cite | Local source file | Source SHA-256 | Identity verified | Pin verified | Status | Notes |
|---|---|---|---|---|---|---|---|
| A1 |  |  |  | Yes / No | Yes / No / N/A | PASS / REWRITE / REMOVE / UNVERIFIED |  |

---

## Quote Checks

| ID | Quote in filing | Exact source location | Exact match? | Status | Notes |
|---|---|---|---|---|---|
| Q1 |  |  | Yes / No | PASS / REWRITE / REMOVE / UNVERIFIED |  |

---

## Proposition Checks

| ID | Proposition in filing | Authority relied on | Supported by holding/text? | Language no broader than source? | Status | Corrected wording |
|---|---|---|---|---|---|---|
| P1 |  |  | Yes / No | Yes / No | PASS / REWRITE / REMOVE / UNVERIFIED |  |

---

## Short-Form Citation Map

| Short form | Full authority | Previous full cite location | Verified? |
|---|---|---|---|
| `id.` |  |  | Yes / No |

---

## Negative Treatment / Procedural Fit

| Authority | Role | Checked sources | Layer 5+ status | Reversed / limited / superseded? | Procedural fit | Filing language adjusted? |
|---|---|---|---|---|---|---|
|  | Background / Operative / Foundational | WebSearch / Google Scholar / CourtListener / KeyCite / Shepard's | FREE_SCREEN_PASS / PAID_CITATOR_PASS / BLOCKED / BACKGROUND_ONLY |  | Same / Analogical / Background only | Yes / No |

**Role definitions:**

- **Foundational:** main authority for a requested ruling, core legal burden, or controlling test. Use paid citator if reasonably available, or narrow / caveat the filing language.
- **Operative:** supports a live legal proposition or requested relief. Requires WebSearch + Google Scholar + CourtListener at minimum.
- **Background only:** descriptive, historical, or corrective use that does not support requested relief. `BACKGROUND_ONLY` is allowed only if the report explains why later treatment cannot affect the filing's use.

---

## Final Gate

- [ ] Every legal authority has a saved source file.
- [ ] Every saved source file has a recorded SHA-256 hash.
- [ ] Every quote / proposition was checked against the saved local source, not only a live web page or search result.
- [ ] Every citation identity is verified.
- [ ] Every pin cite is verified.
- [ ] Every quote is exact or removed.
- [ ] Every proposition is supported and narrowly worded.
- [ ] Every short-form cite maps to a verified full cite.
- [ ] Negative treatment and procedural posture were checked for every authority.
- [ ] Operative authorities received Layer 5+ review.
- [ ] Foundational authorities received KeyCite / Shepard's review when reasonably available, or filing language was narrowed to reflect free-source screening only.
- [ ] Any `BACKGROUND_ONLY` authority is not used to request relief and is explained in the report.
- [ ] No AI-generated research output is used as a source.

**Filing decision:** `PASS / BLOCKED`

**Reviewer signature / initials:**
