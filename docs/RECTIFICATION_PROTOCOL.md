# Citation Defect Rectification Protocol

**Purpose:** Standard process for correcting already-filed citation defects. Don't just edit a future draft. Don't pretend the bad cite never happened. Don't substitute a better case quietly. Document the defect, decide on the appropriate cure, and decide on disclosure to the court.

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first. Disclosure decisions in particular have legal consequences. When in doubt, talk to a lawyer before filing a corrective notice.

---

## Control Rule

Rectification is not just finding a better case after the fact. For each defect:

1. Preserve the filed language verbatim.
2. Identify exactly what was wrong.
3. Measure how far the filed proposition was from the real law (the **accuracy distance**).
4. Decide the appropriate cure: withdrawal, narrowing, replacement authority, corrective notice, oral correction, or no disclosure.
5. Record the disclosure decision in writing.

**The filed paper remains in defect status until the rectification card is complete and the disclosure decision is recorded.**

---

## Standard Steps

### 1. Create the per-filing rectification folder

```text
<filing-folder>/_CITATION_SOURCES/
  ├── RECTIFICATION_PLAN.md
  └── saved_sources/
      └── SOURCE_INDEX.md
```

Copy [`templates/RECTIFICATION_PLAN.md`](../templates/RECTIFICATION_PLAN.md) into the filing folder. **Do not edit the original filed source markdown to make it look cleaner.** Corrections go in the rectification plan or a corrective filing — never in silent edits to filed text.

### 2. Freeze the filed language

Record:
- Filing ID
- Path to the filed source file (markdown / docx) and line / paragraph
- Path to the filed PDF and SHA-256 hash if available
- The exact sentence or paragraph used in court
- Whether the sentence contains a quote, proposition, or both

### 3. Define the actual proposition

Translate the filed sentence into the legal point it was meant to support.

If the sentence mixes several propositions, split them. **One defective sentence may require multiple rectification cards** — one per defective proposition.

### 4. Classify the defect

Use the four-class taxonomy from [CITATION_ERROR_TAXONOMY.md](CITATION_ERROR_TAXONOMY.md):

- **Class 1:** Fabricated case or citation
- **Class 2:** Real case, fabricated or inaccurate quote
- **Class 3:** Real case, wrong proposition or wrong rule fit
- **Class 4:** Real case, no longer good law

Also assign severity:

- **Critical** — materially supports a live legal argument, involves a fabricated quote, or misstates controlling law
- **Major** — legal point affected but cumulative or curable by narrowing
- **Minor** — wording / pinpoint / format issue; proposition remains supported

### 5. Acquire and hash sources

For each defective authority **and** each possible replacement authority:

1. Download or locate the full source text locally.
2. Save to the filing's `_CITATION_SOURCES/saved_sources/` folder.
3. Compute SHA-256 and record in the rectification plan.
4. **Compare against the saved local file**, not search snippets, AI summaries, or browser previews.

Search results and secondary articles may identify candidates; they do not clear an authority.

### 6. Find the controlling authority

Search in this order:

1. Constitutional provision, statute, or rule text.
2. Highest court of the relevant jurisdiction.
3. Intermediate appellate court of the relevant jurisdiction.
4. Federal authority only if your jurisdiction adopts it or no jurisdictional authority exists.
5. Secondary sources only as research leads, **never** as filing support.

### 7. Measure the accuracy distance

Assign one distance rating:

| Rating | Meaning | Rectification posture |
|---|---|---|
| **Exact support** | Source says what the filing said; quote / proposition accurate | No correction unless other defect exists |
| **Accurate paraphrase** | Filing not verbatim but fairly states the source | Prefer no quotation marks; no disclosure unless material ambiguity |
| **Narrowing required** | Source supports a narrower rule than filed | Correct by narrowing; disclose if live / material |
| **Adjacent support only** | Source supports related law but not the filed proposition | Replace authority or withdraw proposition |
| **Wrong-rule fit** | Cited authority does not address the rule used | Disclose if material; replace or withdraw |
| **Fabricated quote** | Quoted words not in source | Disclose if material; withdraw quote |
| **No authority found** | Research failed to support proposition | Withdraw proposition |

