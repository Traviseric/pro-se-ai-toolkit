# Subsequent History — Layer 5+ Good-Law Check

**Purpose:** Add a KeyCite / Shepard's substitute workflow to the filing gate for cases cited as operative authority. Free tools can screen most negative-treatment risk, but they are not editorial citators.

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first.

---

## Bottom Line

**Do not describe a free-source check as "KeyCited," "Shepardized," or "confirmed good law" unless an actual Westlaw / Lexis citator was used.** The terms are trademarks of editorial citator products, and free-source checks miss things those products catch.

Use this status language in your manifest:

| Status | Meaning |
|---|---|
| `FREE_SCREEN_PASS` | WebSearch, Google Scholar, and CourtListener found no negative treatment |
| `PAID_CITATOR_PASS` | Westlaw KeyCite or Lexis Shepard's was checked |
| `BLOCKED` | Reversed, overruled, abrogated, superseded, or unclear treatment affects the cited point |
| `BACKGROUND_ONLY` | Authority is real but too risky or too tangential for operative use |

---

## When Layer 5+ Is Required

Layer 5+ is required for every case cited as:
- The main authority for a rule / test
- Binding authority for a requested order
- A case the argument turns on
- A case used to distinguish or defeat the other side's argument
- A case quoted for a standard of review or controlling factor

For background citations, ordinary Layer 5 (existence + quote verification) is enough — unless the case is old, controversial, or central to the court's requested ruling.

---

## Free Layer 5+ Workflow

Run all three checks and save screenshots, PDFs, or notes in the filing's `_CITATION_SOURCES/<case_slug>/` folder.

### 1. WebSearch

Search for the case name plus each of these negative-treatment terms:

- `"<case name>" reversed`
- `"<case name>" overruled`
- `"<case name>" abrogated`
- `"<case name>" superseded`
- `"<case name>" distinguished`

If anything substantive appears, follow the link and read.

### 2. Google Scholar

- Open the case in [Google Scholar Case Law](https://scholar.google.com/).
- Open `How cited` (the link near the top of the case).
- Scan citing cases for negative-treatment language: "reversed," "overruled," "abrogated," "limited," "declined to follow," "distinguished."
- Record the top adverse-looking citing cases, even if ultimately harmless — note them in your verification report so a reviewer can see what you considered.

### 3. CourtListener

- Open the [CourtListener](https://www.courtlistener.com/) opinion / cluster page.
- Review citation graph / citing opinions where available.
- Search within likely citing cases for negative-treatment terms.
- Confirm any Google Scholar red flags against the source opinion.

**If any source suggests negative treatment, the status is `BLOCKED` until the treatment is read and resolved.**

---

## Paid Citator Escalation

For foundational authority (the case the entire argument turns on), run a real citator before filing if reasonably possible:

- **Westlaw KeyCite** — full citator with treatment depth signals
- **Lexis Shepard's** — full citator with treatment depth signals

### Free Public Access Points

Many state and law school libraries offer free public access to Westlaw and / or Lexis. Examples:

- Many state supreme court libraries (call ahead — public access policies vary)
- Many law school libraries (often open to the public for research, sometimes with restrictions)
- Some county law libraries

**Always call before relying on travel or terminal availability.** Public access terminals have queues, time limits, and sometimes printing restrictions.

### Record In The Verification Report

For every paid-citator check, record:

- Citator used (KeyCite / Shepard's)
- Date checked
- Location / access point
- Result signal (if visible)
- Any negative or cautionary treatment and why it does or does not affect the cited proposition

---

## What Free Checks Miss

Free checks can miss:
- Very recent reversals or limiting decisions
- Narrow abrogations in a footnote
- Editorial treatment depth and signal strength (yellow / red flags)
- Whether a citing case discusses the authority materially or only in passing

**Mitigation:**
- Use paid citator checks for foundational authorities
- Use narrower language for cases checked only through free sources
- Prefer current controlling appellate authority over older intermediate decisions
- If treatment is unclear, cite the newer case or remove the proposition

---

## Required Report Entry

For each operative authority, add a row like:

```text
Authority: Smith v. Jones, 123 F.3d 456 (9th Cir. 2010)
Layer 5+ status: FREE_SCREEN_PASS / PAID_CITATOR_PASS / BLOCKED / BACKGROUND_ONLY
Sources checked: WebSearch; Google Scholar How Cited; CourtListener Cited By; KeyCite/Shepard's if used
Date checked: 2026-05-07
Reviewer: [your name]
Result: [no negative treatment found / abrogated by Doe v. Roe / ...]
Effect on filing language: [no change / narrowed to "persuasive" / removed]
```

This row goes in your verification report, not your motion. The court doesn't see it unless asked. You see it because if there's a question later, you can show the work.
