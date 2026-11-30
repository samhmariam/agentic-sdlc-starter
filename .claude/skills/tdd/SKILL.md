---
name: tdd
description: Implement one GitHub issue with red-green-refactor test-driven development, then open a PR with evidence. Use whenever writing or changing behaviour in src/.
---

# TDD

Implement exactly one issue, test first, and hand back a PR a reviewer can trust.

## Steps

1. **Load the issue** (`gh issue view <n>`) and its PRD. Check every "Blocked by" issue is closed; if not, stop.
2. **Branch:** `git switch -c <n>-<short-slug>`.
3. For each acceptance criterion, loop:
   1. **Red** — write one test that expresses the criterion through public behaviour. Run `uv run pytest -x` and confirm it fails *for the right reason*.
   2. **Green** — write the minimum code to pass. Run the tests again.
   3. **Refactor** — tidy names and structure with tests green. Keep modules deep and interfaces small.
4. Run `make check`. Fix every failure at the root. Never skip, delete or loosen a test, rule or type to get green.
5. If the same check fails after three honest attempts, stop and explain what you tried.
6. **Commit** with a message that references the issue (`Closes #<n>`).
7. **Open the PR** with `gh pr create`, filling `.github/pull_request_template.md`:
   - label `agent` plus the issue's `risk:*` label;
   - paste the test summary from `make check`;
   - list anything you were unsure about.

## Rules

- Test behaviour, not implementation details; avoid mocking the code under test.
- One issue per PR. If you discover more work, propose a new issue instead of expanding scope.
- Don't push to `main` and don't merge. A human merges.
