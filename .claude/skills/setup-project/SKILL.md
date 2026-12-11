---
name: setup-project
description: Set up a new project for the workflow, a git repo and a minimal AGENTS.md.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.2"
---

# Setup project

The **Setup** phase: prepare only the container, a git repo and a minimal `AGENTS.md`, at the
root of the repo, or of the current folder when it is not one. Content comes in Skeleton.

## 1. Check

Read-only. Find out:

- whether the folder is a git repo;
- whether `AGENTS.md` exists: if so, skip step 3 and suggest `/update-agents-md`;
- whether `docs/ideation/IDEA.md` exists;
- any `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the folder or any above it, except
  `~/.claude/CLAUDE.md` and one holding only `@AGENTS.md`: Claude Code then reads it instead of
  `AGENTS.md`. Report it; the user decides.

Done when each point has an answer.

## 2. Git

Not a repo → propose `git init -b main` and run it only on the user's explicit ok; declined → go on
without a repo. Create a remote, push or commit only on the user's explicit go.

## 3. AGENTS.md

Write it from this template:

```markdown
# <project name>

<one line: what the project does>

## Docs

- [IDEA.md](docs/ideation/IDEA.md): read when you need the problem, the vision or what is out of scope.
```

- Name and line from `IDEA.md`, else ask the user.
- `## Docs` only when `IDEA.md` exists.
- `## Rules` only for a constraint the user gives now.
- No `## Commands`: the stack is decided in Skeleton.

Create no empty folders: each phase creates its own under `docs/` with its first document.

## 4. Close

Report what changed and, when there is a repo, propose the commit message (e.g. `chore: set up
project for the workflow`): on `main` when it is the repo's first commit, the only one `main` takes
directly; else on branch `docs-setup` from `origin/main` after a `git fetch`, with its push and
pull request into `main`. Recommend, for the user to do or to order explicitly: a GitHub repo as
`origin`, `main` pushed and protected (no direct pushes), as every later merge goes through a pull
request.

Stop for approval. The next phase is Skeleton: hand off `/design-architecture` in a fenced block,
for a fresh session.
