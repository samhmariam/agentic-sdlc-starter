# AGENTS.md

Instructions for every coding agent working in this repo. Keep this file under a page:
it loads on every turn. Put anything longer in a skill or in `docs/`.

## Commands

- Install: `uv sync`
- Test: `uv run pytest`
- Lint: `uv run ruff check .` (auto-fix: `uv run ruff check --fix .`)
- Format: `uv run ruff format .`
- Types: `uv run mypy`
- Everything CI runs: `make check`

Run `make check` before you say a task is done. A task is not done while it fails.

## Golden rules

1. **No code without an issue.** Every change traces to a GitHub issue, and every issue to a PRD in `docs/prd/`.
2. **Test first.** Use the `tdd` skill: write a failing test, make it pass, then refactor.
3. **Use the domain language** in `CONTEXT.md`. If a term is missing, ask; don't invent one.
4. **Respect the ADRs** in `docs/adr/`. If a change would contradict one, stop and ask.
5. **Never weaken a check.** Don't skip, delete or loosen tests, lint rules, type checks or CI to get green.
6. **No justifying comments.** Fix the root cause instead of explaining a workaround in a comment.
7. **No new dependencies** without a human decision recorded in an ADR.
8. **Never touch secrets or production.** No `.env` files, credentials, deploys or destructive git commands.
9. **Small vertical slices.** One issue, one PR, one behaviour a user could notice.

## Stop and ask a human when

- the issue is ambiguous, or conflicts with its PRD or an ADR;
- the change crosses a module boundary, changes a public interface, or touches auth, payments, data migrations or customer data (risk tier **high**);
- you have tried three times and the same check still fails.

## Workflow (Stage 1: supervised)

`grill` → `write-prd` → `prd-to-issues` → implement one issue with `tdd` → open a PR using the template.
An engineer watches every session and a human merges every PR.

## Where things live

| Path | What |
| --- | --- |
| `src/app/` | Application code |
| `tests/` | Tests, mirroring `src/app/` |
| `docs/adr/` | Architecture decisions (read before structural changes) |
| `docs/prd/` | Live PRDs (deleted when shipped) |
| `docs/agentic-sdlc/` | How this team works with agents |
| `CONTEXT.md` | Domain glossary |
| `.claude/skills/` | Workflow skills |
