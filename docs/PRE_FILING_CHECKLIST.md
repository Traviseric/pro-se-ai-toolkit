# Pre-Filing Checklist

A one-page checklist to run by hand before any motion or brief is filed. Tape it to your monitor or print it.

This checklist supplements (does not replace) the [Citation Verification Gate](CITATION_VERIFICATION_GATE.md). The gate handles cite-by-cite verification; this checklist handles everything else.

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first. This checklist reduces some risks; it does not eliminate them, and it is not legal advice.

---

## A. Before Opening The Filing System

- [ ] **Citation gate populated and signed.** Every cite in the filing is `PASS` in `<filing-folder>/_CITATION_SOURCES/CITATION_VERIFICATION_REPORT.md`. No `REWRITE REQUIRED`. No `REMOVE`. No `UNVERIFIED`.
- [ ] **No open rectification loop.** If this filing corrects or relies on an already-filed paper with defects, the [RECTIFICATION_PROTOCOL.md](RECTIFICATION_PROTOCOL.md) has been followed and the disclosure decision is recorded.
- [ ] **Quoted passages copy-pasted, not retyped.** Every passage in quotation marks was pasted from the cached opinion text. **No retyping from memory or from an AI summary.**
- [ ] **Subsequent-history check.** For every case cite, you have either (a) confirmed no adverse subsequent history via the [Layer 5+ workflow](SUBSEQUENT_HISTORY_CHECK.md), or (b) cited the controlling later opinion.
- [ ] **Rule version current.** Every rule cite reflects the current rule numbering as of the file date. **No federal-rule numbering bleed-through.** (AI tools commonly use F.R.C.P. numbering when state procedural rules are slightly different.)
- [ ] **Statute version current.** Every statutory cite is to the version effective at the relevant date, with any session-law changes accounted for.
- [ ] **Internal cross-references correct.** Every reference to "Exhibit X" or "Affidavit ¶ Y" actually exists at that label in the supporting document.
- [ ] **Caption matches the case.** Court, division, case number, parties, and any "n/k/a" alternate names are exactly as they appear on the docket.
- [ ] **Conferral certificate truthful.** If the filing requires conferral with the other side, the certificate accurately describes the actual outreach (date, channel, response received). **Don't characterize an out-of-office auto-reply as a substantive position.**

## B. Identity, Signature, And Service

- [ ] **Signature block correct.** Your name, address, phone, and email match all other recent filings.
- [ ] **Date is correct.** No leftover date from the prior draft.
- [ ] **Certificate of service lists every appearing party.** Counsel of record at the correct firm address and email. Self-represented parties at the address on the docket.
- [ ] **Page count under any applicable cap.** Procedural rule limits (jurisdiction-specific) and any case-specific case-management-order caps have not been exceeded.

## C. AI-Use Disclosure

This section is most important if your court has issued an AI warning order, but it's good practice everywhere.

- [ ] **Every cite has an AI provenance check.** For every case or rule cite, you know whether it came from an AI output (Claude / Gemini / ChatGPT / deep-research / etc.), and if so you personally verified it against the cached opinion text. Cites you could not verify are removed.
- [ ] **No "VERIFIED by AI audit" reliance.** You have not relied on any AI's self-audit pass marking a cite verified. The verification was done by you reading the opinion or by an AI **with the opinion text in context** (not from memory).
- [ ] **Quote alterations disclosed.** Any quoted passage that was edited from the original (capitalization change, ellipsis, brackets) shows the alteration. **No silent edits.**

## D. Last Sanity Reads

- [ ] **Read the filing front to back, out loud, once.** Catches the embarrassing typo and the sentence that doesn't quite make sense.
- [ ] **Read the WHEREFORE / Relief Requested last.** Confirm the relief you are asking for is the relief you actually want. Pro se filers often draft the body, then never re-read the prayer for relief — and end up asking for the wrong thing.
- [ ] **Open the filing in PDF preview.** The DOCX → PDF conversion sometimes drops the signature block, misformats a table, or splits a heading awkwardly across pages.
- [ ] **Sleep on it if there is time.** A re-read 12 hours later catches things the same-day read misses. **Skip only if the deadline is in <12 hours.**

## E. After Submission

- [ ] **Save the filing system's confirmation number** in the filing folder as `efile_confirmation.txt` along with timestamp.
- [ ] **Update master deadline tracker.** Your deadline file reflects the filing.
- [ ] **Update CLAUDE.md "Current Focus"** if this filing changes the active threads.

---

## Decline-To-File Conditions

**Do not file if any of these is true.** Wait, fix, and re-run the checklist:

1. Any cite is `REWRITE REQUIRED`, `REMOVE`, or `UNVERIFIED` in the gate.
2. Any known already-filed defect has no rectification plan or disclosure decision.
3. The quoted passage attached to a cite was not copy-pasted from the cached opinion.
4. The filing relies on a case that was reversed or abrogated, and the brief does not cite the controlling later opinion.
5. A conferral certificate would be inaccurate.
6. **You are within 30 minutes of a deadline and discovering errors.** A late filing with a clean record is recoverable. A timely filing with hallucinated authority creates the next AI-warning order.

---

## When This Checklist Itself Is Wrong

Update it. Every time a defect makes it past the current version of the checklist, that's a missing item. Add the line so the next filing catches it.

Treat the checklist as a living document — your verification system should evolve faster than the AI failure modes it's defending against.
