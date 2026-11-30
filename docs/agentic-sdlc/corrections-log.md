# Corrections log

Add a row whenever a reviewer fixes something an agent got wrong. On Friday, any pattern that appears twice becomes a check.
Prefer, in order: a lint rule or type → a test → a hook → a skill edit → a line in `AGENTS.md`.

| Date | PR | What the agent got wrong | Fix applied | Check added (link) |
| --- | --- | --- | --- | --- |
| 2026-12-01 | #12 | _Example: called the DB from a route handler_ | _Moved to repository layer_ | _ruff banned-api rule, PR #14_ |
