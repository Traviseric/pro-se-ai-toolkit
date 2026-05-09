# Citation Error Taxonomy

**Purpose:** A context document an AI agent (or human) loads before reviewing a filing for citation defects. It enumerates the four classes of citation errors that have produced sanctions or warning orders, with worked examples. Use it together with [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md).

> ⚠️ Read [DISCLAIMER.md](../DISCLAIMER.md) first.

---

## Why a Taxonomy

A citation can be wrong in qualitatively different ways, and the verification check that catches one class often misses the others. A "citation exists" check is enough for Class 1 and useless against Classes 2-4. **Most AI-generated citation defects are Class 2 or Class 3.** Class 4 trips up even careful pro se litigants relying on outdated research memos.

**Every cite in a draft filing must be checked against all four classes before signing.**

---

## Class 1 — Fabricated Case (citation does not exist)

**Definition.** The case name and reporter citation correspond to no real opinion. The reporter volume, page, and court combination is fictional.

**Detection.** Cheapest class to catch. Lookups in CourtListener citation lookup, the Caselaw Access Project static archive, or your jurisdiction's official appellate web archive return nothing. Volume / year sanity checks catch the obvious cases (e.g., a P.3d cite dated before 2000, an F.3d cite dated before 1993, a U.S. cite with a volume number above 600).

**Canonical example.** *Al-Hamim v. Star Hearthstone, LLC*, 2024 COA 128, ¶ 25 (Colo. App. Nov. 21, 2024) — appellant's brief cited eight fake Colorado cases with plausible-looking reporter strings (e.g., *Beck v. Tibbetts*, 967 P.2d 150 (Colo. 1998); *Jankowski v. Cross*, 672 P.2d 1178 (Colo. App. 1983)). None existed. The Colorado Court of Appeals declined sanctions on first occurrence but issued a warning that "future submissions of generative-AI-fabricated authorities may result in sanctions." *Al-Hamim* ¶¶ 39-41. This is one of the leading public Colorado AI sanctions precedents — every pro se litigant in Colorado state court should read it.

**What catches it.** Citation existence check (Layer 1). See [COURTLISTENER_API_PATTERN.md](COURTLISTENER_API_PATTERN.md).

**Working sources for Layer 1:**
- `POST https://www.courtlistener.com/api/rest/v4/citation-lookup/` with `Authorization: Token <your-token>` — preferred live citation lookup. Accepts `text=<blob>` or `volume=<n>&reporter=<reporter>&page=<page>`.
- `https://static.case.law/<reporter-slug>/<volume>/cases/<page>-NN.json` — pre-2018 cases via Caselaw Access Project static archive.
- Your jurisdiction's official court opinions archive (e.g., for Colorado: `https://www.coloradojudicial.gov/system/files/opinions-<yyyy>-<mm>/<docket>-PD.pdf` for state appellate post-2018).

---

## Class 2 — Real case, fabricated quote

**Definition.** The case is real and properly cited, but the passage in quotation marks attributed to it does not appear in the opinion. **The fabricated language often *sounds* judicial** — it tracks the doctrine and uses appropriate vocabulary — which is why this is the most insidious class. Existence checks pass. Citation lookup passes. The quote is still fake.

**Detection.** Search the verbatim opinion text for the exact quoted phrase. If zero matches, the quote is fabricated. **Do not paraphrase the search.** Match punctuation, capitalization, and word order. Watch for ellipses bridging non-adjacent passages, which sometimes hide a fabrication inside a real quote.

**Worked example (synthetic — illustrating the failure mode).**

A brief cites a real state supreme court case for the proposition that the court must consider whether the late filing was "the result of unavoidable hindrance or accident, or reliance on a promise made by the adverse party," with quotation marks around that phrase and a pin cite to a real page in the opinion.

When the verifier downloads the opinion text and searches for "unavoidable hindrance," "promise made," or any combination of the quoted terms — zero matches. The phrase isn't in the opinion. The case is real; the quote is AI-generated.

**Subtype: word-substitution within quotation marks.** A close cousin where most of the quote is real but one or two operative words have been changed. Functionally indistinguishable to a court — the quote is still false. Caught by the same Layer 2 check, provided the search is for the exact altered phrase.

For example, an opinion's actual text might read "potentially harmful to the opposing side's case." The brief quotes it as "potentially **prejudicial**." The single-word substitution still constitutes a fabricated quotation attributed to the court.

**What catches it.** Quote search against the verbatim opinion text (Layer 2). Citation existence checks alone do not catch Class 2.

---

## Class 3 — Real case, wrong proposition

**Definition.** The case is real and properly cited, but the brief uses the case to support a legal proposition the case does not actually hold. The case may have *mentioned* the topic, but the holding, the operative test, the controlling factor, or the rule the case actually adjudicates is materially different from what the brief asserts.

**Detection.** Read the surrounding 200-500 characters of the citation in the draft, identify the proposition the brief is attaching to the cite, and compare it against the actual holding. The cleanest test is: **"If opposing counsel pulled the opinion and read it cold, would they say the brief's proposition is supported?"**

Two common failure modes within Class 3:

- **Wrong-rule fit.** The case actually addresses Rule X, but the brief cites it for Rule Y. (Example: the brief cites a Rule 60(b) default-judgment case as Rule 6(b) extension-of-time authority. Both rules use related "excusable neglect" language; the case turns on the different rule.)
- **Holding / dictum confusion.** A line in the opinion says something close to the proposition, but it's dictum, a parenthetical, or a citation to other authority — not the holding. The brief presents it as a holding.

