# Blind Cross-Check Protocol

**Purpose:** Independent verification of high-stakes filings by an AI session that has not seen the drafter's verification verdicts. Prevents the dominant AI failure mode where a second instance reads the first's verification report and rubber-stamps it.

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first.

---

## Why This Exists

There are two AI verification failure modes, and they are different:

1. **An AI grading its own work** (the original source generated the citation, then the same session "verified" it). Solution: independent verifier.
2. **A second AI instance reading the first's verification report and rubber-stamping it.** Solution: this protocol.

When the cross-checker can see the drafter's conclusions, the cross-check is not independent. It's confirmation-with-extra-steps. A blind cross-check is only meaningful if **the cross-checker reaches their own verdict before seeing the drafter's verdict.**

This protocol enforces that ordering.

---

## The Five Rules

### 1. The cross-checker is briefed with sources only — never with conclusions

The cross-check instance starts work knowing only:

- The **draft filing** path
- The list of **source files** to verify against (paths, not summaries)
- The verification standard (the four error classes from [CITATION_ERROR_TAXONOMY.md](CITATION_ERROR_TAXONOMY.md))

The cross-checker **MUST NOT** read, before producing their own verdicts:

- The drafter's verification report
- Any rectification plan for the filing
- Any defect register entries for the filing
- Prior verification output for the same filing
- The drafter's manifest CSVs

**Reading those before producing the cross-check verdict contaminates the cross-check.**

### 2. The cross-checker writes their own report first

Output path: `<filing-folder>/_CITATION_SOURCES/VERIFICATION_REPORT_crosscheck.md`.

Same structure as the drafter's report (one block per cite, one block per fact). Each cite gets:
- The cross-checker's own verdict
- Source quote with pin cite
- SHA-256 hash of the source file used
- Reasoning — written without reference to the drafter's conclusions

When the cross-checker's report is on disk, **the embargo lifts**. Only then may the cross-checker read the drafter's report.

### 3. Reconciliation is its own step

A third actor (you, or a third instance whose role is reconciler-only) opens both reports side-by-side and applies one of three outcomes:

- **Agree on PASS** → cite / fact is `CROSS-CHECKED`.
- **Agree on DEFECT** → cite / fact is `CONFIRMED DEFECT`. Move to defect register and rectification workflow.
- **Disagree** → status is `CONFLICT`. Reopen the source text. Reconcile against the verbatim opinion language. Update the report that was wrong with a dated note explaining what the original report missed.

**A `CONFLICT` outcome is a feature, not a failure.** It is the exact thing this protocol exists to surface.

### 4. The drafter does not get to revise their report after the cross-check appears

Once the cross-check report lands on disk, the drafter's report is **frozen for the duration of the reconciliation**. If the drafter spots their own error, they note it in a dated addendum at the bottom of their report — they do not silently edit the body. This preserves the audit trail.

### 5. Honesty rules apply to both reports

Both reports must follow the same honesty rules:

- No paraphrase presented as verbatim quote.
- No fabricated pin cites.
- `UNVERIFIED` is an acceptable verdict and is preferred to a guess.
- "I could not access the source" is an acceptable finding and should be documented, not papered over.

---

## File Structure

For any filing entering blind cross-check:

```text
<filing-folder>/_CITATION_SOURCES/
  ├── BLIND_CROSSCHECK_BRIEFING.md         # what the cross-checker is given
  ├── VERIFICATION_REPORT.md               # drafter's report
  ├── VERIFICATION_REPORT_crosscheck.md    # cross-checker's independent report
  ├── RECONCILIATION.md                    # reconciler's diff and final verdict
  ├── citation_manifest.csv                # drafter's manifest
  ├── citation_manifest_crosscheck.csv     # cross-checker's independent manifest
  └── saved_sources/                       # shared source ledger (both can read)
```

The cross-check report's filename is the **embargo marker** — its presence on disk signals the embargo has lifted.

---

## When To Use Full Blind vs. Lighter Variants

### Full blind (separate session, separate file, no peeking)

