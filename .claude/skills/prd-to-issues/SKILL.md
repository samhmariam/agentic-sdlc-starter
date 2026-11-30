---
name: prd-to-issues
description: Break an approved PRD into vertical-slice GitHub issues with dependencies, risk tier and AFK/HITL tags. Use after write-prd is approved.
---

# PRD to issues

Turn the PRD into a backlog of small, independently testable slices.

## Steps

1. Read the approved PRD in `docs/prd/`. Stop if its status isn't `approved`.
2. Draft slices. Each slice must be **vertical**: it crosses every layer it needs and ends in one behaviour a user or test can observe. Reject horizontal slices like "build the database layer".
3. Order slices so the first is a thin tracer bullet through the whole feature, and later ones widen it.
4. For each slice write:
   - **Title** — the behaviour, in `CONTEXT.md` terms.
   - **Acceptance criteria** — 2–5 checkable statements; these become the tests.
   - **Blocked by** — other slices that must merge first.
   - **Risk tier** — inherit from the PRD unless the slice is clearly lower or higher.
   - **Mode** — `hitl` for everything in Stage 1. Mark `afk` only as a *candidate* for later stages: small, low-risk, fully covered by its acceptance criteria.
5. Show the list to the human for approval before creating anything.
6. On approval, create the issues with the GitHub CLI using the `slice` issue template fields, for example:

   ```bash
   gh issue create --title "Award points on lesson completion" \
     --label "slice,hitl,risk:low" \
     --body-file /tmp/slice-1.md
   ```

   Body sections: PRD link, Acceptance criteria, Blocked by, Notes.
7. Reply with the issue numbers in build order.

## Rules

- One slice should fit in a single focused agent session. If not, split it.
- Never create issues before the human approves the list.
