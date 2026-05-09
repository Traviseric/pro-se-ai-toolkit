# Citation Verification Gate

**Purpose:** Prevent any court filing from using a false factual assertion, false citation, false quote, or overstated legal proposition.

This is the core process of the toolkit. Every other doc supports this one.

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first. This gate reduces the most common AI verification failure modes. It does not guarantee error-free filings, and it is not legal advice.

---

## Bottom Line

> No motion, reply, exhibit brief, proposed order, or legal argument gets filed unless every material factual assertion and every legal citation has (1) a saved source file in the filing's `_CITATION_SOURCES/` folder, (2) a SHA-256 hash of that source recorded in the manifest, and (3) a completed verification report comparing the filing's claims against the saved source.

The old shortcut — "does this citation exist?" — is not enough. **A real case can still be cited for a fake quote or an unsupported proposition.** That's the dominant AI failure mode and the one most likely to trigger sanctions.

The current check is stricter: the actual authority must be downloaded or otherwise saved locally, hashed, and compared locally. A live web page, search result, CourtListener lookup response, secondary-source summary, or AI research note is **only a lead** until the full source is preserved in `_CITATION_SOURCES/saved_sources/` or a clearly linked local cache.

If the gate or a retrospective audit finds a defect in an already-filed paper, do not just edit a future draft. Switch to the [rectification workflow](RECTIFICATION_PROTOCOL.md). The filed paper remains in defect status until the rectification process is complete.

---

## Required Folder Structure

For every filing package that contains legal authority or material factual assertions, create:

```text
<FILING_FOLDER>/
  _CITATION_SOURCES/
    CITATION_VERIFICATION_REPORT_YYYY-MM-DD.md
    citation_manifest.csv
    fact_claim_manifest.csv
    saved_sources/
      <authority_slug>.pdf
      <authority_slug>.md
      <authority_slug>.html
      <authority_slug>.source.json
    <case_slug>/
      source.json
      opinion.md
      opinion.txt
      raw_source.json
      source.pdf          # optional, if official PDF exists
```

Templates: [`templates/citation_manifest.csv`](../templates/citation_manifest.csv), [`templates/fact_claim_manifest.csv`](../templates/fact_claim_manifest.csv), [`templates/CITATION_VERIFICATION_REPORT.md`](../templates/CITATION_VERIFICATION_REPORT.md).

**Each citation row must record the local source path and SHA-256 hash.** If a source URL is present but `local_source_path` or `sha256` is blank, the row is `BLOCKED` unless the report expressly explains that the source is an already-hashed local cache file.

---

## Source Priority

Use the highest available source:

1. **Official court PDF** or official court web opinion (highest authority).
2. **CourtListener** full opinion, downloaded with token authentication. See [COURTLISTENER_API_PATTERN.md](COURTLISTENER_API_PATTERN.md).
3. **Caselaw Access Project** static archive JSON (older cases).
4. **Google Scholar, Justia, FindLaw**, or another public secondary source.
5. **Westlaw / Lexis**, if personally available, with manual citation notes.

If only a secondary source is available, mark the source as `SECONDARY` in the report and use conservative language.

---

## Verification Steps

### 1. Freeze the Draft

Before verification, save the exact draft text being checked. Do not verify against one draft and file another without re-running the gate.

### 2. Extract Every Legal Citation

Include:
- Cases
- Statutes
- Court rules
- Constitutional provisions
- Pin cites
- Short-form references such as `id.`, `supra`, and "that case"

Every short-form citation must map back to a verified full citation.

### 2B. Extract Every Material Factual Claim

Include:
- Dates
- Dollar amounts
- Page / paragraph references to filed documents
- Assertions about what another person did or did not do
- Assertions about what evidence shows
- Assertions about AI use, non-use, verification, source acquisition, or personal review

Every material factual claim must map to a saved primary record or a clear personal-knowledge basis.

### 3. Download the Actual Source

For every authority and every material factual claim, save:
- Raw source file (PDF / HTML / JSON)
- Searchable text or markdown rendering
- Metadata file with URL/path, provider, download date, citation or claim ID, and SHA-256 hash

