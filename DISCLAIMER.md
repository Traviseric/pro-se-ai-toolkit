# Disclaimer — The Legal Frame

This toolkit operates inside an established legal framework for non-attorney document preparation. **It does not constitute legal advice and does not create an attorney-client relationship.** Read this document before using any part of the toolkit.

---

## The Scrivener's Exception Model

This toolkit follows the same legal framework used by every commercial document-preparation service (LegalZoom, Rocket Lawyer, etc.) — the **Scrivener's Exception**, established and refined through years of state-bar settlements and case law.

The model has four constraints, and the toolkit's architecture enforces each one:

1. **You select the document type.** The toolkit doesn't decide what you should file. It doesn't recommend "you should sue for X" or "you should file a Y motion." Your AI agent helps you draft the document *you've decided to file*.
2. **You provide the facts.** The software doesn't invent facts about your case. The verification gate explicitly blocks any factual assertion that doesn't trace to a saved primary record or a clear personal-knowledge basis.
3. **The software formats and verifies.** The toolkit's job is to organize information into court-compliant templates and verify that every cited authority actually supports what the filing claims. That's document preparation work — not the practice of law.
4. **You review and take responsibility.** Every filing has your signature on it. The verification gate produces a report you can show the court if asked. **You are the litigant; the software is the scrivener.**

This is the architecture that lets non-attorney document preparation services exist legally. The toolkit is purpose-built to operate inside it.

---

## The Four Defenses

Beyond the Scrivener's Exception, three additional legal frameworks support the right to use these tools:

| Defense | Strength | Anchor |
|---|---|---|
| **First Amendment** | Strong | *Upsolve, Inc. v. James* — non-attorney guidance to pro se litigants protected as speech |
| **Scrivener's Exception** | Strong | LegalZoom and similar settlements with state bars |
| **No Attorney-Client Relationship** | Very strong | Restatement (Third) of the Law Governing Lawyers; multi-layer disclaimers |
| **Access to Justice** | Policy | Court statistics: pro se litigants are the majority in many state-court dockets |

These are the same defenses the broader pro-se-tooling industry relies on. They are well-established. None of them require you to be a lawyer.

---

## What This Toolkit Will Not Do

| The toolkit will... | The toolkit will NOT... |
|---|---|
| Help you organize your case files | Tell you whether to file a particular motion |
| Format documents to procedural-rule standards | Decide which arguments are strongest in your case |
| Verify every citation against the saved opinion text | Predict whether you'll win |
| Block filings with unverified citations | Negotiate with opposing counsel as your representative |
| Track deadlines and run pre-filing checks | Appear in court |
| Catch the most common AI failure mode (fabricated quotes / wrong propositions) | Eliminate all risk of error in legal work |

If your matter requires the things in the right column, you need a lawyer — even briefly, for a paid consultation or limited-scope representation.

---

## Where a Lawyer Adds Judgment AI Can't

Pro se with the right tooling is not desperate. It's empowered — for the wide middle ground of cases where representation isn't economically viable but the work still has to be done correctly.

That said, here are the situations where a lawyer's judgment is the high-leverage purchase. None of these are "you can't do it pro se" — they're "this is where a few hundred dollars of real legal counsel is the best money you can spend":

- **Criminal exposure** (yours or anyone else's). Always.
- **Child custody contested by represented counsel.** AI can help you draft; a family-law attorney can help you read the room.
- **Immigration consequences** of any other matter. Always cross-check.
- **Sanctions, contempt, or fee-shifting motions** pending or foreseeable. These are litigation-strategy decisions, not document prep.
- **High-value commercial disputes** (>$50K, complex contracts, regulatory overlap).
- **Statute of limitations decisions** when timing is non-obvious.
- **Disclosure decisions** (when to tell the court something — see [docs/RECTIFICATION_PROTOCOL.md](docs/RECTIFICATION_PROTOCOL.md)).

If you can't afford a lawyer outright, before deciding pro se is your only option:

- **State legal-aid organizations** for low-income litigants (income limits vary by state)
- **Lawyer referral services** with reduced-fee initial consultations (typically $25–$50 for 30 minutes)
- **Self-help centers** at most courthouses
- **Limited-scope representation** ("unbundled" services) — many lawyers will handle specific tasks for a flat fee even if they won't take the whole case
- **Law school legal clinics** (free; often handle family, immigration, housing, eviction)

Use the toolkit to multiply whatever legal resources you can access. Don't use it to replace them when they're available and affordable.

---

## Sanctions Risk Is Real

Multiple courts have sanctioned litigants — including represented attorneys — for filing AI-generated false citations. Notable cases:

- ***Mata v. Avianca, Inc.***, 678 F. Supp. 3d 443 (S.D.N.Y. 2023) — attorney sanctioned for ChatGPT-fabricated cases.
- ***Park v. Kim***, 91 F.4th 610 (2d Cir. 2024) — Second Circuit referred attorney to its Grievance Panel for citing an AI-fabricated case in a reply brief; appeal decided on the merits separately.
- ***Al-Hamim v. Star Hearthstone, LLC***, 2024 COA 128 (Colo. App. Nov. 21, 2024) — pro se litigant warning for fabricated citations in appellate brief; the leading public Colorado AI sanctions precedent.

**The risk isn't theoretical.** Pro se status does not insulate you from sanctions — courts increasingly view "I used AI" as an admission of negligence, not a defense.

This toolkit's verification gate is a direct response to that risk. The architecture makes the dominant failure mode (fabricated quotes attributed to real cases, real cases cited for wrong propositions) structurally hard to commit. **Use the gate. Don't skip a step.**

---

## Attestation By Use

By using this toolkit, you acknowledge:

1. **You are responsible for verifying every citation, every rule, and every procedural step against your own jurisdiction's authoritative sources** — even when the toolkit's verification gate has marked them as PASS.
2. **You are responsible for the content of every document you sign and file.** The toolkit's output is a draft until you sign it.
3. **The author is not your lawyer**, has not reviewed your case, has no knowledge of your case, and is not responsible for the outcome of your matter.
4. **The toolkit is provided "as is"**, without warranty of any kind. The MIT license at [LICENSE](LICENSE) governs the software; nothing in the license or the documentation creates legal-advice liability.

---

## Two Paths, One Frame

If the technical setup of the open toolkit isn't right for you, **[CourtDocs.io](https://courtdocs.io)** is the hosted commercial version operating under the same Scrivener's Exception model. Same legal frame, same verification protocol, point-and-click UI, paid skill packs by case type.

The legal frame above applies to both products equally.

---

## License

The code and documentation in this repository are licensed under the MIT License. See [LICENSE](LICENSE).

> **Nothing in this license, this disclaimer, or the documentation constitutes legal advice or a guarantee of fitness for any particular legal matter. The toolkit is software for document preparation. Legal judgment is yours.**
