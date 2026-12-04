---
name: knowledge-closeout
description: Consolidate <PROJECT> knowledge after work ends, and run the weekly knowledge check. Use whenever a <PROJECT> PR is merged or an issue is closed, a feature is "done", the owner asks to "close out", "wrap up", "archive", "hand off" or "consolidate" an item, asks for the weekly check, or wants to know which notes are stale, duplicated or obsolete — even if the knowledge repo is not named. Updates the area note, turns follow-ups into backlog or proposed issues, flags stale skills/memory, archives finished items, and tests that a fresh agent could recover the context.
---

# Close out <PROJECT> knowledge (after merge, and weekly)

Repo: `<KNOWLEDGE_REPO>`.

The working trail of an item (`work/<key>/`) is useful while it is active and noise afterwards. Close-out keeps what a future engineer needs — how it works now, why, what went wrong and how it was solved, what is left — in the long-lived area note, and archives the rest. The large check runs once a **week**; after a single merge, a short close-out of that item is enough.

## Mode A — close out one item (after its PRs merged)

1. **Confirm it is done** (read-only): every PR in `work/<key>/NOTES.md` merged in <TRACKER>; if the work targets both `<MAIN_BRANCH>` and a release branch, check both (a fix on release but not on main is a real gap).
2. **Consolidate into `areas/<feature>.md`** (create from `templates/area.md` if missing). Update only what changed:
   - *Map*: components, key functions/files, data, API routes — so the next session needn't grep.
   - *Decisions*: one line each, linking `decisions/<date>-<slug>.md`.
   - *Known limits*: current behaviour that is intentional or accepted.
   - *Resolved problems*: symptom → cause → fix → PR, from the NOTES "Problems".
   - Set the header `verified:` to today for what you checked.
3. **Follow-ups**: move open items to `WORK.md` Backlog (one line each, with source). For the actionable ones, **draft** an issue text in `work/<key>/` and list them for the owner; never create issues yourself.
4. **Derived caches**: list agent memory entries and skills that describe this feature (grep the agent's memory and skills directories); say which are now wrong and propose the edit. Do not edit them without the owner's OK.
5. **Archive**: move `work/<key>/` to `archive/<key>/`, move its line in `WORK.md` to Done with PR numbers and date. Run [CLEANUP.md](../../CLEANUP.md) as a *list* of worktrees, branches, containers and tags with the key — ask before deleting anything.
6. **Recovery test** (ask first: it starts a separate agent and uses quota). Offer it with a one-line reason; the owner may say yes, later, or skip. If yes: start a fresh subagent with no conversation context and only the records (knowledge repo, product repos read-only, tracker read-only), and ask it the questions in `references/recovery-test.md`. Fix the gaps it reports in the area note. If skipped, write "recovery test: not run" in the item's Done line so the next weekly check can offer it again.
7. Save as in [Saving knowledge changes](../knowledge-resume/SKILL.md#saving-knowledge-changes). Report: what was consolidated, archived, proposed, and any gap left.

## Mode B — weekly check (all items)

Every week is different (a release week, a quiet week, low quota), so the weekly check is agreed with the owner, not run in full by default.

1. **Survey (cheap, read-only):** `python3 -I skills/knowledge-closeout/scripts/knowledge_check.py` from the repo root. It lists docs with missing headers, `verified` older than 90 days, temporary docs with their expiry event, broken links, every PR/issue number in `WORK.md`, the unreviewed knowledge commits, and whether the skill links still point here (`BROKEN` → tell the owner first). Check each listed PR/issue in <TRACKER>.
2. **Propose the week's plan and ask.** A short table of what could be done, each with a rough size (small / medium / needs an agent):
   - status lines to update (small);
   - items now merged that could be closed out with Mode A (medium each);
   - recovery tests to run (needs an agent each), including Done lines that say "recovery test: not run";
   - Backlog triage (medium);
   - stale docs to re-verify or mark `superseded` (small each).
   Ask the owner what to do this week and wait for the answer.
3. Do the agreed parts only. Backlog triage stays a proposal (*issue* with draft text, *keep*, or *drop*); never delete a doc without approval.
4. Save, then report in a short table: updated, closed out, proposed issues, stale docs, left for next week, decisions needed from the owner.

## Document header

Every long-lived doc in the repo starts with this front matter (the script reads it):

```yaml
---
status: current        # current | superseded | historical | temporary
authority: <what this doc is the source of truth for, or none>
source: <code paths, PR/issue numbers the facts come from>
verified: YYYY-MM-DD   # last date the facts were checked
superseded_by:         # path, when superseded
expires:               # event, when temporary (e.g. "PR #123 merged")
---
```

## Boundaries

- Never copy knowledge-repo content into a product repo, never write secrets. Push the knowledge repo only to its own remote, if it has one.
- <TRACKER> is read-only: draft issue texts, never create issues or comments.
- Ask before deleting files, branches, worktrees or containers; archiving inside the knowledge repo is fine.
