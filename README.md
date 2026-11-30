# agentic-sdlc-starter

A Python template repo that implements **Stage 1 (Supervised)** of the agentic SDLC for a 2–3 engineer team using Claude Code.

One agent, one repo, specs before code, CI as the gate, and a human merging every PR. The aim for the first two weeks is a spec-first habit and baseline numbers, not speed.

## What's inside

| Piece | Files | Purpose |
| --- | --- | --- |
| Agent context | `AGENTS.md`, `CLAUDE.md`, `CONTEXT.md` | Commands, golden rules, when to stop, domain language |
| Decisions | `docs/adr/` | ADR template, plus ADRs adopting ADRs and Stage 1 |
| Specs | `docs/prd/TEMPLATE.md` | PRD format the agent fills after a grill session |
| Workflow skills | `.claude/skills/{grill,write-prd,prd-to-issues,tdd}` | grill → PRD → vertical-slice issues → test-first PR |
| Guardrails | `.claude/settings.json`, `.claude/hooks/` | Allow/ask/deny permissions; blocks force-push, merges, `.env` reads, infra changes; auto-format and lint on every edit |
| CI gates | `.github/workflows/ci.yml`, `Makefile` | ruff, mypy (strict), pytest with 80% coverage, gitleaks, required PR labels |
| GitHub process | `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/slice.yml`, `scripts/setup_github.sh` | Evidence-based PRs, slice issues, labels, branch protection |
| Learning loop | `docs/agentic-sdlc/corrections-log.md`, `scripts/agent_metrics.py` | Friday retro numbers and the Stage 2 promotion gate |
| Team rules | `docs/agentic-sdlc/stage-1-mvp.md`, `decision-rights.md` | Setup checklist, weekly rhythm, who decides what |

## Getting started

1. **Create your repo from this template** (GitHub: *Use this template*), or copy the files into an existing repo.
2. **Install tools:** [uv](https://docs.astral.sh/uv/), the [GitHub CLI](https://cli.github.com/) and Claude Code.
3. **Check it works locally:**

   ```bash
   uv sync
   make check
   ```

4. **Configure GitHub** (repo admin):

   ```bash
   scripts/setup_github.sh
   ```

   This creates the labels and protects `main` (green CI, one approving review, resolved conversations).

5. **Work through the setup checklist** in [`docs/agentic-sdlc/stage-1-mvp.md`](docs/agentic-sdlc/stage-1-mvp.md): edit `AGENTS.md`, write ADR 0003 for your architecture, seed `CONTEXT.md`, set `CODEOWNERS`.
6. **Run your first feature** in Claude Code:

   ```text
   /grill   I want learners to earn points for completing lessons
   /write-prd
   /prd-to-issues
   /tdd     #12
   ```

   An engineer watches each session; a human reviews and merges the PR.

## Every PR

- Labels: `agent` or `human`, plus `risk:low|medium|high` (CI fails without them).
- Evidence: the `make check` output, plus screenshots for user-facing changes.
- Reviewers who fix agent output add the `correction` label and a row to the corrections log.

## Friday retro (30 min)

```bash
uv run python scripts/agent_metrics.py --since 2026-12-01
```

Turn every correction that appeared twice into a check. Prefer, in order: a ruff rule or type → a test → a hook pattern in `.claude/hooks/guard_bash.py` → a skill edit → a line in `AGENTS.md`.

## Moving to Stage 2

When the gate in `stage-1-mvp.md` is met (10 agent PRs merged, 3 corrections turned into checks, CI required, no leaked secrets), record it in an ADR. Then start single unattended AFK runs in a sandbox.

## Optional upgrades

- Swap or extend the skills with [mattpocock/skills](https://github.com/mattpocock/skills) (`npx skills@latest add mattpocock/skills`).
- Add `pre-commit` with ruff and gitleaks if you want the same checks before every commit.
