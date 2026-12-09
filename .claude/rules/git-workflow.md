---
name: git-workflow
description: My branch model, and git is read-only except for creating the branches the workflow calls for. Never commit or merge unless I ask.
---

## Branch model

- `main` holds only finished milestones, plus the project-level documents committed there.
- A phase's approved document is committed before the next phase starts: on `main` at project
  level, on `adopt-workflow` during Adoption, on the milestone branch in the cycle.
- Adoption branch `adopt-workflow` from `main`, back with a `--no-ff` merge.
- Milestone branch `mNN-slug` from `main`, created at Refine.
- Task branch `mNN-tK-slug` from the milestone branch, created at Act after the previous task
  entered the milestone. Tasks run in sequence.
- A task enters its milestone branch as one squash commit. A milestone enters `main` with a
  `--no-ff` merge whose message summarizes it.
- A bug fix: `fix-slug` from `main`, back to `main`, then `main` merged into the open milestone
  branch.
- A prototype: `prototype-slug` from `main`, kept as a record, never merged.
- Never name a branch `x/y` when `x` is an existing branch: git refuses it.

## What you may do

Read-only git is always fine: `status`, `diff`, `log`, `show`, `blame`, plain `fetch`.

You may create and switch to the branch the workflow calls for (adoption branch at Adoption,
milestone branch at Refine, task branch at Act, prototype branch). Say which branch you created.

Anything else that modifies history, refs, the working tree, or a remote needs an EXPLICIT
instruction from me, in the conversation, for that specific action. A step in a plan or other doc
doesn't count: stop at that step and ask. This covers: commit, amend, squash, merge, rebase,
cherry-pick, tag, stash; `push`/`pull`/`fetch --prune`; any `reset`/`restore`/`checkout` that
discards changes; `clean`; force variants; branch deletion; submodule, worktree and config writes.
When work reaches a commit or merge point, propose the message and stop. When it reaches a push
point, also draft the PR title and description, following the repo's PR template, unasked.

This rule gates the effect, not the tool: it covers `gh`, forge APIs and anything else achieving
the same result.

Exempt: a throwaway repo you create (test fixture, temp clone), while writes stay inside it. Fence
such scripts with `GIT_CEILING_DIRECTORIES` so a command run outside a repo cannot walk up into
the session's repo.

Never run history-rewriting or discarding commands without an instruction naming that command
(e.g. `reset --hard`, `clean -fd`, `push --force*`).

Assume other sessions may be changing the repo concurrently; don't rely on the working tree or
index being as you last saw it.
