# CLAUDE.md

@AGENTS.md
@CONTEXT.md

Claude Code specifics:

- Workflow skills live in `.claude/skills/`: `grill`, `write-prd`, `prd-to-issues`, `tdd`.
- Permissions and hooks are in `.claude/settings.json`. A hook formats and lints every file you edit, and another blocks destructive shell commands. If a hook blocks you, don't try to work around it; tell the human.
- For broad codebase exploration, use a subagent and bring back a short summary.
