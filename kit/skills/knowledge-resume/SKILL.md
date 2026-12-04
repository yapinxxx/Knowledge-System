---
name: knowledge-resume
description: Recover the context of earlier <PROJECT> work before continuing it, so nothing is investigated twice. Use whenever the owner starts new development from <MAIN_BRANCH>, resumes or reopens a feature or issue, asks "what was I doing on X", "where are we with X", "what did we decide about X", or before branching a new dev/fix worktree — even if the knowledge repo is not mentioned. Reads the knowledge repo (WORK.md, areas/, work/, decisions/), checks the recorded status against <TRACKER> and git, and gives a short verified context brief.
---

# Resume <PROJECT> work from the knowledge repo

The knowledge repo is `<KNOWLEDGE_REPO>`. Its job: when the owner comes back to related work weeks or months later, recover the context quickly and continue without repeating earlier investigations. This skill is the "read" side of that job.

## Why the checks matter

Records drift: a note says a PR is "not opened" while the tracker shows it merged, or a date is off by a day. A brief built on stale records sends the next session down the wrong path, so status always comes from <TRACKER> and git, never from the notes alone. Notes own the *why*; the tracker owns the *state*.

## Steps

1. **Find the item.** Read `WORK.md`. Match the request to a key (`<Issue>-<Topic>`) or a feature area (`areas/<feature>.md`). If nothing matches, it is new work: go to step 6.
2. **Read in this order** (stop when you have enough):
   1. `areas/<feature>.md` — the feature as it is now: map, decisions, limits, resolved problems.
   2. `work/<key>/NOTES.md` — goal, state, next step, decisions, pitfalls.
   3. `decisions/` entries linked from them.
   4. Only then code: the module `README.md` / `CLAUDE.md` in the product repo, then the source files named in the area map.
3. **Verify the state** (read-only):
   - For every PR or issue number in the records, look it up in <TRACKER>; note merged / open / closed and dates.
   - For branches named in the records: fetch only what you need, with a time limit: `timeout 60 git -C <checkout> fetch -q origin <MAIN_BRANCH> <RELEASE_BRANCH> <branch>`. A full fetch can hang. If it fails or times out, do not retry: use the existing `origin/*` refs, compare tips with `timeout 30 git ls-remote origin <branch>`, and say in the brief which refs may be old. Then check whether the branch's commits are on `origin/<MAIN_BRANCH>` and on the release branch.
   - If a fix was meant for both main and a release, check both — parity gaps are easy to miss.
4. **Run the freshness check** for the files you read: `python3 -I skills/knowledge-closeout/scripts/knowledge_check.py --path <files>` (from the repo root). It reports missing headers, stale `verified` dates, expired temporary docs, broken links, the unreviewed knowledge commits, and whether the skill links still point here. If it says `skill links: BROKEN`, tell the owner at once.
5. **Give the brief** in this shape, marking each line **[verified]** (seen in tracker/git/code today) or **[from notes]**:

   ```
   ## <key or feature> — context brief (<date>)
   Purpose: …
   Current state: … (PRs/branches with their real status)
   How it works: … (components, where data lives, key functions)
   Decisions: … (with links)
   Constraints / known limits: …
   Pitfalls to avoid: …
   Next step: …
   Records out of date: … (what you found stale, and the correct value)
   Knowledge to review: N commits since `reviewed` (always at the start of the week; other days only if N > 0 and the oldest is more than a week old)
   ```

   Keep it short; link to the records rather than copying them.
6. **New work:** create `work/<key>/NOTES.md` from `templates/NOTES.md`, add a line to `WORK.md` Active (key, goal, issue number, next step). Read the related `areas/` note first so earlier decisions and pitfalls are known before any code is written.
7. **Fix stale status** you found: update the lines in `WORK.md` / `NOTES.md` with the verified values and today's date, then save as in "Saving knowledge changes". Tell the owner what changed.

## Saving knowledge changes

Do not ask before changing the knowledge repo; the owner reviews the week's knowledge commits instead. So every change must land in a commit the owner can review:

1. Stage only the files you changed (`git add <path> …`, never `-A` / `.`), because the repo may hold other uncommitted work. Check `git status -s` before and after.
2. Commit in **Conventional Commits** form, title and body in <COMMIT_LANG>.
   - Title: lowercase `type(scope): title`. Types: `docs` (notes, areas, decisions, work items), `feat` / `fix` (skills, scripts), `chore` (moves, archiving). Scopes: `work`, `areas`, `decisions`, `skills`, `templates`, `governance`, or the item key.
   - Body: short bullets on what changed and why.
   - **No personal names**, in commits or notes: write roles (the owner, reviewer, tester). Branch names and paths stay as they are.
3. If `git remote` lists a remote, push it as a backup (standing approval for this repo only). No remote: skip.
4. When the owner says the knowledge commits are reviewed, move the marker: `git tag -f reviewed <last reviewed commit>`.

## Boundaries

- Product repos and <TRACKER> are read-only here: never push a product repo, never create issues or comments.
- Never copy knowledge-repo content into a product repo, and never write secrets into notes.
- If a record and the code disagree, trust the code and say so in "Records out of date".
