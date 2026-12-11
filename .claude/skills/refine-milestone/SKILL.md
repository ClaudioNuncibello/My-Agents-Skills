---
name: refine-milestone
description: Refine a ROADMAP.md milestone into a validated REQUIREMENTS.md, the "what" verified against the code and the project docs. Invoke manually only.
license: MIT
metadata:
  version: "1.4"
  adapted-from: "refine-ticket 1.26 of https://github.com/eai-org/agent-toolkit"
---

# Refine milestone

The **Refine** phase: turn one milestone of `docs/skeleton/ROADMAP.md` into a requirements
document a fresh session can plan from. It defines **what** must be true when the milestone is
done, never **how** to build it, and never touches code. Requirement or plan? If the text would
change with a different technology, it is plan: leave it out.

## Input

The milestone the user names, else the first with **Stato:** `aperta` in `ROADMAP.md`, confirmed
with the user. Its **Domande per Refine** enter the grill, a `propensione` as your recommended
answer; each **Ipotesi da verificare** gets an acceptance criterion showing it holds, its
threshold asked, never invented. Read as context `docs/ideation/IDEA.md`,
`docs/skeleton/ARCHITECTURE.md`, `GLOSSARY.md`, `docs/adr/`, and the `REQUIREMENTS.md` of earlier
milestones it builds on; report a missing one, never invent its content.

## Milestone too big

Signals: two or more behaviours that could ship separately, or more than ~5 groups of tasks
expected. Propose a split, each part delivering something observable, never a technical layer. On
approval update `ROADMAP.md`: each part a section in its format with its share of the fields, the
first keeping the heading, so its branch stands, each other taking the first free letter after its
number (`m02b-<slug>`, folder `02b-<slug>`). No milestone is renumbered; a later milestone's
**Dipende da** names the part it needs. Then refine only the first part.

## Branch

Work on the milestone branch `mNN-<slug>`, as the milestone's heading in `ROADMAP.md` names it
(else `NN` the two-digit milestone number plus any letter, `<slug>` kebab-case from its name):
create it from `origin/main` after a `git fetch` when missing, else switch to it; uncommitted
changes in the working tree → ask first.

## Existing requirements

`docs/milestones/NN-<slug>/REQUIREMENTS.md` already there (a re-run, e.g. once a blocking answer
is in) → say so and ask once: **update in place** (recommended: read it, grill only on what
changed, keep settled decisions) or **start over** (replace it at write time).

## Verify against the code and the docs

Check every requirement against the actual code (when any exists), config and project docs: the
roadmap entry may be stale, ambiguous, contradicted by the code or the architecture, or depend on
a milestone not yet done. Reading code validates requirements; it never designs the solution.

Never guess, ask:

- Whatever the code or docs answer, read; never ask it. Whatever they don't, ask; never fill the
  gap with a plausible assumption.
- Local environment state (config files, DB contents, env vars) describes only this machine;
  confirm with the user before relying on it.
- Keep "I confirmed X", "the docs claim X" and "I assume X" distinct; the latter two never become
  the first without evidence. A decision the docs mark settled carries the quote that settles it;
  no quote, still open.
- Before declaring something missing or unique, search the whole repo for the concept: not found
  under one name is not absent.
- Verify both sides of an integration: a requirement relying on another component, library or
  service behaving a certain way gets that behaviour confirmed in its code or docs. Whatever
  consumes what the milestone delivers (a later milestone, a client) is such a side: confirm it
  accepts every value the requirements fix.
- A referenced design (mockup, screenshot, prototype) is part of the spec: one you cannot see, ask
  for; its visual specifics (formats, empty and error states, wording, spacing) are binding; any
  visual choice you would make blind is an Open question.
- "Reuse X" or "X already exists" is a directive: find what is behind it and anchor the
  requirement on the smallest extension; reuse vs build new is a blocking question, never a
  silent default.

## Grill

Then grill the user until no open branch blocks planning:

- One question at a time, each with your recommended answer and its reason, worded so that "yes"
  accepts it, via `explain-in-simple-language` when available.
- Facts are yours to find, decisions are the user's: a code-answerable sub-question (which name,
  type, shape, pattern) takes the closest existing analogue, never a question.
- Walk each branch of the decision tree, resolving dependencies between decisions.

Uncertainty comes in two kinds:

- **Blocking**: planning can't proceed without it. Resolve it while grilling; one the user can't
  answer yet (it needs research or an outside answer) goes under Open questions marked
  **blocking**, and the only hand-off is the re-run `/refine-milestone`.
- **Non-blocking**: a reasonable default exists. Record it under Open questions with your
  tentative answer.

## Output: REQUIREMENTS.md

Write `docs/milestones/NN-<slug>/REQUIREMENTS.md`. It must stand alone for a fresh session with no
memory of this conversation: no "as discussed", "we agreed", "as mentioned".

Six parts, each headed verbatim with its name below whatever the document's language, as later
phases look them up by name; Verified codebase facts, Deviations and Open questions may be empty,
never padded:

1. **Context**: 1–3 sentences on the milestone, its place in `ROADMAP.md`, what is in and out of
   scope.
2. **Verified codebase facts**: what validation confirmed and a fresh session would need a search
   to rediscover (where the relevant code lives, data shapes, existing analogues, integration
   points); a byproduct, never extra exploration. Anchor to paths and identifiers, line numbers
   only as hints; what is true today, never how to change it. When non-empty, open with one line
   pinning the commit read (short hash, plus any uncommitted changes read) and the date, warning
   that the code may have moved; a re-run re-checks the facts it keeps
   (`git diff <old>..<new> -- <cited paths>`) before moving the pin.
3. **Requirements**: deduplicated, grouped by area when it helps, each tagged with its source:
   `(Roadmap)`, `(Idea)`, `(Architecture)`, `(ADR-NNNN)`, `(Grilling)`. Cite the file path or
   identifier wherever a requirement touches code, a reused pattern as `path:line-range`.
4. **Deviations**: every place the requirements contradict or go beyond `ROADMAP.md`,
   `ARCHITECTURE.md`, `IDEA.md` or an ADR: what the doc says, the resulting requirement, the
   reason (code evidence or the user's decision); rewording is not a deviation. Learn updates
   those docs from this list.
5. **Open questions**: non-blocking ones with your tentative answer and why it is non-blocking;
   blocking ones only as above.
6. **Acceptance criteria**: a flat, verifiable checklist. A "none left" criterion (a removal, a
   doc sweep) gives its exact search (each removed name as a whole word, in every form it is
   written) with an allow-list of legitimate hits, and the hits it finds today: it must be seen
   failing. A search finding none is widened to the forms the name is actually written in; still
   none, the criterion records that nothing is left to remove.

Each requirement is self-contained; user-facing strings that must stay in a given language are
quoted verbatim.

Done when the six parts are present and a case-insensitive search of the file for those phrases,
in the document's language and in English, finds nothing.

## Boundaries

- No implementation plan, no "how".
- Writes only `REQUIREMENTS.md`, plus `ROADMAP.md` after an approved split; creates only the
  milestone branch; never commits.

When done, give the requirements path (project-relative), propose a commit message in the repo's
style for it (plus `ROADMAP.md` after a split), and ask the user to approve and commit it on the
milestone branch before planning. Then, when `create-implementation-plan` is available, hand off
in a fenced block, to run in a fresh session:

```
/create-implementation-plan docs/milestones/NN-<slug>/REQUIREMENTS.md
```
