---
name: update-agents-md
description: Realign a project's AGENTS.md with its codebase, its commands, rules and living docs.
disable-model-invocation: true
type: flow
license: MIT
metadata:
  version: "1.1"
---

# Update AGENTS.md

Realign the project's `AGENTS.md` with what the codebase holds today. Re-runnable: at the end of
Skeleton, in Learn, or to bring an existing project into the workflow. No `AGENTS.md` → suggest
`/setup-project` and stop.

`AGENTS.md` loads in every session, so it stays short: a title, one line on what the project does,
then `## Commands`, `## Rules` and `## Docs`, each only when it has content.

## 1. Audit

Read-only, except running the commands below.

- **Shadowing.** Any `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the folder or any
  above it, except `~/.claude/CLAUDE.md` and one holding only `@AGENTS.md`, makes Claude Code read
  it instead of `AGENTS.md`. Report it; the user decides.
- **Commands.** Take them only from the project's own files (build manifests, `Makefile`, CI, the
  README), never guessed; a need no file covers → ask the user. Run once each command that stays
  inside the project and exits (test, lint, build, typecheck). Never run one that keeps running
  (a dev server) or has effects outside the project (deploy, migration, publish): list it in the
  report as unverified; it goes in `AGENTS.md`, marked `(unverified)`, only if the user says so. A
  failing command is not written: report its error, and whether it looks like an unprepared
  environment (missing virtualenv or dependencies).
- **Docs.** Only living docs, each with a "read when…" hook: `IDEA.md`, `ARCHITECTURE.md`,
  `ROADMAP.md`, `GLOSSARY.md`, one link to `docs/adr/`, one line per project skill in
  `.claude/skills/`. Archive docs (milestones, bugs, reviews) and the temporary `HANDOFF.md` stay
  out. Any other doc → ask. Report dead links.
- **Rules.** Never invent one. For each rule the code contradicts or that points to something
  gone, offer the options (drop it, or rewrite it to match the code); the user picks.

Done when each `AGENTS.md` section has its list of changes or is marked aligned, and every
question to the user has an answer.

## 2. Propose

Show the proposed `AGENTS.md` as a diff, marking each change to text the user wrote. Apply on
approval, then propose a commit message. Never commit.
