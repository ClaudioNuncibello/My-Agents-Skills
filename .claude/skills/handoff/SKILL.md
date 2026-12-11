---
name: handoff
description: Compact the current conversation into a HANDOFF.md for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.1"
  adapted-from: "handoff of https://github.com/mattpocock/skills"
---

Write a handoff document summarising the current conversation so a fresh agent can continue the
work. Save it as `HANDOFF.md` in the current phase's folder (e.g. `docs/skeleton/`,
`docs/milestones/01-slug/`, `docs/bugs/01-slug/`), or in `docs/` when the phase has none,
overwriting any previous one. Phase unclear → ask.

Start the document with the date and time you wrote it, and tell the next agent that every claim
was true then but may have moved on: check the branch, `git status` and the tests before acting on
it; and to delete the file when the phase closes, before proposing the phase's commit.

Cover:

- phase, milestone, task and branch;
- what is done and what is missing;
- uncommitted changes;
- decisions taken in the session and not yet written elsewhere;
- the next concrete step.

Include a "suggested skills" section in the document, naming which skills the next agent should
call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits,
diffs). Reference them by path or URL instead.

The file may end up in git history, so redact any sensitive information, such as API keys,
tokens, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on
and tailor the doc accordingly.
