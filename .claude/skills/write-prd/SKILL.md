---
name: write-prd
description: Write a PRD in docs/prd/ from the decisions reached in a grill session. Use after grill, before breaking work into issues.
---

# Write PRD

Capture the agreed destination so any agent, in any later session, can build toward it.

## Steps

1. Confirm a grill session has happened in this conversation. If not, run `grill` first.
2. Copy `docs/prd/TEMPLATE.md` to `docs/prd/YYYY-MM-<feature-name>.md`.
3. Fill every section from the grill decisions. Use `CONTEXT.md` terms exactly.
   - **Implementation decisions:** name the modules and interfaces. If a decision is structural (new module, interface, dependency, data store), draft an ADR from `docs/adr/0000-template.md` with status `proposed` and link it.
   - **Testing decisions:** state the behaviours tests must prove, not test function names.
   - **Out of scope:** list what was explicitly ruled out in the grill.
   - **Open questions:** carry over anything unresolved, with an owner.
4. Set `Status: draft` and the confirmed risk tier.
5. Show the human the PRD and ask for approval: the feature's engineer for `low`, the tech lead for `medium` or `high`. Record the approver and date in the file.
6. Once approved, suggest running `prd-to-issues`.

## Rules

- Do not invent requirements that weren't discussed. Put gaps in Open questions.
- Keep it short enough to read in five minutes.
