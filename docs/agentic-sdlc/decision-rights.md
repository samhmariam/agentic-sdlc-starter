# Decision rights and risk tiers

TL = tech lead · Eng = engineer who owns the feature · Peer = the other engineer.
Agents propose with a recommendation; the named human decides.

| Area | Human decides | Agent may do | Agent must stop when |
| --- | --- | --- | --- |
| Intent and scope | Eng with founder; TL if roadmap changes | Draft PRD, raise questions | Requirement is ambiguous or conflicts with the PRD |
| Architecture | TL: boundaries, interfaces, dependencies, ADRs | Internals behind an approved interface | A change crosses a module boundary |
| Data | TL: migrations, retention, deletion, PII | Read-only queries, test data | Anything destructive or irreversible |
| Security | TL: auth, secrets, permissions, new tools/MCP servers | Apply existing patterns | A permission would need to widen |
| Code | Peer approves medium/high risk; Eng approves low | Implement, test, refactor, open PRs | Three failed attempts at the same check |
| Release | TL (Stage 1: all releases) | Nothing in production | Always |
| Harness | TL approves changes to `AGENTS.md`, CI, lint, settings | Propose new checks | A change would weaken a gate |

## Risk tiers

| Tier | Examples | Reviewer |
| --- | --- | --- |
| `risk:low` | Copy, styles, tests, internal tooling, refactors behind stable interfaces | Eng |
| `risk:medium` | New user-facing behaviour inside existing modules | Peer |
| `risk:high` | Auth, payments, data migrations, public APIs, infra, customer data | Peer reads the code; TL approves |
