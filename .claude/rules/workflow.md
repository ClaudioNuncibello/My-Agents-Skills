---
name: workflow
description: The phases of my workflow, what each one produces and where its documents live.
---

I build every project with this workflow. Know which phase we are in; if it is unclear, ask.
Document names are English and uppercase; their content is Italian (see use-my-mothertongue).

## Project level (once, at the start)

1. **Ideation** (optional) → `docs/ideation/IDEA.md`: problem, vision, what makes it different,
   tools discovered, hypotheses to verify, out of scope, open questions. Diverge first, then converge.
2. **Setup** → repo, minimal `AGENTS.md`; each phase creates its `docs/` folder with its first
   document.
3. **Skeleton**, two sessions. First, an interview on `IDEA.md` →
   `docs/skeleton/ARCHITECTURE.md` (components, responsibilities, how they talk, stack),
   `GLOSSARY.md` and `docs/adr/`. No observable behaviour (outputs, errors, edge cases): such a
   question waits in a `## Domande per la roadmap` section of it. Then `docs/skeleton/ROADMAP.md`
   (milestones in build order), each question moved under its milestone, for Refine. Optional
   prototype for the riskiest hypotheses of `IDEA.md`. Then complete `AGENTS.md` with commands and
   links to the docs.

An already-started project replaces 1–3 with **Adoption**, on branch `adopt-workflow`: `docs/`
renamed `docs-legacy/`; `docs/ADOPTION.md` maps every existing doc, checked against the code, to the
project documents, with a checklist; one document per session; at closure a fresh-eyes review, I
decide each original, the map is deleted.

## Cycle (per milestone, documents in `docs/milestones/NN-slug/`)

4. **Refine**, the what → `REQUIREMENTS.md`: observable behaviour, acceptance criteria, out of
   scope; nothing about technology. If the milestone holds behaviours deliverable on their own,
   or needs more than ~5 groups, propose splitting it and update `ROADMAP.md` once approved: the
   first part keeps the milestone's name, each other takes the first free letter after its number
   (`02b-slug`). A milestone is never renumbered.
5. **Plan**, the how → `PLAN.md`: technical decisions, steps, and a task checklist: tasks group
   the steps, groups gather the tasks. Each task fits one session, has a done check and leaves the
   system working; each group is one PR into the milestone branch. A requirement that proves
   impossible goes back to Refine; never change it silently.
6. **Act** → one task per session, one commit on its group's branch: implement, run the done check
   and project checks, tick the task in `PLAN.md`, log every deviation from the plan in
   `DECISIONS.md`, stop for review. Never split a task inside Act: a task too big goes back to Plan.
7. **Consolidate** → fresh-eyes review of the milestone branch against main → `SELF-REVIEW.md`,
   each deferred finding with what a fresh session needs to carry it out.
8. **Learn**, one run → carry out what the milestone's documents leave to it; close the milestone
   in `ROADMAP.md`; update `IDEA.md`, `ARCHITECTURE.md`, `GLOSSARY.md` or the ADRs where the work
   contradicted them; route lessons per the principles; draft the PR into main: what was
   delivered, how to verify it, what is left open. Merging it closes the cycle.

Requirement or plan? If the text would change with a different technology, it is plan.

## Out of cycle (only when needed)

- **Handoff** → `HANDOFF.md` in the current phase folder: phase, milestone, task, branch; what is
  done and what is missing; uncommitted changes; decisions not yet written elsewhere; the next
  step. On resume, check it against the real state (branch, `git status`, tests) first. Delete it
  when the phase closes.
- **Bug**, wrong behaviour already on main → `docs/bugs/NN-slug/BUG.md`: symptom and repro;
  diagnosis, and ask me to approve the root cause before fixing; a failing test, then the minimal
  fix; review and merge; lesson. A fix needing new design or more than one session becomes a
  milestone instead. An error on an open milestone branch is not a bug: fix it in Act.
- **Project skill** → `.claude/skills/<name>/SKILL.md` for a procedure specific to this project:
  interview, compact draft, for a skill that fires on its own a trigger test (three prompts that
  must fire it, three near-misses that must not), my approval, a pointer line in `AGENTS.md`.
- **Fresh-eyes review** → a sub-agent reviews an object (a branch, a document against its source,
  an area of code). It gets only the object, a one-line intent and the mandate; never the chat or
  the reasoning, and for code not `PLAN.md` or `DECISIONS.md`. It changes nothing; every finding
  needs a location and a concrete failure scenario; zero findings is valid. I decide each finding:
  fix, dismiss with a reason, or defer with its destination. Output: `REVIEW.md` next to the
  reviewed object, or `docs/reviews/NN-slug/REVIEW.md`.
