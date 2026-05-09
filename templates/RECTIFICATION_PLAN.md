# Rectification Plan

**Filing name:** [filed paper name]
**Filed date:** [date filed]
**Court / case:** [court and case number]
**Prepared date:** [date]
**Prepared by:** [name]
**Current status:** OPEN

> Use this template when a citation defect is found in an already-filed paper. See [`docs/RECTIFICATION_PROTOCOL.md`](../docs/RECTIFICATION_PROTOCOL.md) for the full process. **Disclosure decisions are legal decisions — talk to a lawyer before filing a corrective notice.**

---

## Filed Paper Snapshot

| Item | Value |
|---|---|
| Filed source path | `[path]` |
| Filed PDF path | `[path]` |
| Filed PDF SHA-256 | `[hash or N/A]` |
| Verification folder | `[path]/_CITATION_SOURCES` |

**Do not edit the filed source text to hide or clean up the defect.** Preserve the filed language here and correct it through the cure decision below.

---

## Source Ledger

Record every defective and replacement authority checked. **A search result is not a source.**

| Source ID | Authority | Local path | SHA-256 | Role | Status |
|---|---|---|---|---|---|
| S1 | [case/rule/statute] | `[path]` | `[hash]` | Defective authority / replacement authority | CHECKED / PENDING |

---

## Defect Cards

Copy this card once per defect.

### [Defect ID] — [Short name]

**Filed language:**
[Exact sentence or paragraph from the filed paper.]

**Filed proposition:**
[The legal proposition the filed sentence tried to support. Split mixed propositions into separate cards.]

**Defect class / severity:**
[Class 1/2/3/4] — [critical/major/minor]

**Defective authority checked:**
- Authority: [case/rule/statute]
- Local source: `[path]`
- SHA-256: `[hash]`
- Finding: [quote not found / wrong rule fit / bad law / inaccurate paraphrase / etc.]

**Controlling or better authority found:**
- Authority: [case/rule/statute]
- Local source: `[path]`
- SHA-256: `[hash]`
- Verified support: [short, source-grounded description]
- Subsequent-history status: [PASS / PENDING / NOT REQUIRED]

**Accuracy distance:**
[Exact support / Accurate paraphrase / Narrowing required / Adjacent support only / Wrong-rule fit / Fabricated quote / No authority found]

**Proposed corrected wording:**
[Safe wording for a corrective notice, oral script, or future filing. Do not include any authority not saved and checked.]

**Cure decision:**
[Withdraw quote only / Substitute authority / Narrow proposition / Withdraw proposition / Corrective notice / Oral correction / No disclosure]

**Disclosure recommendation:**
[Required / Not required], because [specific reason tied to materiality, case, timing, and defect class].

**Status:**
[OPEN / RECTIFICATION PLAN DRAFTED / DISCLOSURE DECISION RECORDED / DISCLOSED / NO DISCLOSURE REQUIRED / CLOSED]

---

## Corrective Language

Use this section only after the defect cards are complete.

```text
[Draft corrective notice paragraph or oral correction script.]
```

Authorities relied on in the corrective language:

| Authority | Source ID | Subsequent-history status | Included in gate? |
|---|---|---|---|
| [authority] | [S#] | [PASS/PENDING] | [yes/no] |

---

## Disclosure Decision

| Question | Answer |
|---|---|
| Is the defect material to a live issue? | [yes/no] |
| Does it involve fabricated quoted words? | [yes/no] |
| Does it cite a real case for a wrong rule or proposition? | [yes/no] |
| Has opposing counsel or the court already flagged citation reliability? | [yes/no] |
| Is a hearing imminent? | [yes/no/date] |
| Did you consult a lawyer before deciding? | [yes/no] |
| Chosen disclosure path | [corrective notice / oral correction / no disclosure] |
| Reason | [short explanation] |

---

## Required Updates Before Closing

- [ ] Source ledger updated with all local paths and hashes.
- [ ] Each defect card complete: filed language, defect class, accuracy distance, cure decision, disclosure decision.
- [ ] Corrective filing, if any, has its own verification folder and passing gate result.
- [ ] Subsequent-history check complete for any replacement authority.
- [ ] Final human review completed.

---

## Signoff

I reviewed the saved local sources identified above and compared the filed language against those sources.

`/s/ [name]`
Date: [date]
