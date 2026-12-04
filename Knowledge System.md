---
status: current
authority: design and adoption guide for the project knowledge system (generic, reusable)
source: own practice; distilled from a working knowledge repo, project details removed
verified: 2026-11-13
superseded_by:
expires:
---

# Knowledge System — design and adoption

**en-US** · [fs-TW](<Knowledge System.fs-TW.md>)

A small, git-based **knowledge repo** that sits beside a project's code repos and holds what the code cannot: what is in progress, why things were decided, what went wrong and how it was solved, and what is left. Three agent skills keep it current (resume → capture → closeout).

**Goal:** when anyone returns to the work weeks or months later, they recover the context quickly, understand earlier decisions, and continue without repeating investigations.

The ready-to-copy files are in [kit/](kit/README.md). Everything project-specific is a `<PLACEHOLDER>`. Day-to-day use: [User guide](kit/USER-GUIDE.md).

## Core ideas

1. **One authority per kind of knowledge.** Code says what the code does; the issue tracker owns the status of issues and PRs; this repo owns the *why* and the untracked backlog. Everything else links instead of copying.
2. **Notes own the why, the tracker owns the state.** Store PR/issue numbers, never their status as truth; check the tracker before trusting a note.
3. **One key per item.** `<Issue>-<Topic>` names the notes folder, worktrees and branches, so close-out is a search-and-clean.
4. **Short, sourced, marked.** Every fact is `[verified]` (seen in code, tests, git, tracker) or `[assumed]`. Stable identifiers (function names, PR numbers), not line numbers or hashes.
5. **Roles, not names.** Records say "the owner", "a reviewer", "the tester", so they survive hand-over.
6. **Capture small and often, consolidate later.** Working trail in `work/<key>/`; lasting knowledge moves to `areas/<feature>.md` at close-out; the trail is archived.
7. **Free edits, reviewed weekly.** Agents commit knowledge changes without asking; the owner reviews `git log reviewed..HEAD` once a week, then moves the `reviewed` tag.
8. **Front matter on long-lived docs** (`status`, `authority`, `source`, `verified`, `superseded_by`, `expires`) so a script can flag stale, expired or orphaned docs.
9. **Guardrails.** Outside every code repo, never released, no secrets, only the owner posts to the tracker.

## Structure

```
<PROJECT>-Knowledge/
├── README.md        start here: layout, the key, lifecycle, rhythm
├── USER-GUIDE.md    day-to-day guide (plus .fs-TW.md)
├── GOVERNANCE.md    roles, authorities, approvals, writing rules
├── WORK.md          the one index: Active, Waiting, Backlog, Done
├── CLEANUP.md       checklist for closing an item
├── work/<Key>/      NOTES.md + drafts/reports for an active item (temporary)
├── areas/           a feature as it is now (long-lived)
├── decisions/       one file per decision, <YYYY-MM-DD>-<slug>.md
├── archive/<Key>/   finished items
├── templates/       NOTES.md, area.md, decision.md
└── skills/          knowledge-resume, knowledge-capture, knowledge-closeout
```

## Lifecycle and rhythm

| When | What | Skill |
|---|---|---|
| Before new work | Read records, verify status in the tracker and git, give a brief | `knowledge-resume` |
| During work, at each handoff | Record decisions, problems, pitfalls, handoffs, backlog lines | `knowledge-capture` |
| After a PR merges | Consolidate into the area note, backlog follow-ups, archive, optional recovery test | `knowledge-closeout` Mode A |
| End of week | Health-check script + tracker survey; propose a plan; do what the owner picks | `knowledge-closeout` Mode B |
| Start of week | Owner reviews unreviewed knowledge commits; moves the `reviewed` tag | — |

## Adopting it on a new project

1. Copy `kit/` to a new folder **outside** every code repo, e.g. `<WORKSPACE>/<PROJECT>-Knowledge/`, and `git init` it. No remote yet (later: a private repo only).
2. Replace placeholders (`grep -rn '<[A-Z_]*>' .` lists them):

   | Placeholder | Meaning | Example shape |
   |---|---|---|
   | `<PROJECT>` | Project name | `Acme` |
   | `<KNOWLEDGE_REPO>` | Absolute path of the knowledge repo | `~/work/Acme-Knowledge` |
   | `<REPOS>` | Code repos covered, as `org/name` | `org/backend`, `org/web` |
   | `<TRACKER>` | Issue tracker and how agents read it | Gitea / GitHub / GitLab / Jira, via its MCP or CLI |
   | `<MAIN_BRANCH>` / `<RELEASE_BRANCH>` | Integration and release branches | `main`, `release/x.y` |
   | `<SKILL_LINK_DIR>` | Where Claude discovers the skills | `~/.claude/skills/` or a plugin `skills/` dir |
   | `<NOTES_LANG>` / `<COMMIT_LANG>` | Language for notes / commit messages | en-US / zh-TW |

3. Rename the skills to `<project>-knowledge-resume|capture|closeout` (folder and `name:`), and name the product in each `description` so they trigger even when the knowledge repo is not mentioned.
4. Symlink each skill folder into `<SKILL_LINK_DIR>`. The check script reports `skill links: BROKEN` if the repo moves.
5. First commit, then `git tag reviewed HEAD`.
6. In each code workspace's `README` / `CLAUDE.md`, add one line pointing to the knowledge repo (a pointer only; never copy content in).
7. Optional: write evals for the skills (a prompt + graders per case) once the habits settle.

## What stays out

- Secrets of any kind: write *how* a value is set (`from $APP_TEST_PASSWORD`), never the value.
- Personal names, customer data, internal hostnames in shared notes.
- Copies of code facts, user guides or tracker status — link to the authority instead.

## Personal use in this vault

This vault is a viewer and personal journal; project knowledge is written in the project's knowledge repo first. Keep this page and `kit/` generic: no project data.
