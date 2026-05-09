# AI Warning Incident Response

If a court has issued an AI warning order in your case — or in a case you're following — this is the protocol for responding without making things worse.

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first. **If you have actually received an AI warning order, talk to a lawyer before filing anything in response.** A bad response can be worse than the original warning. The guidance below is procedural, not legal advice.

---

## What An AI Warning Order Is

A judicial order entered after a court identifies AI-generated false content in one of your filings. Common forms:

- **Show cause order.** Court orders you to appear and explain why sanctions should not be imposed.
- **Warning without sanctions.** Court documents the AI failure on the record, declines sanctions on first occurrence, but warns that future incidents will result in sanctions.
- **Disclosure requirement.** Court orders that all future filings disclose AI use and certify human verification.
- **Sanctions order.** Court imposes monetary sanctions, fee-shifting, dismissal, or referral to disciplinary authorities (for licensed attorneys).

The leading public Colorado AI sanctions precedent is *Al-Hamim v. Star Hearthstone, LLC*, 2024 COA 128 (Colo. App. Nov. 21, 2024) — a pro se appellate brief case where the court found eight fabricated citations and issued a warning. The leading federal precedent is *Mata v. Avianca, Inc.*, 678 F. Supp. 3d 443 (S.D.N.Y. 2023). Both opinions are worth reading in full if you are responding to a warning.

---

## Hour One: Stop Filing

The most common amplifying mistake is filing a quick "I'll do better next time" response without verifying it. **Do not file anything in the next 24 hours.** Triage first:

1. Read the order multiple times. Note every specific defect the court identified.
2. Read every other filing you've made in the case in the last 30 days. Are any of them affected by the same failure mode?
3. Read your current drafts. Don't file any of them until they've been through a fresh verification gate that takes the warning into account.

---

## Day One: Triage Everything Already Filed

Apply the [Citation Verification Gate](CITATION_VERIFICATION_GATE.md) **retroactively** to every filing in the case. Build an audit roadmap:

```text
Filing                    | Date filed | Defects found | Status
--------------------------|------------|---------------|----------
Motion for X              | 2026-01-15 | None          | CLEAR
Reply to Motion for Y     | 2026-02-20 | 1 Class 2     | OPEN — see rectification plan
Notice of Z               | 2026-03-01 | None          | CLEAR
...
```

Use the format in [`templates/RECTIFICATION_PLAN.md`](../templates/RECTIFICATION_PLAN.md) for any defect found.

**Critical rule:** keep the audit roadmap private until you've decided which defects require disclosure. Do not publish it. Do not include it in court filings unless directed by counsel. The roadmap is your work product.

---

## Days Two-Seven: Decide Disclosure

For each defect found in the retroactive audit, apply the [RECTIFICATION_PROTOCOL.md](RECTIFICATION_PROTOCOL.md) workflow. Specifically the disclosure decision step.

**Talk to a lawyer at this stage if at all possible.** Disclosure decisions are legal decisions:

- Do you have a duty of candor obligation to disclose to the court?
- Does the rule of professional conduct apply to pro se litigants in your jurisdiction? (Often yes.)
- Will opposing counsel discover the defect on their own? If so, your disclosure protects credibility; their disclosure damages it.
- What is the procedural posture of the case? Some defects are moot if the underlying motion has already been ruled on.
- Will the disclosure require correcting cited authority across multiple filings, or just one?

**Common disclosure paths:**
- **Corrective notice.** A short filing identifying the specific defective language, withdrawing it, and (if applicable) substituting verified authority. Do not bury the correction in a substantive filing.
- **Oral correction.** Stated on the record at the next hearing, then memorialized in writing.
- **No disclosure.** Only for genuinely nonmaterial defects, and only with documented reasoning. **Do not choose this path lightly.**

---

## Build (Or Adopt) A Verification System

Whatever process led to the warning is the process you have to change. The minimum:

1. **A citation gate.** Every cite has a saved source, a SHA-256 hash, and a verification report. See [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md).
2. **A pre-filing checklist** that includes citation gate completion. See [PRE_FILING_CHECKLIST.md](PRE_FILING_CHECKLIST.md).
3. **A blind cross-check** for every high-stakes filing. See [BLIND_CROSS_CHECK_PROTOCOL.md](BLIND_CROSS_CHECK_PROTOCOL.md).
4. **An incident log.** Every time the gate catches a defect, record what almost slipped through. The log shows the court (if asked) and you (always) where the system is improving.

Adopting a documented verification system is also the strongest defense in any subsequent sanctions hearing. *I responded to the warning by building this system, applying it retroactively, and disclosing every defect found* is a much better story than *I'll be more careful*.

---

## What Not To Do

- **Don't ignore the order.** Courts that issue warnings track who responds and how. Silence reads as defiance.
- **Don't argue the order was wrong.** Even if you believe the court misread your filing, this is not the moment to litigate the warning. File the response, comply with the disclosure requirement, build the verification system.
- **Don't blame the AI.** "ChatGPT did it" is not a defense. *You* signed the filing. Courts know AI tools fabricate; the question is whether you had a verification system that should have caught it.
- **Don't promise a system you don't have.** If you tell the court you've adopted a verification protocol, **actually adopt one.** A future failure of a publicly-claimed system is much worse than the original error.
- **Don't argue the failure was harmless.** Even if the underlying argument was correct, the false citation undermined the filing's credibility. Acknowledge the defect, fix it, move on.

---

## What To Tell The Court

If the order requires a written response, the strongest structure is short and specific:

1. **Acknowledgement.** State that the court's findings are accurate and that the filing contained AI-generated content that did not match the cited source.
2. **Specific accountability.** Identify the specific defective language. Don't be vague.
3. **Retroactive review.** State that you have applied the same verification standard to all prior filings in the case (or are in the process of doing so) and identify any additional defects found.
4. **Forward verification.** State the specific verification system you have adopted (cite the protocol). Be concrete: saved sources, hashes, reports, blind cross-check for high-stakes filings.
5. **Compliance with disclosure terms.** State that you understand the disclosure requirements going forward and will comply.

**Don't pad.** A two-page concrete response is more credible than a ten-page apology.

---

## Long-Term

The next year of your case will be different. Plan for it:

- **Every filing takes longer.** The verification gate is real work — typically 1-3 hours per filing, more for high-stakes briefs.
- **The court is watching.** Courts that have issued AI warnings often pay closer attention to the warned party's filings. Errors that would be glossed over for other parties will be flagged.
- **Opposing counsel may exploit it.** Expect motions framing your AI use as a litigation strategy concern. Have your verification documentation ready to attach.
- **Future motions to seal or limit AI-generated content** are becoming common. Track your jurisdiction's rule developments.
- **Sanctions exposure persists.** A second incident is much worse than the first. Build for the case where the AI fails again — what does the verification gate need to do to catch it?

The warning is recoverable. The second incident usually isn't.

---

## Cross-References

- [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md) — the gate to adopt going forward
- [CITATION_ERROR_TAXONOMY.md](CITATION_ERROR_TAXONOMY.md) — what to look for in retroactive audit
- [RECTIFICATION_PROTOCOL.md](RECTIFICATION_PROTOCOL.md) — per-defect cure and disclosure workflow
- [BLIND_CROSS_CHECK_PROTOCOL.md](BLIND_CROSS_CHECK_PROTOCOL.md) — for high-stakes responses
- [PRE_FILING_CHECKLIST.md](PRE_FILING_CHECKLIST.md) — before any post-warning filing