### 8. Choose the cure

Use the **least overbroad cure** that is honest and complete:

- **Withdraw quote only** — for fabricated or inaccurate quoted language where the underlying proposition is still supportable.
- **Replace quote with exact quote** — only if the exact source text is found and the surrounding context supports it.
- **Substitute authority** — when the proposition is right but the cited authority was wrong.
- **Narrow proposition** — when the law supports less than the filing claimed.
- **Withdraw proposition** — when no controlling authority supports it.
- **Corrective notice** — for live, material, filed-paper defects, especially Class 2 fabricated quotes and significant Class 3 / 4 defects.
- **Oral correction** — if a hearing occurs before a written correction can be filed; memorialize afterward in writing.
- **No disclosure** — only for nonmaterial minor defects, and **record why** in the rectification plan.

**Do not use substituted authority to hide a fabricated quote.** The correction must acknowledge the specific defective language first, then state what verified authority remains. Courts that catch a hidden substitution view it more harshly than the original error.

### 9. Draft corrected language only from the saved, checked authority

Once the cure is decided, draft the corrected wording. Run that wording through the full citation verification gate (see [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md)). A corrective notice that itself contains an error compounds the original problem.

### 10. Update tracking

If you maintain a defect register (see [`templates/RECTIFICATION_PLAN.md`](../templates/RECTIFICATION_PLAN.md) for the per-filing card structure), update it with:

- Disclosure decision
- Date and method of disclosure (if applicable)
- Replacement authority (if applicable)
- Status

### 11. Run Layer 5+ subsequent-history review

For any authority that will appear in a corrective filing or future filing, run the [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md) workflow. A corrective notice that introduces a Class 4 defect creates the same problem you're trying to fix.

### 12. Run the pre-filing gate

If a corrective notice or replacement filing is being prepared, run [PRE_FILING_CHECKLIST.md](PRE_FILING_CHECKLIST.md) before submission.

---

## Status Transitions

Use these statuses consistently in your rectification plan:

| Status | Meaning |
|---|---|
| `OPEN` | Defect identified but rectification card not complete |
| `RECTIFICATION PLAN DRAFTED` | Filed language, sources, accuracy distance, and likely cure are documented |
| `DISCLOSURE DECISION RECORDED` | Notice / oral / no-disclosure decision is recorded with reasons |
| `DISCLOSED` | Corrective notice filed or oral correction made and memorialized |
| `NO DISCLOSURE REQUIRED` | Nonmaterial issue; reasons recorded |
| `CLOSED` | All required correction, source, and gate steps complete |

---

## Definition of Done

A rectification is not done until:

- Every defect has a completed rectification card.
- The exact filed words are preserved (not edited away).
- Every defective and replacement authority has a saved local source path and SHA-256 hash.
- The accuracy-distance rating is assigned.
- Any replacement authority has been checked for subsequent history before use.
- The disclosure decision is recorded in writing with reasons.
- Any corrective filing has its own passing verification report and gate result.

---

## When To Talk To A Lawyer Before Filing A Corrective Notice

Disclosure decisions are legal decisions. Talk to a lawyer (even a one-off paid consultation) before filing a corrective notice if:

- The filing in question is currently being briefed or argued.
- Opposing counsel has not yet identified the defect.
- The defect involves a fabricated quote attributed to a court.
- Sanctions, fee-shifting, or contempt motions are pending or foreseeable.
- The case has high stakes (custody, criminal, large monetary).

A bad disclosure decision can be worse than the original defect. The cure should not become the next problem.

---

## Cross-References

- [CITATION_ERROR_TAXONOMY.md](CITATION_ERROR_TAXONOMY.md) — four error classes
- [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md) — verification process
- [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md) — Layer 5+ for replacement authorities
- [PRE_FILING_CHECKLIST.md](PRE_FILING_CHECKLIST.md) — pre-flight for corrective notices
- [`templates/RECTIFICATION_PLAN.md`](../templates/RECTIFICATION_PLAN.md) — per-filing rectification card
