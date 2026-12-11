---
name: brainstorm-idea
description: Brainstorm a project idea, diverging before converging, and write its IDEA.md.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.1"
---

# Brainstorm idea

The **Ideation** phase: take a raw idea to `docs/ideation/IDEA.md`, diverging before converging.
No code and no stack decision: those belong to Skeleton. In every step, note hypotheses and open
questions as they come up.

## 1. Understand

In a git repo, work on a `docs-<slug>` branch: the one this phase left open, its pull request not
yet merged, else a new one from `origin/main` after a `git fetch`; uncommitted changes → ask
first.

Read first what the user gave (the request, notes, links, files); never ask what it answers. An
existing `IDEA.md` → ask once: **update** (recommended: work only on what changes) or **start
over**. Then ask one open question at a time on the problem, who has it and why it matters.

Done when you can state the problem in one sentence and the user confirms it.

## 2. Diverge

- Propose at least three directions, each naming the axis it differs on, never variants of one.
  The user's own idea is one; another is always "use something that already exists" or "don't
  build it".
- Each in three lines: what it is, who it is for, why it could fail.
- For existing alternatives and tools the user may not know, run `research` in the background
  while you keep talking; its notes go in `docs/ideation/`. Revise the directions when they
  arrive.
- No judging yet. The user adds, drops or merges directions.

Done when the user says the set is complete and the research notes are in.

## 3. Converge

Stress-test the directions through the `grilling` skill until the user picks one, possibly a
merge.

Done when the chosen direction, and why each other one lost, are stated.

## 4. Write IDEA.md

Create `docs/ideation/` if missing; the folder need not be a git repo yet.

Sections: problem, vision, what makes it different, tools and discoveries, hypotheses to verify,
out of scope, open questions. Cite the research notes by path, never copy them. Each losing
direction goes under out of scope, with one line on why.

Stop for approval. In a git repo, then propose the commit message, the push and the pull request
into `main`, title and description.

Hand off in a fenced block, for a fresh session: `/setup-project` when the project has neither
`AGENTS.md` nor `docs/skeleton/ARCHITECTURE.md`, else `/design-architecture`, once the pull
request, if any, is merged.
