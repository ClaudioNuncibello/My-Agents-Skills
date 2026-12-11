---
name: adopt-workflow
description: Bring an already-started project into the workflow, its existing docs mapped and rewritten as the project-level documents.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.2"
---

# Adopt workflow

**Adoption** takes the place of Ideation, Setup and Skeleton for a project that already has code
and docs. Each run does one phase and stops for the user; the state picks it:

- no `docs/ADOPTION.md` → **Map**, unless `docs/skeleton/ROADMAP.md` exists: the project is
  already in the workflow, say so and stop;
- a map with a question still unanswered → back to Map step 5;
- an unticked item → **Write**: the item the invocation names, else the first unticked;
- every item ticked → **Close**.

All work happens on branch `adopt-workflow`: Map creates it from `origin/main` after a `git
fetch`; later runs switch to it, asking first when the working tree has uncommitted changes. Each
run ends by proposing a commit message; committing stays the user's.

**Never guess.** What neither the sources nor the code settle goes to the user, one question at a
time, each with a recommended answer.

## Map

1. Uncommitted changes → ask first. Create `adopt-workflow` from `origin/main` after a `git
   fetch` and switch to it.
2. `docs/` exists → rename it `docs-legacy/` (`mv`), after searching for what relies on the
   `docs/` path: a docs site (GitHub Pages from `/docs`, `mkdocs.yml`, Docusaurus), links from
   files outside it, code or CI reading it. Anything found → ask how to proceed first.
3. Read whole every tracked `.md` (`git ls-files '*.md'`), an old `AGENTS.md` or `CLAUDE.md`
   included. Check each claim on structure, components and terms against the code.
4. Write `docs/ADOPTION.md`:
   - **Fonti**: each file, and per section its destination or "scartato" with the reason;
   - **Domande**: each contradiction (doc vs code, doc vs doc) and each gap, with a recommended
     answer;
   - **Checklist**, one `- [ ]` per destination, in order: `docs/ideation/IDEA.md`, only when the
     sources state the problem and the vision; `docs/skeleton/ARCHITECTURE.md`;
     `docs/skeleton/ROADMAP.md`; `GLOSSARY.md`; `docs/adr/`, only for decisions the sources write
     with their why that pass the ADR bar of [domain-modeling](../domain-modeling/SKILL.md);
     `AGENTS.md`.
5. Stop: ask the questions, writing each answer into the map, then ask the user to approve it.

Done when the map holds every source file and section, every question carries the user's answer,
and the map is approved.

## Write

One item per run; `AGENTS.md` only once every other item is ticked. Read the map whole: its answers
bind. Write the item only from the sources the map assigns to it, the answers and the code;
`docs-legacy/` stays read-only. A new question → ask, then add it with its answer to the map.

- **IDEA.md**: problem, vision, what makes it different, tools, hypotheses to verify, out of scope,
  open questions; a section the sources don't fill becomes an open question.
- **ARCHITECTURE.md**: in the format of step 3 of
  [design-architecture](../design-architecture/SKILL.md), the system as it is today, past work
  included. `## Ipotesi`: each hypothesis `verificata (<prova>)` when the existing code shows it
  holds, else `da verificare`. Observable behaviour (outputs, errors, edge cases) goes to
  `## Domande per la roadmap`.
- **ROADMAP.md**: in the format of step 3 of [plan-roadmap](../plan-roadmap/SKILL.md), moving
  `## Domande per la roadmap` as it says. Forward only, never past work as closed milestones. Work
  in progress → `m01`, then the planned work in build order. No `REQUIREMENTS.md` or `PLAN.md`:
  each milestone goes through Refine.
- **GLOSSARY.md, ADRs**: in the formats of [domain-modeling](../domain-modeling/SKILL.md).
- **AGENTS.md**: load and follow step 3 of [setup-project](../setup-project/SKILL.md) when it is
  missing, then [update-agents-md](../update-agents-md/SKILL.md) through its approval.

Then tick the item and stop for review; print `/adopt-workflow` as the next prompt, for a fresh
session.

Done when the item is written, ticked, and every fact in it traces to a source, an answer or the
code.

## Close

1. **Coverage.** Every source section the map assigns is in its destination; a gap → fill it in, or
   ask.
2. **Review.** Load and follow [fresh-eyes-review](../fresh-eyes-review/SKILL.md) with explicit
   inputs: the changeset is branch `adopt-workflow` against `origin/main`, working tree included;
   the intent "the new documents carry every fact of the sources, true to the code"; excluded:
   `docs/ADOPTION.md`. Then walk and record its findings as in its step 5, at
   `docs/reviews/NN-adoption/REVIEW.md`, `NN` the next free number.
3. **Originals.** For each file in `docs-legacy/`, the user decides: move it into `docs/` (where) or
   delete it; for each source outside it (the `README.md`, an old `CLAUDE.md`): keep, edit or
   delete it, an old `CLAUDE.md` also shrinking to `@AGENTS.md`. Then remove the empty
   `docs-legacy/` and `docs/ADOPTION.md`.
4. **Pull request.** Propose the commit message, then the push and the pull request into `main`,
   title and description following the repo's template: what was adopted, what is left open,
   where the originals went. Merging is the user's; the next phase is Refine of `m01`.

Done when every review finding and every original carries the user's decision, `docs-legacy/` and
the map are gone, and the pull request is drafted.
