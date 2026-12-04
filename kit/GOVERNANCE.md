---
status: current
authority: rules for this knowledge repo — who decides, what goes where, when it is checked, what needs approval
source: the owner's decisions
verified: YYYY-MM-DD
superseded_by:
expires:
---

# Governance of the <PROJECT> knowledge repo

Goal: when anyone returns to <PROJECT> work weeks or months later, they recover the context quickly, understand earlier decisions, and continue without repeating investigations.

Layout and the item key are in [README.md](README.md). The work index is [WORK.md](WORK.md).

## Roles

| Role | Who | Job |
|---|---|---|
| **Owner** | The engineer who maintains this repo | Decides rules and priorities, reviews the week's knowledge commits, approves what the table below marks "ask" |
| **Contributor** | Any developer or agent session working on <PROJECT> | Reads before working, records while working, closes out after merging, following the skills |

Records name roles (owner, reviewer, tester), never a person, so they still read correctly after someone else takes over.

## One authority per kind of knowledge

| Kind | Authority | Where |
|---|---|---|
| What the code does | Code, tests, API spec | Product repo |
| How users use it | User guide | Product repo |
| How a module works, its commands and traps | Module `README.md` / `CLAUDE.md` | Product repo |
| Status of issues and PRs | <TRACKER> (store the number only) | — |
| Why: decisions and rejected options | `decisions/<YYYY-MM-DD>-<slug>.md` | Here |
| A feature as it is now: map, decisions, limits, resolved problems | `areas/<feature>.md` | Here |
| Work in progress: goal, state, next step, problems, pitfalls | `work/<key>/NOTES.md` | Here |
| Backlog of untracked follow-ups | [WORK.md](WORK.md) Backlog | Here |
| Agent memory and skills outside this repo | Derived copies; each names its source | `~/.claude` |
| Personal journal | Personal notes app | Personal, not a source |

Everything else links to the authority instead of copying it. When a record and the code disagree, the code wins and the record is corrected.

## Rhythm

| When | What | Skill |
|---|---|---|
| Before new work branched from `<MAIN_BRANCH>` | Read the related records, check their status in <TRACKER>, give a short brief | `knowledge-resume` |
| During development or fixing | Record decisions, problems, pitfalls and handoffs when they happen; no full check | `knowledge-capture` |
| After a PR merges | Close out the item: area note, backlog, archive; recovery test if the owner agrees | `knowledge-closeout` (Mode A) |
| End of week | Survey (script + <TRACKER>), propose the week's plan, do what the owner picks | `knowledge-closeout` (Mode B) |
| Start of week | The owner reviews `git log reviewed..HEAD`; then `git tag -f reviewed <commit>`. Sessions remind the owner | — |

Every week is different, so the weekly plan is agreed each time, not run in full by default.

## What needs approval

| Free (no need to ask) | Ask the owner first | Never |
|---|---|---|
| Add or correct records in this repo, and commit them | Delete a file in this repo (archiving is free) | Write secrets: passwords, keys, tokens |
| Push this repo to its own remote, if one exists | Run a recovery test (it uses a separate agent and quota) | Copy this repo's content into a product repo |
| Fix stale status lines from <TRACKER> | The weekly plan | Create tracker issues or comments without approval |
| Draft issue texts and PR texts | Edit memory or skills outside this repo | Push or rewrite a product repo outside its own workflow |
| | Delete worktrees, branches, containers, tags | Commit other people's uncommitted files (`git add -A`, `git add .`) |

## Writing rules

- **Language:** notes, skills and docs in <NOTES_LANG>; commit titles and bodies in <COMMIT_LANG>.
- **Commits:** Conventional Commits, `type(scope): title` with short bullets. Types `docs`, `feat`, `fix`, `chore`; scope is the folder or the item key. Stage only your own files.
- **No personal names** in commits or records; use roles. Branch names and paths stay as they are, because they are identifiers.
- **Evidence:** mark facts `[verified]` (seen in code, tests, git or the tracker) or `[assumed]`.
- **Stable identifiers:** PR numbers, issue numbers and function names; not line numbers or commit hashes, which change with rebases.
- **Short:** a problem entry is 3–5 lines; long reports are their own file, linked from NOTES.
- **Header:** every long-lived doc starts with front matter (`status`, `authority`, `source`, `verified`, `superseded_by`, `expires`); the format is in the closeout skill. `README.md`, `CLEANUP.md` and `WORK.md` are exempt.

## Guardrails

1. This repo stays outside every product repo and is never part of a release.
2. No remote until the owner decides the repo is mature; then only a private repo.
3. The skills reach the agent through symlinks in `<SKILL_LINK_DIR>`. If the repo moves or is renamed, the skills disappear silently: the check script reports `skill links: BROKEN`.

## Decisions taken

| Topic | Decision |
|---|---|
| Where decision records live | Here first, because they are often personal experience; not in the product repo |
| Decision file names | Date and slug, not a running number, so parallel sessions cannot collide |
| Approach | Three skills (resume, capture, closeout) plus conventions; no external tool |
| Knowledge edits | Free, committed, reviewed by the owner weekly |
| Weekly check | Proposed and agreed each week; recovery tests only after approval |

Add project-specific decisions here with their date.

## Changing these rules

Edit this file in a commit `docs(governance): …` explaining what changed and why, then update the skills that depend on the rule in the same commit. The owner approves rule changes.
