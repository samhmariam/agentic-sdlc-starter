# Stage 1 — Supervised (the MVP), weeks 1–2

One agent, one repo, specs before code, CI as the gate, a human merging every PR.
The goal is a spec-first habit and a baseline of numbers, not speed.

## Setup checklist (about 3 engineer-days)

TL = tech lead, Eng = any engineer.

- [ ] **TL** — Edit `AGENTS.md`: real build/test commands, 5–10 golden rules, folder map. Keep it under a page.
- [ ] **TL** — Write ADR 0003 describing the current architecture and module boundaries (`docs/adr/0000-template.md`).
- [ ] **Founder + TL** — Seed `CONTEXT.md` with the 20 most-used domain terms.
- [ ] **Eng** — Run `scripts/setup_github.sh` to create labels and protect `main` (needs repo admin and `gh` logged in).
- [ ] **Eng** — Confirm CI is green on `main` and required for merge.
- [ ] **TL** — Review `.claude/settings.json`: add any project-specific deny rules. Give agents scoped tokens, never personal keys.
- [ ] **Everyone** — Install Claude Code and open the repo once so the hooks and skills load. Run `/grill` to check.
- [ ] **Eng** — Create the corrections log (`corrections-log.md` here, or a shared Sheet with the same columns).
- [ ] **Team** — Run one real feature end to end: grill → PRD → issues → supervised build → PR.

## Rules while in Stage 1

- An engineer watches every agent session. No unattended runs.
- A human merges every PR, including low risk.
- Every PR is labelled `agent` or `human`, and carries a risk tier label.
- Reviewers label PRs `correction` when they had to fix agent output, and log what they fixed.
- Reverts of agent PRs get the `revert` label.

## Weekly rhythm

1. **Monday, 30 min** — triage the backlog; pick the week's features; assign owners.
2. **Daily** — grill/PRD/issues for new features; supervised builds; review and merge.
3. **Friday, 30 min retro** — run `uv run python scripts/agent_metrics.py`; read the corrections log; turn every repeated correction into a lint rule, test, `AGENTS.md` line or skill edit. Prefer a check over prose.

## Promotion gate to Stage 2 (all must be true)

- [ ] At least **10** agent PRs merged.
- [ ] Every feature in the period went grill → PRD → issues.
- [ ] At least **3** corrections turned into automated checks.
- [ ] CI required on `main`.
- [ ] No leaked secrets.

When the gate is met, the tech lead records it in a new ADR and the team starts Stage 2 (single unattended AFK runs in a sandbox).
