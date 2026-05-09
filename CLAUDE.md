# Project: pro-se-ai-toolkit

## What This Is
Public toolkit for pro se litigants using AI coding agents to organize a case, draft motions, and verify citations before filing. Foundation playbook; advanced workflow content lives in paid consulting at traviseric.com.

## Lookup Table
| Concept | Files | Search Terms |
|---------|-------|--------------|
| Repo entry point | README.md | start here, what's inside |
| Legal disclaimers | DISCLAIMER.md | not legal advice, when to hire a lawyer, sanctions risk |
| Origin narrative | STORY.md | Ward order, why this exists, 80/20 |
| 30-min setup | QUICKSTART.md | new user path, env vars, case folder |
| The verification gate | docs/CITATION_VERIFICATION_GATE.md | block filing, source priority, SHA-256 |
| Citation error classes | docs/CITATION_ERROR_TAXONOMY.md | fabricated case, fabricated quote, wrong rule, subsequent history |
| CourtListener API | docs/COURTLISTENER_API_PATTERN.md | token auth, citation lookup, fallback |
| Subsequent history | docs/SUBSEQUENT_HISTORY_CHECK.md | KeyCite, Shepard's, good law |
| Blind cross-check | docs/BLIND_CROSS_CHECK_PROTOCOL.md | independent verification, fresh session |
| Rectification | docs/RECTIFICATION_PROTOCOL.md | already-filed defect, disclosure |
| Pre-filing checklist | docs/PRE_FILING_CHECKLIST.md | pre-flight, manifest verification |
| AI warning response | docs/AI_WARNING_INCIDENT_RESPONSE.md | court issued warning, what to do |
| Agent setup | docs/SETTING_UP_YOUR_AGENT.md | links best-practices repo |
| Templates | templates/*.md, *.csv | verification report, manifests, plan |
| Case scaffold | case-template/ | drop-in folder, _CITATION_SOURCES |
| Scripts | scripts/*.py, *.ps1 | fetch_case_text, validate_filing, gate |
| Sister repo | https://github.com/Traviseric/best-practices | foundational AI agent setup |

## Conventions
- **Loud disclaimers.** Every doc that gives procedural guidance must include or link to DISCLAIMER.md. No doc reads as "legal advice."
- **Tool-agnostic.** "AI coding agent" — not "Claude." Examples may use Claude Code; the patterns transfer.
- **Synthetic examples only.** No real case content. Use fictional case names (Smith v. Jones, ABC Corp. v. XYZ LLC). Never reference actual cases the author was party to.
- **Jurisdiction-flagged.** Colorado-specific content labeled clearly. State that other jurisdictions differ.
- **The 80/20 rule.** Foundation content is public. Advanced workflow (multi-instance orchestration, motion drafting pipelines, evidence connection mapping, gap analysis) stays paid.
- **Don't lower the verification bar.** Every contribution must preserve "saved source + SHA-256 + verification report" as the gate. No shortcuts.

## Privacy Rules — Critical
The author is a pro se litigant in real cases. **Never publish:**
- Real case numbers from any of the author's pending or past matters
- Real party names, magistrate / judge names, opposing counsel names
- Specific defects from actual filings (defect register entries, audit roadmap data)
- Actual court orders or filings from the author's matters
- Worked examples that tie a public case citation to the author's specific use of it (the cases themselves are public; the author's use is private)
- Financial data, email contents, OAuth credentials, real evidence files
- Any content from the author's private case folders (located outside this repo)

**When sanitizing source material:** replace specific cases with synthetic hypotheticals (e.g., *Smith v. Jones, 123 F.3d 456*) or with public AI sanctions precedents that are not the author's cases (*Mata v. Avianca*, *Park v. Kim*, *Al-Hamim v. Star Hearthstone*). Use *Roe v. Wade*, 410 U.S. 113 as a smoke-test citation when one is needed.

## Current Focus
v0.1 release: foundation docs, headliner verification protocol, case-template scaffold, utility scripts. Next: jurisdiction-specific adapters, working API patterns for additional legal research tools.
