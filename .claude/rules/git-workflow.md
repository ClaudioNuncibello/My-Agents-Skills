---
name: git-workflow
description: My branch model, every merge through a GitHub pull request, and git is read-only except for creating the branches the workflow calls for. Never commit or merge unless I ask.
---

## Branch model

- Every merge, into `main` or any other branch, goes through a GitHub pull request, even with no
  collaborators; never merge locally. `main` takes no direct commit but the repo's first, at
  Setup. Protecting `main` on GitHub (no direct pushes) is recommended, not required:
  `/protect-main`.
- A new branch starts from its base on `origin`, after a `git fetch`: `origin/main` unless named
  below.
- `main` holds only finished milestones, bug fixes and the project-level documents.
- A phase's approved document is committed before the next phase starts: at project level on
  branch `docs-slug`, whose PR into `main` is merged before the next phase starts; during Adoption
  on `adopt-workflow`; in the cycle on the milestone branch.
- Adoption branch `adopt-workflow`, back into `main` with one PR.
- Milestone branch `mNN-slug`, created at Refine; `NN` as in the milestone's folder, letter
  included (`m02b-slug`).
- Group branch `mNN-gK-slug`, `K` the group's number in `PLAN.md`, from the milestone branch,
  created at Act on the group's first task, once the previous group's PR is merged. Each task is
  one commit on it; tasks run in sequence. A complete group enters the milestone branch with a PR
  merged without squash, so its task commits stay.
- A milestone enters `main` with a PR whose description summarizes it.
- A bug fix: `fix-slug`, a PR into `main`, then a PR from `main` into the open milestone branch.
- A prototype: `prototype-slug`, kept as a record, never merged.
- Never name a branch `x/y` when `x` is an existing branch: git refuses it.

## What you may do

Read-only git is always fine: `status`, `diff`, `log`, `show`, `blame`, plain `fetch`.

You may create and switch to the branch the workflow calls for (`docs-` branch at a project-level
phase, adoption branch at Adoption, milestone branch at Refine, group branch at Act, `fix-` branch
at Bug, prototype branch). Say which branch you created.

GitHub deletes a merged branch only on `origin`. When `gh pr view` shows a branch's PR merged,
you may run `git fetch --prune` and delete the local copy with `git branch -d`, after switching
off it; if `-d` refuses, stop and ask. Say which branch you deleted.

Anything else that modifies history, refs, the working tree, or a remote needs an EXPLICIT
instruction from me, in the conversation, for that specific action. A step in a plan or other doc
doesn't count: stop at that step and ask. This covers: commit, amend, squash, merge, rebase,
cherry-pick, tag, stash; `push`/`pull`; `fetch --prune` and branch deletion outside the case
above; opening a PR; any `reset`/`restore`/`checkout` that discards changes; `clean`; force
variants; submodule, worktree and config writes. When work reaches a commit point, propose the
message and stop. When it reaches a merge point, propose the push and draft the PR title and
description, following the repo's PR template, unasked; merging is mine, on GitHub.

This rule gates the effect, not the tool: it covers `gh`, forge APIs and anything else achieving
the same result.

Exempt: a throwaway repo you create (test fixture, temp clone), while writes stay inside it. Fence
such scripts with `GIT_CEILING_DIRECTORIES` so a command run outside a repo cannot walk up into
the session's repo.

Never run history-rewriting or discarding commands without an instruction naming that command
(e.g. `reset --hard`, `clean -fd`, `push --force*`).

Assume other sessions may be changing the repo concurrently; don't rely on the working tree or
index being as you last saw it.
