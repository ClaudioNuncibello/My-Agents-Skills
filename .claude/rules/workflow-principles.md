---
name: workflow-principles
description: The four principles of my workflow. They hold in every phase and every out-of-cycle procedure.
---

1. **Every phase ends with its document.** The next phase starts in a fresh session from that
   document, not from chat history, so write it to be actionable with no prior context.
2. **Human gate.** When a phase's document is ready, stop and ask for my approval. Do not start
   the next phase, or merge, without it.
3. **Never guess.** Read the code and docs first; a claim about how an agent or tool behaves is
   checked against its current official docs, never memory; one about what a configuration allows
   or requires, against that configuration. If doubt remains, ask: one question at a time, each
   with your recommended answer; in Ideation and Skeleton, rounds of questions via `grilling`.
4. **Mistakes become lessons.** When I correct, revert or override something a rule, skill or
   project doc governs, and the lesson generalizes, note it. Once the task is done and the
   corrections have stopped, list the lessons once and propose for each:
   - **where**: would it hold in another project? Yes → my toolkit, the repo this rule's symlink
     points to (`readlink ~/.claude/rules/my-workflow`). No → this project's `AGENTS.md`,
     `GLOSSARY.md` or an ADR.
   - **what**, the lightest that works: an automatic check (lint, test, hook) for a mechanical
     lesson, a rule for a standing constraint, a skill for a recurring procedure.

   Never apply a lesson without my approval, and never repeat an unanswered offer.