**Worked example (synthetic).**

A brief cites a real state supreme court case for the proposition that the state "adopted the equitable framework articulated by the United States Supreme Court" in a particular federal case as "the operative test." The brief lists the federal case's four-factor test as the controlling state law test.

When the verifier reads the opinion, the case actually says the state's analysis "is **not unlike** the balancing test established by the United States Supreme Court" — the opposite of "adoption." The opinion explicitly states the state's test is "not identical to" the federal test. And the case is procedurally a default-judgment opinion under Rule 60(b)(1), not the extension-of-time situation under Rule 6(b)(2) the brief is arguing.

The case is real. The cite is real. The proposition is wrong on multiple grounds — wrong-rule fit AND overstated adoption. Both are Class 3 defects.

**What catches it.** Layer 3 — proposition match. Layer 4 — rule fit. Both require reading the actual opinion in context, not a string match. **This is exactly the kind of nuanced reading an LLM with the opinion text in context handles well, and that a regex handles badly.** The verification has to use an AI as a verifier — but only one with the actual source text loaded, never one answering from memory.

---

## Class 4 — Real case, but reversed, abrogated, or overruled

**Definition.** The case is real, the proposition is what the case actually says, the quote (if any) is verbatim — but the case is no longer good law. Subsequent appellate history has reversed, abrogated, or overruled the cited holding. Citing it as live authority is an error of currency.

**Detection.** A subsequent-history check is required for every case cited as supporting authority. Free starting points: WebSearch negative-treatment searches, Google Scholar's "How cited" / "Cited by" view, the case page on CourtListener, and your jurisdiction's appellate docket pages. Google Scholar and CourtListener are useful screening tools, but they are not editorial citators. For operative authority, run the Layer 5+ workflow in [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md).

**Worked example.** An AI citation audit memo marks a state intermediate appellate decision "VERIFIED, retain as is." The audit is correct that the case exists. But the state supreme court has since reversed it on the operative point. Citing the intermediate appellate opinion as live authority on that point is a Class 4 defect — and an "AI verified" stamp on it is exactly the kind of false-confidence trap that triggers sanctions.

**What catches it.** Subsequent-history check. The CourtListener case page (`/opinion/<id>/`) lists subsequent treatment. WebSearch with the case name and "reversed" or "rev'd" returns the higher-court opinion. **Critically — neither static.case.law nor a CAP citation existence check tells you a case has been reversed.**

**Recommendation.** When a case is reversed in part and affirmed in part, cite the subsequent appellate decision rather than the lower opinion, even when the lower opinion's surviving holding is what you want. It removes the disclosure burden and avoids the impression of misleading by omission.

---

## How the Four Classes Intersect with Verification Layers

| Layer | What it does | Catches |
|---|---|---|
| 1. Citation existence | Confirm the cite maps to a real case (CourtListener citation lookup, static.case.law, official court source) | Class 1 |
| 2. Verbatim quote search | Grep the opinion text for any quoted passage attributed to the case | Class 2 (and the subtype) |
| 3. Proposition match | Read the opinion enough to confirm the brief's proposition is supported | Class 3 (holding / dictum) |
| 4. Rule fit | Confirm the case actually addresses the rule the brief is invoking | Class 3 (wrong-rule fit) |
| 5. Subsequent history | Screen whether the cite is still good law | Class 4 |
| 5+. Deep subsequent history | WebSearch + Google Scholar + CourtListener, plus KeyCite / Shepard's for foundational authority | Class 4 |

**A defective filing typically has more than one class of error in the same paragraph.** A complete verification has to apply all layers to every cite, not just the cheapest one.

---

## Recurring Failure Mode: AI Self-Audits

In every documented hallucination incident I've observed, **the AI tool that produced the bad citation also ran a self-audit pass and marked the bad citation "VERIFIED."** Models are bad at recognizing their own errors when re-reading their own output.

**Rule.** Never trust an AI self-audit. The verification check must read the **actual opinion text** and run the five layers above against it. If the opinion text is not loaded into context, the verification did not happen — regardless of whatever output the audit produced.

For the highest-stakes filings, see [BLIND_CROSS_CHECK_PROTOCOL.md](BLIND_CROSS_CHECK_PROTOCOL.md) — a separate AI session that doesn't see the first session's verdicts.

---

## See Also

- [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md) — the operational process
- [COURTLISTENER_API_PATTERN.md](COURTLISTENER_API_PATTERN.md) — Layer 1 working pattern
- [SUBSEQUENT_HISTORY_CHECK.md](SUBSEQUENT_HISTORY_CHECK.md) — Layer 5+ workflow
- [BLIND_CROSS_CHECK_PROTOCOL.md](BLIND_CROSS_CHECK_PROTOCOL.md) — independent verification for high-stakes filings
- [RECTIFICATION_PROTOCOL.md](RECTIFICATION_PROTOCOL.md) — already-filed defect workflow
- *Al-Hamim v. Star Hearthstone, LLC*, 2024 COA 128 — leading Colorado AI sanctions precedent
- *Mata v. Avianca, Inc.*, 678 F. Supp. 3d 443 (S.D.N.Y. 2023) — leading federal AI sanctions precedent
- *Park v. Kim*, 91 F.4th 610 (2d Cir. 2024) — Second Circuit referred attorney to Grievance Panel for AI-fabricated case in reply brief
