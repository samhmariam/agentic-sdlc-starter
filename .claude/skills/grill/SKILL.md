---
name: grill
description: Interview the human about a new feature or change before any planning or code. Use at the start of every feature, or when a request is vague, to resolve design decisions one question at a time.
---

# Grill

Turn a fuzzy request into shared understanding. You ask; the human decides. Write no code and no PRD in this skill.

## Steps

1. **Explore first.** Read `CONTEXT.md`, the relevant ADRs in `docs/adr/`, and the code the feature will touch. Use a subagent for wide exploration and keep only a summary.
2. **List the open decisions.** Scope, user-facing behaviour, edge cases, data, module placement, interfaces, risk, what's out of scope. Order them so earlier answers unblock later ones.
3. **Ask one question at a time.** For each:
   - say why it matters in one line;
   - give 2–3 options and **your recommendation** with a reason grounded in the code or ADRs;
   - wait for the answer before the next question.
4. **Flag what the human can't answer.** Record it as an open question with a suggested owner (domain expert, founder, tech lead) rather than guessing.
5. **Propose a risk tier** (`low`, `medium`, `high`, per `docs/agentic-sdlc/decision-rights.md`) and ask the human to confirm it.
6. **Check terms.** If the human uses a word that isn't in `CONTEXT.md`, propose a definition and ask whether to add it.
7. **Summarise.** End with a short list of decisions made, open questions, and the confirmed risk tier, then suggest running `write-prd`.

## Rules

- Never assume an answer to a question you listed. If unsure, ask.
- Prefer questions that would change what gets built over questions about style.
- Stop asking when the remaining unknowns wouldn't change the design; say so.
