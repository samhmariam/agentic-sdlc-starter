# 0002. Adopt the agentic SDLC at Stage 1 (Supervised)

- Status: accepted
- Date: 2026-11-30
- Decider: tech lead

## Context

We are a team of 2–3 AI engineers using coding agents for most implementation. Unstructured agent use produces code that doesn't match intent and drifts from our architecture. We want agents to take on more work over time, but only as fast as we can verify it.

## Decision

- Standardise on Claude Code, configured by `CLAUDE.md`, `AGENTS.md` and `.claude/settings.json`.
- Every feature follows grill → PRD → issues → test-first implementation.
- Stage 1 rules: an engineer watches every agent session; no unattended runs; a human merges every PR; CI must pass.
- Track agent PRs, reverts and corrections; review them every Friday.
- Move to Stage 2 only when the promotion gate in `docs/agentic-sdlc/stage-1-mvp.md` is met.

## Consequences

- Slower than "let the agent run" for the first two weeks, in exchange for a baseline and habits we can build on.
- Repeated review corrections must become lint rules, tests or skill edits, so the harness improves weekly.
