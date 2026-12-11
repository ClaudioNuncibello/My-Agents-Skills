---
name: design-architecture
description: Design a project's architecture from its IDEA.md through an interview, writing ARCHITECTURE.md, the glossary and ADRs.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.1"
---

# Design architecture

The first half of **Skeleton**: from `docs/ideation/IDEA.md` to `docs/skeleton/ARCHITECTURE.md`,
`GLOSSARY.md` and `docs/adr/`. It decides the parts and the stack, never observable behaviour
(Refine) nor the build order (`/plan-roadmap`).

## 1. Read

In a git repo, work on a `docs-<slug>` branch: the one this phase left open, its pull request not
yet merged, else a new one from `origin/main` after a `git fetch`; uncommitted changes → ask
first.

Read `docs/ideation/IDEA.md`, `AGENTS.md`, any code already in the repo, and the commit messages
of every `prototype-*` branch, local or on `origin`: each holds a prototype's verdict. No
`IDEA.md` → ask the user for the problem, who has it and what is out of scope. An existing
`ARCHITECTURE.md` → ask once: **update in place** (recommended: grill only on what changed) or
**start over**; with a `ROADMAP.md` too, list each milestone the change touches in
`## Domande per la roadmap`.

Done when you can state the problem and what is out of scope, each traced to a source.

## 2. Interview

Load and follow `grilling` and `domain-modeling` together: rounds of questions; `GLOSSARY.md`
written the moment a term settles, an ADR offered only past domain-modeling's bar. The design tree
covers at least:

- the components, each with its responsibility and what it owns (data, external services);
- how they talk: calls, events, shared data;
- the stack: language, runtime, main libraries, persistence;
- each hypothesis and open question of `IDEA.md`.

**Observable behaviour** is what a user or caller sees (an output, an error, an edge case) and
would stay the same with another technology. A question on it is never decided here: noting it,
with the component it touches, visits it. When a component or stack choice depends on it, ask the
user's leaning, build on it and note it with the question; Refine may overturn it.

A choice the user cannot make yet (it needs research or a prototype) stays in the file marked
`da decidere`.

Done when the grilling frontier is empty and the user confirms the shared understanding.

## 3. Write ARCHITECTURE.md

Create `docs/skeleton/` if missing. Headings verbatim, since `/plan-roadmap` reads them:

1. `## Contesto`: what the system does in 1–2 lines, linking `IDEA.md`; no `IDEA.md` → the
   problem and what is out of scope, as the user gave them.
2. `## Componenti`: each with its responsibility and what it owns.
3. `## Comunicazione`: one line per flow between components; a diagram when it helps.
4. `## Stack`: each choice with its reason, or its ADR.
5. `## Ipotesi`: each hypothesis of `IDEA.md` and any the interview raised, one bullet each,
   `- <ipotesi>: verificata (<prova>)` or `- <ipotesi>: da verificare`. Only evidence verifies
   (a prototype's verdict, as `verificata (prototype-<slug>)`; docs; existing code), never the
   user's say-so.
6. `## Domande per la roadmap`, temporary: every behaviour question, one bullet each with the
   component it touches and the user's leaning, if any, as `(propensione: …)`; `IDEA.md`'s open
   questions on behaviour included. `/plan-roadmap` moves each under its milestone and deletes the section. Omit it when
   empty.

Done when every component, flow, stack choice and hypothesis settled or raised in the interview,
and every behaviour question, is in the file.

## 4. Close

Writes only `ARCHITECTURE.md`, `GLOSSARY.md` and `docs/adr/`; never commits.

Stop for approval, then, in a git repo, propose the commit message for those files, the push and
the pull request into `main`, title and description. A hypothesis `da verificare`, or a choice
`da decidere`, the design hinges on → suggest `prototype` first, in a fresh session, then this
skill again to record its outcome. Otherwise hand off in a fenced block, for a fresh session once
the pull request, if any, is merged:

```
/plan-roadmap
```
