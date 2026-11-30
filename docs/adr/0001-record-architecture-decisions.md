# 0001. Record architecture decisions as ADRs

- Status: accepted
- Date: 2026-11-30
- Decider: tech lead

## Context

Agents read the repo, not our heads. Decisions that live only in chat or memory get re-litigated or quietly broken by agents that can't see them.

## Decision

Every structural decision (module boundaries, public interfaces, new dependencies, data stores, auth, infrastructure) gets a short ADR in `docs/adr/`, numbered in order, using `0000-template.md`. The tech lead approves ADRs. Agents may draft them but never mark one `accepted`.

## Consequences

- Agents must read relevant ADRs before structural changes and stop if a change would contradict one.
- Superseded ADRs stay in place, marked `superseded by NNNN`, so history is preserved.
