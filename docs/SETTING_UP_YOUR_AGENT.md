# Setting Up Your AI Agent For Pro Se Case Work

This toolkit assumes you have a working AI coding agent (Claude Code, Codex, Cursor, or Aider) installed and configured. If you don't, this doc points you at the foundational setup.

---

## Foundation: The Sister Repo

For the foundational AI agent setup — how to write a `CLAUDE.md`, how to set up pre-commit hooks, how to manage MCP servers, how to organize documentation — see:

**[github.com/Traviseric/best-practices](https://github.com/Traviseric/best-practices)**

That repo covers the tool-agnostic principles. This repo (`pro-se-ai-toolkit`) covers the legal-specific layer on top of that foundation.

You don't strictly need to read `best-practices` first, but if your agent setup feels rough — long context times, agent not following your conventions, silent failures on commits — start there. The foundation matters more than the legal-specific work.

---

## Minimum Setup For Pro Se Case Work

If you only do these four things, you'll have a working setup:

### 1. CLAUDE.md in your case folder

This is the file your AI agent reads on every session. It tells the agent:
- What case this is
- What jurisdiction
- Where files live (lookup table)
- What conventions you follow
- The verification rules

Use [`case-template/CLAUDE.md.template`](../case-template/CLAUDE.md.template) as a starting point. Keep it under 100 lines (60 is better). Long CLAUDE.md files waste context tokens every session.

### 2. .claudeignore in your case folder

Tells the agent which files to skip when searching. Without it, the agent reads `node_modules`, large PDFs, and archived files — wasting context.

The toolkit's [`case-template/.claudeignore.template`](../case-template/.claudeignore.template) (TODO if not yet created) is a good starting point. Always exclude:

- Binary files (PDFs, docx, xlsx) — convert to markdown if the agent needs to read them
- `_CITATION_SOURCES/saved_sources/*.pdf` — large opinion PDFs that have markdown equivalents
- Old archives
- Anything with credentials or secrets

### 3. Pre-commit hook for build / lint check

If you're tracking your case in git, a pre-commit hook can catch broken builds before they hit the repo. For a pro se case, this might be:

- A script that validates your motion drafts against jurisdiction rules
- A citation-extraction script that flags any cite without a manifest entry
- A pre-filing checklist runner

See `best-practices` for the general pattern. Adapt for your jurisdiction.

### 4. CourtListener API token in environment

The verification gate depends on it. Get a free token at https://www.courtlistener.com/help/api/rest/ and set:

```bash
# Mac/Linux
export COURTLISTENER_TOKEN='your-token-here'

# Windows (PowerShell, persistent)
[System.Environment]::SetEnvironmentVariable('COURTLISTENER_TOKEN', 'your-token-here', 'User')
```

See [COURTLISTENER_API_PATTERN.md](COURTLISTENER_API_PATTERN.md) for the full setup.

---

## Tool-Specific Notes

### Claude Code

- Install: https://docs.anthropic.com/claude/docs/claude-code
- Reads `CLAUDE.md` automatically.
- Use `/init` in your case folder to bootstrap a `CLAUDE.md` if you don't have one.

### Codex

- Reads `AGENTS.md` by convention. Either:
  - Use `AGENTS.md` as your primary playbook, or
  - Use the [AGENTS.md entrypoint contract pattern](https://github.com/Traviseric/best-practices/blob/main/docs/AGENTS_MD_CONTRACT.md) to point Codex at your `CLAUDE.md`.

### Cursor

- Reads `.cursorrules` for project-specific instructions.
- Mirror your `CLAUDE.md` content in `.cursorrules`, or use a pointer file.

### Aider

- Use `--read` to pin specific files into context every session. Pin your `CLAUDE.md` and your `_CITATION_SOURCES/SOURCE_INDEX.md`.

All four work for pro se case management. Pick the one you're already comfortable with — switching agents mid-case adds risk without benefit.

---

## A Verification-Aware Prompt Pattern

Whenever you ask your agent to draft motion language, use this structure:

```text
DRAFT REQUEST: <what you want drafted>

CITATIONS REQUIRED: <list specific cases / rules you've already verified>

VERIFIED SOURCES IN CONTEXT:
- <case_name>: see _CITATION_SOURCES/<slug>/opinion.txt
- <case_name>: see _CITATION_SOURCES/<slug>/opinion.txt

INSTRUCTIONS:
1. Use only citations from the VERIFIED SOURCES list above.
2. For every quoted passage, include a pin cite to the page or paragraph
   in the saved source, and confirm the quote appears verbatim in the
   source file before writing it.
3. Do not introduce additional citations. If you believe additional
   authority would strengthen the argument, list candidate cases
   separately for me to verify before drafting includes them.
4. Do not answer from memory about case content. Use only the saved
   source files I have provided.
```

The instruction "do not answer from memory" is load-bearing. Without it, AI tools will fill gaps with plausible-sounding content that may or may not be in the source — the exact failure mode that triggers AI sanctions.

---

## Cross-References

- [github.com/Traviseric/best-practices](https://github.com/Traviseric/best-practices) — foundational AI agent setup
- [`case-template/CLAUDE.md.template`](../case-template/CLAUDE.md.template) — pro se case CLAUDE.md starter
- [COURTLISTENER_API_PATTERN.md](COURTLISTENER_API_PATTERN.md) — API token setup
- [CITATION_VERIFICATION_GATE.md](CITATION_VERIFICATION_GATE.md) — the gate the agent setup supports