- Any filing with a Class 1, 2, or 3 defect already identified.
- Any filing in front of a court that has issued an AI warning order.
- Any disclosure-decision filing (corrective notice, notice of withdrawal).
- Any filing where opposing counsel has shown citation-hygiene awareness.
- Any filing that turns on a single foundational case being good law.

### Light variant — "blind preamble" (same session, sealed top section)

If a fresh independent instance is not available, the cross-check instance writes their independent verdicts at the top of `VERIFICATION_REPORT_crosscheck.md`, then **explicitly notes "embargo lifted"** before reading the drafter's report. Less rigorous than full blind, but still better than no separation.

### You as cross-checker

The strongest cross-check is **human review against verbatim source text**. If you read every cite against the saved opinion yourself, that counts as a full blind cross-check — you bring independent legal judgment to the source comparison.

### No cross-check needed

Pure procedural filings with no case-law citations and no contested factual claims (notices of hearing, certificates of service to a date already filed). Document this exemption explicitly in the filing folder.

---

## Briefing Template

When briefing the cross-check session, use exactly this format. **Do not include your own verdicts, manifest entries, or report.**

```markdown
# Blind Cross-Check Briefing

**Filing:** <filing name>
**Filing folder:** <path>
**Draft text:** <path to draft .md or .docx>

## Sources to verify against

| Citation | Local source path | SHA-256 |
|---|---|---|
| Smith v. Jones, 123 F.3d 456 (9th Cir. 2010) | `_CITATION_SOURCES/saved_sources/smith_v_jones.txt` | <hash> |
| ... | ... | ... |

## Verification standard

Apply the four error classes from `docs/CITATION_ERROR_TAXONOMY.md`:
- Class 1: fabricated case
- Class 2: real case, fabricated quote
- Class 3: real case, wrong proposition / rule fit
- Class 4: real case, no longer good law

For each cite in the draft, return:
- Verdict: PASS / DEFECT / UNVERIFIED
- If DEFECT: which class, what specifically is wrong, source language that disproves the cite
- If PASS: source language with pin cite that supports the cite
- If UNVERIFIED: what you couldn't access and why

## Output path

Write your independent report to:
`<filing-folder>/_CITATION_SOURCES/VERIFICATION_REPORT_crosscheck.md`

Do not read any other file in `_CITATION_SOURCES/` before writing your report.
```

---

## Reconciliation Output

After both reports are on disk, the reconciler produces `RECONCILIATION.md`:

```markdown
# Reconciliation Report

**Reconciler:** <name>
**Date:** <YYYY-MM-DD>

## Per-cite reconciliation

| Cite | Drafter verdict | Cross-check verdict | Reconciled outcome |
|---|---|---|---|
| Smith v. Jones | PASS | PASS | CROSS-CHECKED |
| Doe v. Roe | PASS | DEFECT (Class 2) | CONFLICT — see below |
| ... | ... | ... | ... |

## Conflicts resolved

### Doe v. Roe

- Drafter said: PASS, quoted "the court must consider all factors" with pin cite to p. 478.
- Cross-check said: DEFECT Class 2 — searched the saved opinion for "must consider all factors" and got zero matches. Closest language is "courts should weigh the relevant factors" at p. 481.
- Resolution: Cross-check is correct. The quote was paraphrased and presented as verbatim. Reclassify as CONFIRMED DEFECT, Class 2 subtype (word substitution). Move to rectification workflow.

## Final verdict

- Cross-checked PASSes: 7
- Confirmed defects: 1 (Doe v. Roe — Class 2)
- Unverified: 0

This filing cannot be filed until the Doe v. Roe defect is rectified.
```

A reconciliation that surfaces a real defect is the protocol working. A reconciliation that finds zero defects on a high-stakes filing is also valid — but the work had to be done blind to be meaningful.

---

## Cross-References

- [CITATION_ERROR_TAXONOMY.md](CITATION_ERROR_TAXONOMY.md) — four error classes used by both reports
- [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md) — the gate that produces the drafter's report
- [RECTIFICATION_PROTOCOL.md](RECTIFICATION_PROTOCOL.md) — what to do when reconciliation surfaces a defect in an already-filed paper
