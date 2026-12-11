---
name: protect-main
description: Protect a GitHub repo's main branch with a ruleset and auto-delete merged branches.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.0"
---

# Protect main

Put the workflow's protections on the project's GitHub repo, so every change reaches the default
branch through a pull request. Re-runnable: it changes only what differs from the target.

## Target

- Ruleset named exactly `Protect main`, of the repo itself (`source_type: Repository`):
  `target: branch`, `enforcement: active`, `conditions.ref_name.include` holding
  `~DEFAULT_BRANCH`, `bypass_actors: []`, and the rules:
  - `deletion`;
  - `non_fast_forward`;
  - `pull_request` with `required_approving_review_count: 0` and `dismiss_stale_reviews_on_push`,
    `require_code_owner_review`, `require_last_push_approval`,
    `required_review_thread_resolution` all `false`.
- Repo setting `delete_branch_on_merge: true`.

A field or rule the target does not name is neither compared nor changed.

Any request GitHub refuses, read or write (e.g. rulesets unavailable on the repo's plan) → report
its message verbatim and stop.

## 1. Check

Read-only, through `gh api` (`--paginate` on lists). First `GET /repos/{owner}/{repo}`: the
default branch (not `main` → say so: the ruleset protects it anyway), `permissions.admin` and
`delete_branch_on_merge`. Stop and report the failed condition, changing nothing, when:

- `gh` is missing or not logged in (`gh auth status`): give the manual path instead, Settings →
  Rules → Rulesets → New branch ruleset, and Settings → General → "Automatically delete head
  branches";
- `origin` is not on GitHub, or `GET /repos/{owner}/{repo}/branches/{default branch}` fails (not
  pushed yet): creating a remote or pushing belongs to the user or `/setup-project`;
- `permissions.admin` is not `true`.

Then read every ruleset (`GET /repos/{owner}/{repo}/rulesets`, then each by id) and the classic
branch protection of the default branch (`GET /repos/{owner}/{repo}/branches/{branch}/protection`,
404 when there is none). More than one ruleset matching the target's name and source → ask which
one is the skill's.

Done when each target field is marked present, missing or different, and every other ruleset and
any classic protection is listed.

## 2. Propose

Show a table, one row per target field: its current value, the change. `include` naming other
branches too → say the changes reach them. Other rulesets and classic protection are reported,
never changed: the user decides. Nothing to change → say so and stop. Apply only on the user's
explicit yes.

## 3. Apply and verify

- `Protect main` missing → `POST /repos/{owner}/{repo}/rulesets`; different →
  `PUT /repos/{owner}/{repo}/rulesets/{id}` with its current `name`, `target`, `enforcement`,
  `conditions`, `bypass_actors` and `rules`, only the differing target fields changed and any
  missing target rule added.
- Then `PATCH /repos/{owner}/{repo}` with `delete_branch_on_merge: true`, when it is `false`.

Then read everything again. Done when every target field reads as the target from GitHub, or a
refusal is reported.
