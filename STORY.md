# Why This Exists

## The Mission

**Decentralize legal. Balance the power vacuum. Get this into the hands of the people.**

Lawyers cost $300–$500 an hour. In family court, in eviction court, in small claims, in most state civil dockets — pro se litigants outnumber represented parties. The system was built for represented parties. The procedural rules, the pleading conventions, the citation expectations — all of it assumes a lawyer on the other end. Most pro se litigants meet that system without the tooling that lawyers take for granted, and they get crushed by procedure long before anyone reaches the merits.

AI changes the math. A motion that took a paralegal three hours costs minutes. Citation research that required a Westlaw subscription is now possible against free databases. Document formatting that demanded a litigation secretary now happens by template. The bar that kept self-represented litigants from competing — sheer volume of skilled time — is collapsing.

But there's a catch. AI hallucinates. It generates fake cases, fabricated quotes, and overstated propositions, and it does so confidently. Pro se litigants who use AI without a verification system are walking into a sanctions trap that's already snared multiple represented attorneys (*Mata v. Avianca*, *Park v. Kim*) and at least one pro se appellate brief (*Al-Hamim v. Star Hearthstone*).

**This toolkit closes that gap.** It's the verification framework that lets pro se litigants use AI safely — not by being more careful, but by making the failure mode structurally impossible.

---

## The Verification Gap

The dominant AI failure mode in legal work isn't fake case names that don't exist anywhere. Those are easy to catch. The dominant failure mode is *real cases used wrong*: a real opinion cited for a quote that isn't in it, or a real opinion cited for a holding the case doesn't actually support, or a real opinion that's been reversed but the AI's training data hasn't caught up.

Existence checks pass. Citation lookups pass. The AI even self-audits its own work and stamps it "VERIFIED." The brief gets filed. The court reads the cited case. The cited case doesn't say what the brief claims it says. The court issues a warning, sanctions, or a fee-shifting order.

**The fix isn't "trust AI less."** That's the advice every lawyer gives, and it doesn't scale. The fix is structural:

1. **Save the source locally.** Not the AI's summary — the actual opinion text, downloaded with hash verification.
2. **Compare the filing against the source.** Every quote, every proposition. By search, not by trust.
3. **Verify the case is still good law.** Subsequent history is a separate check.
4. **Block the filing if any of those is incomplete.** Not "warn." Not "remind." Block. The gate has to be mechanical.

That's what's in this repository: the verification gate, the folder structure, the citation manifest CSVs, the CourtListener API integration with token authentication that actually works, the blind cross-check protocol that prevents one AI session from rubber-stamping another's work, and the templates for everything in between.

---

## How I Know It Works

I'm a pro se litigant. I built this system because I needed it.

A motion I filed cited two real cases for propositions the cases didn't actually support — the dominant failure mode described above. The court flagged it. I had a choice: stop using AI, or build a verification system rigorous enough that the failure couldn't recur.

I built the system. I retroactively audited every prior filing. I rebuilt my workflow around a verification gate where no filing leaves the folder until every cite has a saved source, a SHA-256 hash, and a passing verification report. That's the system in this repo.

This isn't theoretical. It's the same system I run today.

I'm publishing it because every pro se litigant using AI is one filing away from the same trap, and most of them don't know it yet. The verification gap is a public-interest problem, not a private one.

---

## Two Paths, Same Mission

This open-source toolkit is one of two products built around the same mission of decentralized legal access:

- **[pro-se-ai-toolkit](https://github.com/Traviseric/pro-se-ai-toolkit)** — the open framework. MIT-licensed. Run it yourself with any AI coding agent (Claude Code, Codex, Cursor, Aider). For technical users and for power users who want full control.
- **[CourtDocs.io](https://courtdocs.io)** — the hosted, polished version. Paid. Skill packs for specific case types (motions, exhibits, family court, small claims, etc.). For non-technical users and for litigants who want a turnkey workflow without setting up scripts.

Same mission, different access point. Pick whichever matches your comfort level. The verification protocol is the same in both.

---

## What's In This Toolkit (and What's Not)

**In the open repo:**
- The full citation verification gate, including the four-class error taxonomy and Layer 5+ subsequent-history workflow
- Working CourtListener API integration with token authentication
- Templates for citation manifest, fact-claim manifest, verification report, rectification plan
- A drop-in case folder scaffold with `CLAUDE.md.template` tuned for pro se case work
- Pre-filing checklist and mechanical gate runner
- Blind cross-check protocol for high-stakes filings
- AI warning incident response playbook (if your court has issued one)

**Lives at CourtDocs.io (paid skill packs):**
- Hosted intake, document generation, and exhibit packaging UIs
- Full motion-builder pipeline with caption automation
- Financial forensics workflow (bank statement analysis)
- Audio transcription, PDF form filling, family/small-claims/eviction packs
- Case-monitoring dashboards and deadline alerts
- B2B / law-firm seat licensing

**Available via [consulting](https://traviseric.com):**
- Multi-instance audit orchestration for high-volume cases
- Evidence connection mapping methodology
- Setup help for non-technical users adopting the toolkit
- Custom workflow integration for pro se programs and legal-aid organizations

---

## What This Is Not

This toolkit is not legal advice, and software is not a lawyer. The verification gate prevents the most common AI failure mode; it does not make legal arguments for you, decide which motions to file, or predict outcomes. **You select what to file. You provide the facts. You sign the document. You're responsible for it.**

That's the Scrivener's Exception model — the doctrinal framework that lets non-attorney document preparation work exist legally. See [DISCLAIMER.md](DISCLAIMER.md) for the full legal frame.

If your matter has high stakes (criminal exposure, child custody where the other side has counsel, complex commercial disputes), the right tool is a lawyer, even a one-off paid consultation or limited-scope representation. This toolkit is for the wide middle ground: cases where representation isn't economically viable but the work still has to get done correctly.

---

## What I Don't Publish

Per privacy and pending-matter considerations:

- The actual court order that triggered this work isn't published here.
- The specific case number, parties, and venue aren't identified.
- The case-specific citations that prompted the verification work are referenced only by their public reporter citations, not by my use of them.
- My ongoing audit findings, defect register, and filing-by-filing review live in my private case files. The *templates* for those artifacts are public; my data isn't.

The narrative above is the story. The system is in the docs. Your case is yours to build.

**Use the gate. Don't skip a step. Good luck.**
