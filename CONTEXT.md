# CONTEXT.md — domain language

Agents and humans use these words, with these meanings, in code, issues, PRDs and commits.
The founder and tech lead seed it with the ~20 most-used terms in week 1; anyone may propose additions in a PR.

| Term | Meaning | Not to be confused with |
| --- | --- | --- |
| _Customer_ | _Replace with your own terms_ | |

## Process terms

| Term | Meaning |
| --- | --- |
| PRD | Product requirements document in `docs/prd/`: problem, solution, user stories, decisions, out of scope |
| Vertical slice | An issue that crosses every layer it needs and delivers one testable behaviour |
| AFK | An issue an agent may run unattended (enabled from Stage 2) |
| HITL | An issue that needs a human in the loop |
| Risk tier | `low`, `medium` or `high`; decides who reviews and releases (see `docs/agentic-sdlc/decision-rights.md`) |
| Correction | A review comment that fixes something an agent got wrong; logged, and turned into a check when it repeats |
| Evidence | Test output, screenshots or logs attached to a PR so reviewers check behaviour, not just the diff |
