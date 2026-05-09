# Quickstart — First 30 Minutes

A step-by-step path for a pro se litigant who has never used this toolkit before. Assumes you already have an AI coding agent installed (Claude Code, Codex, Cursor, or Aider) and a working terminal.

If you don't have an AI agent set up yet, start with [github.com/Traviseric/best-practices](https://github.com/Traviseric/best-practices) — it's the foundational setup this toolkit builds on.

---

## Prerequisites (5 min)

- A working AI coding agent (Claude Code recommended; Codex / Cursor / Aider also work)
- Git installed
- Python 3.10+ (for the verification scripts)
- A free CourtListener API token — sign up at https://www.courtlistener.com/help/api/rest/

---

## Step 1: Clone the Toolkit (2 min)

```bash
git clone https://github.com/Traviseric/pro-se-ai-toolkit.git
cd pro-se-ai-toolkit
```

Read these in order before going further:
1. [DISCLAIMER.md](DISCLAIMER.md) — the legal limits. Non-negotiable.
2. [STORY.md](STORY.md) — why this exists.
3. [docs/CITATION_VERIFICATION_GATE.md](docs/CITATION_VERIFICATION_GATE.md) — the core process.

---

## Step 2: Set Up Your Case Folder (5 min)

The `case-template/` folder is a drop-in scaffold for a new pro se case. Copy it somewhere outside this repo (your case folder will have private content; you don't want it in a public repo).

```bash
# Mac/Linux
cp -r case-template ~/MyCase
cd ~/MyCase

# Windows (PowerShell)
Copy-Item -Recurse case-template C:\MyCase
Set-Location C:\MyCase
```

Open `CLAUDE.md` in your case folder and fill in:
- **Case Caption** — your case number, parties, court, judge / magistrate
- **Jurisdiction** — state and county (this drives which procedural rules apply)
- **Key Deadlines** — upcoming hearings, response deadlines, statute of limitations
- **Theory of the Case** — one paragraph: what you're trying to accomplish

This file becomes your AI agent's primary context. Every new session reads it.

---

## Step 3: CourtListener API Token (3 min)

Get your free token at https://www.courtlistener.com/help/api/rest/.

Set it as an environment variable:

```bash
# Mac/Linux — add to ~/.bashrc or ~/.zshrc to persist
export COURTLISTENER_TOKEN='your-token-here'

# Windows (PowerShell) — persistent
[System.Environment]::SetEnvironmentVariable('COURTLISTENER_TOKEN', 'your-token-here', 'User')
```

Test it:

```bash
python scripts/fetch_case_text.py --citation "410 U.S. 113"
```

You should get back the full text of *Roe v. Wade*. If you get an authentication error, see [docs/COURTLISTENER_API_PATTERN.md](docs/COURTLISTENER_API_PATTERN.md) — it covers the exact header format CourtListener requires.

---

## Step 4: Open Your AI Agent in the Case Folder (1 min)

```bash
cd ~/MyCase    # or wherever you put your case folder
claude         # or: codex, cursor, aider
```

Your agent should automatically read `CLAUDE.md`. Confirm by asking:

> "What case are we working on? What's the current focus?"

The agent should answer with content from your `CLAUDE.md`. If it doesn't, the file isn't being loaded — check the path and filename.

---

## Step 5: Draft Your First Motion (variable time)

Walk your agent through the standard process:

1. **Research first.** Ask the agent to identify the controlling rule and the strongest 3-5 supporting cases for your argument. *Do not let the agent write the motion yet.*
2. **Verify each case.** For every case the agent suggests, run:
   ```bash
   python scripts/fetch_case_text.py --citation "<the citation>"
   ```
   This downloads the full opinion to your case folder. The agent must read it before quoting it.
3. **Build the citation manifest.** Copy `templates/citation_manifest.csv` into your motion's `_CITATION_SOURCES/` folder. Add one row per citation: citation, local source path, SHA-256 hash, the proposition you're citing it for, and the pin cite that supports that proposition.
4. **Draft the motion.** Now the agent can write. Every cite goes in the manifest first.
5. **Verify.** Before filing, run through [docs/PRE_FILING_CHECKLIST.md](docs/PRE_FILING_CHECKLIST.md). Every row of the manifest must have `verified=true`.
6. **Cross-check.** For high-stakes motions, do a [blind cross-check](docs/BLIND_CROSS_CHECK_PROTOCOL.md) — open a fresh AI session that doesn't know what you drafted, hand it the saved sources, and ask it to verify the proposition independently.

---

## Step 6: When Things Go Wrong

- **The court rejects your filing.** Read the rejection carefully. If it's a procedural defect, fix and refile. If it's a citation defect, see [docs/RECTIFICATION_PROTOCOL.md](docs/RECTIFICATION_PROTOCOL.md).
- **The court issues an AI warning order.** Stop filing. Read [docs/AI_WARNING_INCIDENT_RESPONSE.md](docs/AI_WARNING_INCIDENT_RESPONSE.md). Take it seriously.
- **You catch a defect in a paper you've already filed.** Don't just edit a future draft. Use the rectification workflow — disclose the defect to the court before opposing counsel finds it.

---

## What To Do Next

After your first successful motion, you'll have:
- A working `CLAUDE.md` for your case
- A populated `_CITATION_SOURCES/` folder for that motion
- A verification report you can show the court if asked

Keep doing this for every filing. The investment in the gate compounds — by your third motion, the system runs in 30 minutes instead of three hours, and you've eliminated the single most common pro se sanction risk.

---

## Help

- **GitHub Issues** for bugs, missing API patterns, jurisdiction-specific gaps
- **[Travis Eric — Consulting](https://traviseric.com)** for one-on-one help with your specific case workflow

Good luck.
