# pro-se-ai-toolkit

> **Decentralize legal. Balance the power vacuum. Get this into the hands of the people.**

The open framework for pro se litigants using AI to organize a case, draft motions, and verify citations before filing — without walking into the AI sanctions trap that's already snared multiple represented attorneys.

This is the open-source companion to **[CourtDocs.io](https://courtdocs.io)** (the hosted commercial version). Same verification protocol, two access points: run it yourself with any AI coding agent, or use the polished hosted product.

📖 The story behind it: [STORY.md](STORY.md). The legal frame: [DISCLAIMER.md](DISCLAIMER.md). Read both.

---

## Why This Exists

Lawyers cost $300–$500/hour. Pro se litigants outnumber represented parties in family court, eviction court, small claims, and most state civil dockets. The system was built for represented parties; the procedural rules assume a lawyer on the other end.

AI changes the math — a motion that took a paralegal three hours costs minutes. But AI hallucinates: it generates fake cases, fabricated quotes, and overstated propositions, and it does so confidently. Pro se litigants who use AI without a verification system are walking into a sanctions trap.

This toolkit closes that gap. Not by being more careful — by making the failure mode structurally impossible.

---

## What You Get

| If you're worried about... | The toolkit gives you |
|---|---|
| AI fabricating a quote attributed to a real case | Mandatory source-text-and-hash verification before any cite goes in a filing |
| Citing a case that's been reversed | Layer 5+ subsequent-history workflow before any operative authority is filed |
| AI rubber-stamping its own verification | Blind cross-check protocol — independent session, no peeking |
| Disorganized files, missed deadlines | A drop-in case folder scaffold tuned for pro se work |
| Your court issuing an AI warning order | An incident response playbook for that exact scenario |
| Inconsistent agent behavior across sessions | A `CLAUDE.md` template that loads case context every session |

This is the Scrivener's Exception model in software: **you** select the document, **you** provide the facts, software formats and verifies, **you** review and sign. See [DISCLAIMER.md](DISCLAIMER.md) for the legal frame.

---

## Choose Your Path

**Path A — You've used Claude Code, Cursor, or a terminal.** Follow the 30-minute setup below. You'll have a working pro se case folder with verification gates by the end.

**Path B — You've only used ChatGPT in a browser.** The full toolkit's value requires Path A. Three options for you:

1. **Use the protocol manually.** Read [docs/CITATION_VERIFICATION_GATE.md](docs/CITATION_VERIFICATION_GATE.md) and apply it as a paper checklist with whatever AI you already use. You won't get the scripts, but you get the most important thing.
2. **Use [CourtDocs.io](https://courtdocs.io) instead.** Hosted, polished, no setup. Same verification protocol, point-and-click UI. Paid, but no install required.
3. **Get [consulting help](https://traviseric.com)** to set up Path A with someone walking you through it.

Don't bounce. The verification protocol is more important than which path you pick.

---

## Path A: 30-Minute Setup

Realistic time: **30 min if you're comfortable with a terminal, 60–90 min if you're new to it.** The CLAUDE.md customization is the longest single step.

### Prerequisites
- A working AI coding agent (Claude Code recommended; Codex / Cursor / Aider also work)
- Git installed
- Python 3.10+ (for the verification scripts)
- A free CourtListener API token — sign up at https://www.courtlistener.com/sign-in/

### 1. Clone the toolkit
```bash
git clone https://github.com/Traviseric/pro-se-ai-toolkit.git
cd pro-se-ai-toolkit
```

### 2. Read the disclaimer
[DISCLAIMER.md](DISCLAIMER.md) — non-negotiable. Five minutes. Read [STORY.md](STORY.md) and [docs/CITATION_VERIFICATION_GATE.md](docs/CITATION_VERIFICATION_GATE.md) when you have time, but those aren't blockers to setup.

### 3. Copy the case template into a new folder for your case
The case folder will contain private content. Don't put it inside this repo.
```bash
# Mac/Linux
cp -r case-template ~/MyCase

# Windows (PowerShell)
Copy-Item -Recurse case-template C:\MyCase
```

### 4. Customize `CLAUDE.md` in your case folder *(15–30 min done well)*
Open [`case-template/CLAUDE.md.template`](case-template/CLAUDE.md.template) — your starting point. Fill in:
- Your case caption (number, court, parties, judge / magistrate)
- Your jurisdiction's procedural rules
- Key deadlines (convert relative dates to absolute `YYYY-MM-DD`)
- Your one-paragraph theory of the case

This file is your AI agent's memory. Every session reads it. Done well, the agent won't ask you basic case questions every time.

### 5. Set up your CourtListener token
```bash
# Mac/Linux
export COURTLISTENER_TOKEN='your-token-here'

# Windows (PowerShell, persistent across sessions)
[System.Environment]::SetEnvironmentVariable('COURTLISTENER_TOKEN', 'your-token-here', 'User')
```
Verify with `python scripts/fetch_case_text.py "410 U.S. 113"`. You should get back the text of *Roe v. Wade*. If you don't, see [docs/COURTLISTENER_API_PATTERN.md](docs/COURTLISTENER_API_PATTERN.md).

### 6. (Optional) Bootstrap your AI agent setup
If your agent setup feels rough — context times slow, agent ignoring conventions — start at the sister repo: [github.com/Traviseric/best-practices](https://github.com/Traviseric/best-practices). Tool-agnostic foundations (CLAUDE.md, pre-commit gates, MCP optimization). Skip if your setup already works.

### 7. Open your AI agent in your case folder
```bash
cd ~/MyCase
claude    # or: codex / cursor / aider
```
Ask it: *"What case are we working on? What's the current focus?"* The agent should answer from your `CLAUDE.md`. If not, the file isn't loading — check the path.

You're ready. Draft your first motion using the [verification gate](docs/CITATION_VERIFICATION_GATE.md) and the [pre-filing checklist](docs/PRE_FILING_CHECKLIST.md).

---

## What's Inside

```
pro-se-ai-toolkit/
├── README.md                       # You are here
├── DISCLAIMER.md                   # The legal frame — Scrivener's Exception model
├── STORY.md                        # Why this exists
├── QUICKSTART.md                   # Setup walkthrough (deeper than the 30-min above)
├── CLAUDE.md                       # Pin for agents working on this repo
├── LICENSE                         # MIT
├── docs/
│   ├── CITATION_VERIFICATION_GATE.md       # The core process
│   ├── CITATION_ERROR_TAXONOMY.md          # Four classes of AI citation errors
│   ├── COURTLISTENER_API_PATTERN.md        # Working API integration with token auth
│   ├── SUBSEQUENT_HISTORY_CHECK.md         # Layer 5+ good-law verification
│   ├── BLIND_CROSS_CHECK_PROTOCOL.md       # Independent verification for high-stakes filings
│   ├── RECTIFICATION_PROTOCOL.md           # When you find a defect in something already filed
│   ├── PRE_FILING_CHECKLIST.md             # Pre-flight for every filing
│   ├── AI_WARNING_INCIDENT_RESPONSE.md     # If your court issues an AI warning order
│   └── SETTING_UP_YOUR_AGENT.md            # Links the foundational agent setup
├── templates/                              # Per-filing artifacts
│   ├── CITATION_VERIFICATION_REPORT.md
│   ├── RECTIFICATION_PLAN.md
│   ├── citation_manifest.csv
│   └── fact_claim_manifest.csv
├── case-template/                          # Drop-in scaffold for a new case
│   ├── README.md.template
│   ├── CLAUDE.md.template
│   ├── .claudeignore
│   ├── 1_FILED/  2_MOTIONS/  3_EXHIBITS/
│   ├── _CITATION_SOURCES/                  # Verification system, seeded
│   └── deadlines/
└── scripts/
    ├── fetch_case_text.py                  # CourtListener case fetcher
    ├── extract_citations.py                # Pull citations from a draft
    └── run_pre_filing_gate.ps1             # Mechanical pre-flight check
```

---

## The Verification Rule

If you remember nothing else from this repo, remember this:

> **No motion gets filed unless every legal citation and every material factual assertion has (1) a saved source file in the filing's `_CITATION_SOURCES/` folder, (2) a SHA-256 hash of that source recorded in the manifest, and (3) a completed verification report comparing the filing's claims against the saved source.**

The shortcut — "the case exists, so the citation is fine" — is what gets pro se litigants sanctioned. Real cases get cited for fake quotes. Real cases get cited for propositions they don't actually support. The only defense is comparing the filing against the actual source, locally, before the filing leaves your computer.

Full process: [docs/CITATION_VERIFICATION_GATE.md](docs/CITATION_VERIFICATION_GATE.md).

---

## How to Audit a Project (Yours or a Friend's)

Open your AI agent in any case folder and paste:

```
Read the citation verification gate at:
https://raw.githubusercontent.com/Traviseric/pro-se-ai-toolkit/main/docs/CITATION_VERIFICATION_GATE.md

Then audit THIS case folder against the protocol. Check:
1. CLAUDE.md — exists? case caption complete? verification rules referenced?
2. Folder structure — _CITATION_SOURCES per filing? saved_sources populated?
3. Manifests — citation_manifest.csv and fact_claim_manifest.csv per filing?
4. Reports — CITATION_VERIFICATION_REPORT.md complete for every filed paper?
5. Any cite without a saved source and SHA-256 hash?

Give me a scorecard (1–10 per area) and specific recommendations.
```

The audit prompt itself is a copy of the protocol — your AI is auditing the case against the same standard you'll use to file new motions.

---

## Going Further

| Need | Resource |
|---|---|
| Hosted, polished version with UI | [CourtDocs.io](https://courtdocs.io) — paid skill packs for motions, exhibits, family court, small claims, financial forensics |
| Set up the toolkit with help | [Travis Eric — Consulting](https://traviseric.com) |
| Foundational AI agent setup | [github.com/Traviseric/best-practices](https://github.com/Traviseric/best-practices) — tool-agnostic principles for CLAUDE.md, pre-commit gates, MCP optimization |
| Community | [AI Builders Lab on Skool](https://www.skool.com/ai-builders-lab-6883) (general AI development; not legal-specific) |

---

## Contributing

PRs welcome — especially:
- **Jurisdiction-specific adapters** (state-by-state procedural rule cheat sheets)
- **Working API patterns** for other free legal research tools (Justia, Caselaw Access Project, Google Scholar)
- **Template improvements** based on real use
- **Failure-mode case studies** — anonymized stories of AI verification breakdowns and how to prevent them

What I won't merge:
- Anything that frames the toolkit as legal advice
- Anything that lowers the verification bar (e.g., "skip the SHA-256 step, the URL is fine")
- Anything jurisdiction-specific without a clear "for this jurisdiction only" label

---

## License

MIT. Use freely. **Not legal advice. See [DISCLAIMER.md](DISCLAIMER.md).**