The **saved local source**, not the remote URL, is the verification record. If the authority is a PDF, convert it to markdown/text before quote and proposition review unless the PDF already has searchable text and the report cites exact page/paragraph locations.

Example `source.json`:

```json
{
  "case_name": "Smith v. Jones",
  "citation": "123 F.3d 456 (9th Cir. 2010)",
  "source_type": "COURTLISTENER",
  "source_url": "https://www.courtlistener.com/api/rest/v4/opinions/...",
  "downloaded_at": "2026-05-07",
  "sha256": "<hash>",
  "verification_status": "pending"
}
```

### 4. Verify Citation Identity

Confirm from the saved source:
- Case name
- Court
- Decision date / year
- Reporter citation
- Pinpoint page or paragraph
- Procedural posture

### 5. Verify Every Quote

For each quoted passage:
- Search the **exact** quote in the saved local source.
- Confirm punctuation, omissions, ellipses, and bracketed changes.
- Confirm the pin cite points to the page / paragraph where the quoted text appears.
- If the quote cannot be found exactly, **remove it or rewrite as a paraphrase** after checking the actual text.

### 6. Verify Every Legal Proposition

For every sentence that cites authority, answer:
- Does the cited authority actually say this?
- Is the language broader than the holding?
- Is the statement relying on a headnote, syllabus, dissent, concurrence, or secondary summary?
- Is the case procedurally comparable?
- Has the case been reversed, limited, superseded, or distinguished on the specific point?
- Is the authority binding, persuasive, or background only?

If the answer is uncertain, rewrite the sentence more narrowly or remove the citation.

### 7. Verify Subsequent History / Currency

Every case cited as supporting authority requires a good-law check. For cases cited as operative authority, use the Layer 5+ workflow in [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md):

1. WebSearch for the case name plus negative-treatment terms.
2. Google Scholar `How cited` / `Cited by` review.
3. CourtListener opinion page / citing-opinion review.
4. Westlaw KeyCite or Lexis Shepard's for foundational authorities when reasonably possible.

Acceptable manifest statuses:
- `FREE_SCREEN_PASS` — free-source screening only
- `PAID_CITATOR_PASS` — KeyCite / Shepard's was actually checked
- `BACKGROUND_ONLY` — case should not carry an operative proposition
- `BLOCKED` — negative treatment is unresolved or affects the cited point

**Do not mark a case as generally "good law" unless the checked treatment supports that exact cited proposition.**

### 8. Final Human Gate

Before filing, a human reviewer must open the saved source text and the verification report and mark each item:

```text
PASS / REWRITE REQUIRED / REMOVE / UNVERIFIED
```

**Any `REWRITE REQUIRED`, `REMOVE`, or `UNVERIFIED` item blocks filing.**

### 9. Run The Local Gate

Run the gate runner from your filing folder before submission. The runner checks that manifests, reports, statuses, and source paths exist. **It does not replace human verification.** See [PRE_FILING_CHECKLIST.md](PRE_FILING_CHECKLIST.md) and [`scripts/run_pre_filing_gate.ps1`](../scripts/run_pre_filing_gate.ps1).

---

## Language Rules for Court Filings

Use narrow language. AI tools tend to overstate; the gate is your defense.

**Use only when verified from the saved source:**
- "held" — only for the actual holding
- "stated" — only when the source text actually states the quoted or paraphrased point
- "recognized" — only when the court expressly recognized the principle
- "cited" or "discussed" — when the case merely mentions another authority
- "persuasive" — for federal or out-of-state authority that is not binding in your jurisdiction
- "background" — for cases from a different rule, procedural posture, or issue

**Avoid unless verified from the source:**
- "adopted"
- "operative test"
- "controlling"
- "requires"
- "settled law"
- "[State] follows"
- "the court must"

These verbs make legal claims about authority strength. AI tools generate them by default; reviewers must demote them when the source doesn't support that level of confidence.

---

## Filing Rule

> **If a factual or legal sentence cannot be traced to an actual saved source file, personal knowledge basis, or verified court record, it does not go in a court filing.**

That's the rule. Everything else in this document is the procedure for enforcing it.
