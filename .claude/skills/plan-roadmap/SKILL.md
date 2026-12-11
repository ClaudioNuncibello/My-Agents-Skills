---
name: plan-roadmap
description: Plan a project's milestones in build order from its architecture, writing a structured ROADMAP.md.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.1"
---

# Plan roadmap

The second half of **Skeleton**: from the project docs to `docs/skeleton/ROADMAP.md`, the
milestones in build order that Refine takes one at a time. It decides what each milestone delivers
and when, never how (Plan) nor the behaviour in detail (Refine).

## 1. Read

In a git repo, pick the branch first, after a `git fetch`; uncommitted changes → ask first. A
milestone is **started** when its branch `mNN-<slug>` exists, local or on `origin`, and the
`ROADMAP.md` of `origin/main` doesn't mark it `chiusa`.

- A started milestone → switch to its branch, whose `ROADMAP.md` may hold parts Refine split off;
  more than one → ask.
- None → a `docs-<slug>` branch: the one this phase left open, its pull request not yet merged,
  else a new one from `origin/main`.

Read `docs/skeleton/ARCHITECTURE.md`, `docs/ideation/IDEA.md`, `GLOSSARY.md`, `docs/adr/` and any
code. No `ARCHITECTURE.md` → suggest `/design-architecture` and stop. An existing `ROADMAP.md` →
ask once: **update in place** (recommended: closed and started milestones stay untouched; new ones
numbered after the highest) or **start over**.

Done when you hold `## Componenti`, the `da verificare` items of `## Ipotesi` and every item of
`## Domande per la roadmap`.

## 2. Propose the milestones

Propose the ordered list, one line each: `mNN-<slug>`, what the user observes at its end, the
hypotheses it verifies, and why it sits there. The cut:

- Each milestone delivers something observable, a vertical slice through the components it needs,
  never a technical layer ("the database", "the API").
- `m01` is the thinnest end-to-end slice; the riskiest hypotheses come as early as dependencies
  allow, each under the first milestone able to show it holds.
- Behaviours that could ship apart → separate milestones.

The user reshapes the list (add, drop, merge, reorder) through `grilling` rounds. The cut shows
`ARCHITECTURE.md` wrong, or leaves a component unused → stop: the fix goes through
`/design-architecture`, then this skill again.

Done when the user approves the list.

## 3. Write ROADMAP.md

`# Roadmap`, then one section per milestone in build order, labels and status values verbatim:
`refine-milestone` and Learn read them.

```markdown
## m02-dedupe-titles: Eliminare i duplicati tra feed

- **Stato:** aperta
- **Consegna:** un articolo ripubblicato da più feed compare una volta sola.
- **Dipende da:** m01
- **Componenti:** Deduper, Store
- **Ipotesi da verificare:**
  - il confronto dei titoli normalizzati basta a trovare i duplicati
- **Domande per Refine:**
  - Un articolo modificato dopo la pubblicazione è un duplicato? (propensione: no)
```

- Heading: `mNN-<slug>` (two-digit number, plus a letter for a part Refine split off, e.g.
  `m02b`; English kebab-case slug) is the milestone branch name, its folder
  `docs/milestones/NN-<slug>/`; then a readable name.
- **Stato**: `aperta` or `chiusa`.
- **Dipende da** by `mNN`, letter included; **Componenti** named as in `ARCHITECTURE.md`; an
  empty field holds `—`.
- **Domande per Refine**: questions only; an answer the user gives is kept as `(propensione: …)`,
  for Refine to decide.

Move every item of `## Domande per la roadmap` under the first milestone delivering what it asks
about, then delete that section from `ARCHITECTURE.md`; an item fitting no milestone → ask.

Done when every approved milestone carries all six fields, every `da verificare` hypothesis and
every moved question sits under a milestone, and the section is gone from `ARCHITECTURE.md`.

## 4. Close

Writes only `ROADMAP.md` and that deletion in `ARCHITECTURE.md`; never commits.

Stop for approval, then, in a git repo, propose a commit message for both files, on step 1's
branch. On a milestone branch the change reaches `main` with the milestone's pull request, and the
cycle goes on with that milestone; on a `docs-` branch, also draft the push and the pull request
into `main`, title and description.

When `AGENTS.md` doesn't link `ROADMAP.md` yet, hand off `/update-agents-md`, alone in a fenced
block, for a fresh session on the same branch: it links the new docs and any commands, and its
commit joins the pull request. `/refine-milestone` starts the cycle once the pull request, if any,
is merged.
