---
name: close-milestone
description: Run the Learn phase on a reviewed milestone, from its leftover work to the pull request into main.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.2"
---

# Close milestone

The **Learn** phase in one run: carry out what the milestone left for Learn, realign the project
docs with the code, route the lessons, then draft the pull request into `main`. It never touches
product code; lessons reach checks or the toolkit only through self-improve. The milestone's own
documents are its archive: read, never edited, except a leftover `HANDOFF.md`, deleted in step 5.

## 1. Gather

The milestone is the one the current branch `mNN-<slug>` names (`NN` letter included, e.g.
`m02b-…`), else the one the user names. Ask before going on when the working tree has uncommitted
changes, a task of `PLAN.md` is unticked, or there is no `SELF-REVIEW.md`. Acceptance criteria
left unticked for the user's manual check → one question listing them: which were verified; the
rest are left open.

Read, in `docs/milestones/NN-<slug>/`:

- every self-review report (`SELF-REVIEW.md`, `-2`, …): its to-execute and lessons sections,
  found by role, whatever their heading's language. A report lacking the first → its deferred
  findings, each target and change derived from the finding and the milestone's docs; what they
  don't settle → ask;
- `REQUIREMENTS.md`: each Deviation, and each Open question left to a later milestone;
- `PLAN.md`: each Override, and any text that leaves work to Learn;
- `DECISIONS.md`: each line.

Each Deviation, Override or decision updates the project doc it contradicts or goes beyond, the
closing milestone's `ROADMAP.md` section aside (step 2). A doc the user's choice outdated needs an
update; a lesson, kept for step 4, is a skill, rule or doc that should have prevented a slip. An
item for `AGENTS.md` is carried out in step 3. Show one numbered list of doc
changes, each with its target file, its change and every source asking for it. A source line
needing nothing is listed as no action, with why. One not for Learn (a bug to file, a note the
user keeps) is marked with where it goes and left open; one needing code → ask: back to Act on
this branch, or a bug after the merge.

Done when every line of every source is in an item, marked no action, or kept for step 4, and the
user has confirmed the list.

## 2. Project docs

Check each doc against the milestone's diff (`git diff origin/main...HEAD`, after a `git fetch`)
and the code, beyond the gathered items: `docs/skeleton/ROADMAP.md`, `docs/ideation/IDEA.md`,
`docs/skeleton/ARCHITECTURE.md`, `GLOSSARY.md`, `docs/adr/`. Change only what the work
contradicts; what the code doesn't settle → ask.

- **ROADMAP.md**, in the format of step 3 of [plan-roadmap](../plan-roadmap/SKILL.md): the
  closing milestone's section changes only to **Stato:** `chiusa` and to lose each requirement
  moved to a later milestone, which joins that one's **Consegna**; an open question left to a
  later milestone joins its **Domande per Refine**.
- **ARCHITECTURE.md**, in the format of step 3 of
  [design-architecture](../design-architecture/SKILL.md); **IDEA.md**, in that of
  [brainstorm-idea](../brainstorm-idea/SKILL.md). A hypothesis the milestone verified becomes
  `verificata (<prova>)` where its status is kept; one it disproved → ask.
- **GLOSSARY.md, ADRs**: load and follow [domain-modeling](../domain-modeling/SKILL.md).

A doc in another format keeps it: write each change in its own fields and vocabulary; no field or
value fits → ask. Edit the working tree and show the diff; nothing is committed before step 5.

Done when every item of step 1 but those for `AGENTS.md` is applied or declined, and each doc
above is checked.

## 3. AGENTS.md

Load and follow [update-agents-md](../update-agents-md/SKILL.md) through its approval, its audit
run in full even when step 1 has no item for `AGENTS.md`; such items join its input, and its
commit joins step 5's first. Done when its audit is done and each such item is applied or declined.

## 4. Lessons

Candidates: those kept in step 1 and any correction the user made in this run; durable ones only.
Propose them as one list, each with where (the toolkit, the repo the `workflow-principles` rule
names, when it would hold in another project; else this project's `AGENTS.md`, `GLOSSARY.md` or an
ADR) and what (a check, a rule, a skill). Run [self-improve](../self-improve/SKILL.md) on those the
user keeps, without `autoaccept`.

Done when every candidate is applied, declined, or reported as already covered.

## 5. Commit and pull request

Three stops, each with its proposed message; act on each only on the user's explicit go, and on
a separate go for each push:

1. One commit on the milestone branch: the project docs, `AGENTS.md`, the lessons kept in the
   project, and the removal of every `HANDOFF.md` left in the milestone folder. It postdates the
   self-review but holds only diffs approved here: no review round.
2. In the toolkit repo, when a lesson went there: its own commit, under that repo's governing docs.
3. The pull request into `main`: the push of the milestone branch, then the PR title and
   description following the repo's template: what the milestone delivered, how to verify it, what
   is left open (step 1's items left open or moved to a later milestone, acceptance criteria still
   pending); the project's docs and the user's rules disagreeing on its language → ask. The agent
   opens the PR only when the user says so; merging is the user's. Branches the project's docs
   delete after the merge: proposed once it is done, deleted only on the user's go.

Once the PR is drafted or open, with `refine-milestone` available, hand off in a fenced block, for
a fresh session:

```
/refine-milestone
```

Done when the three stops are passed or declined and the hand-off is printed when due.
