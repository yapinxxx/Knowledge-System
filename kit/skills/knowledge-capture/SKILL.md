---
name: knowledge-capture
description: Record <PROJECT> engineering knowledge at the moment it appears — a design decision, a problem with its cause and fix, a review or test finding, an environment trap, or a follow-up idea — into the knowledge repo. Use whenever, during <PROJECT> work, a decision is made or a rejected alternative is discussed, a bug's root cause is found, a review/e2e reports something, the owner says "remember this", "note this", "record why", or a role hands off (fix → review → PR → test), even if the knowledge repo is not named. Keeps entries short, sourced, and marked verified or assumed.
---

# Capture <PROJECT> knowledge during work

Knowledge is cheapest to record when it happens and most expensive to rediscover. The goal is that a future session never has to repeat an investigation or re-argue a decision. Capture is small and frequent; consolidation happens later in `knowledge-closeout`.

Repo: `<KNOWLEDGE_REPO>`.

## What to capture, and where

| What happened | Record it as | Where |
|---|---|---|
| A choice between options that someone may question later | **Decision** (template `templates/decision.md`) | `decisions/<YYYY-MM-DD>-<slug>.md`, linked from `work/<key>/NOTES.md` |
| A problem whose cause took effort to find | **Problem**: symptom → cause → fix → how verified → PR | `work/<key>/NOTES.md` "Problems" (moved to the area note at close-out) |
| An environment or tool trap (worked around, not fixed) | **Pitfall**, one line with the workaround | `work/<key>/NOTES.md` "Pitfalls learned" |
| Something to improve later | **Backlog line**: `- <ID> (priority) what — from <key>, source` | `WORK.md` Backlog |
| A handoff between roles (review findings, e2e result, PR opened/merged) | One line with the PR/issue number and where the report is | `work/<key>/NOTES.md` "State" |

Small things stay one line. Write a decision record only when a reasonable engineer could ask "why didn't we do X instead?".

Name a decision by its date and a slug, e.g. `decisions/2026-01-15-duplicate-add-returns-409.md`, never by a running number: two sessions recording at the same time would both pick the next number. If the name exists, add `-2`.

## How to write an entry

- **Mark evidence:** `[verified]` when you saw it in code, a test run, git or the tracker; `[assumed]` otherwise. Assumptions are fine; unmarked assumptions are what mislead later.
- **Name the source:** function/file names, PR/issue numbers, test names, report paths. Prefer stable identifiers over line numbers or commit hashes, which change with rebases.
- **Record the rejected alternatives** in decisions, with the reason — that is the part most often lost.
- **Status, not copies:** for PRs/issues store the number and link; the state lives in <TRACKER>.
- **Roles, not names:** write "the owner", "a reviewer", "the tester", never a person's name. Identifiers (branch names, paths) stay as they are.
- **Keep it short:** a problem entry is 3–5 lines. Long investigation reports go in `work/<key>/` as their own file, linked from NOTES.

Example problem entry:

```
- Problem [verified]: an entry removed from the allow list was still allowed.
  Cause: the loader read only records of one source type, so others were skipped.
  Fix: loadRecords reads all records (#456); delete now triggers a refresh.
  Verified: TestLoadRecords_AllSources fails before, passes after; e2e on YYYY-MM-DD.
```

## After writing

- If `work/<key>/` does not exist yet, create it from `templates/NOTES.md` and add the key to `WORK.md`.
- Save as in [Saving knowledge changes](../knowledge-resume/SKILL.md#saving-knowledge-changes): commit only your own files without asking; push if the repo has a remote. The owner reviews the week's commits.
- Mention in one line what was recorded and where, so the owner can correct it.

## Boundaries

- Never write secrets (passwords, API keys, tokens) — write how they are set instead.
- Never copy these notes into a product repo; PR texts and issue replies are drafted here and only the owner posts them.
- Decisions stay here first (they are often personal experience); do not propose them for the product repo.
