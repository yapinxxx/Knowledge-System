# User guide — the <PROJECT> knowledge system

**en-US** · [fs-TW](USER-GUIDE.fs-TW.md)

This guide shows how to use the knowledge repo day to day. The rules behind it are in [GOVERNANCE.md](GOVERNANCE.md); the layout is in [README.md](README.md).

## 1. What it is for

Code shows *what* the system does. It does not show *why* it was built that way, what was tried and rejected, what broke and how it was fixed, or what is still left. This repo keeps exactly that, so that weeks later you (or a colleague, or a fresh Claude session) can pick up the work in minutes instead of re-investigating.

You rarely edit it by hand. Three Claude skills do most of the writing; you steer and review.

## 2. One-time setup

1. Copy the kit to a folder **outside** every code repo, e.g. `<WORKSPACE>/<PROJECT>-Knowledge/`, and run `git init`.
2. Replace the placeholders: `grep -rn '<[A-Z_]*>' .` lists them.
3. Link the three skills where Claude finds them, e.g. `ln -s "$PWD/skills/knowledge-resume" <SKILL_LINK_DIR>/`.
4. First commit, then `git tag reviewed HEAD`.
5. Add one line to each code workspace's `CLAUDE.md`: "Project knowledge lives in `<KNOWLEDGE_REPO>`; use the knowledge skills."

## 3. Everyday use

You talk to Claude normally; the skills start by themselves when the situation matches. The phrases below are examples, not commands.

### Starting or resuming work → `knowledge-resume`

Say, for example:
- "Continue the login-timeout work."
- "Where are we with #123?"
- "What did we decide about the retry policy?"

Claude reads `WORK.md`, the area note, the item's `NOTES.md` and linked decisions, checks every PR/issue in <TRACKER> and git, and gives a **context brief**: purpose, real current state, how it works, decisions, limits, pitfalls, next step, and which records were out of date. Lines are marked `[verified]` or `[from notes]`.

For new work it creates `work/<Key>/NOTES.md` and adds a line to `WORK.md` Active.

**Your part:** read the brief; correct anything wrong.

### While working → `knowledge-capture`

Claude records knowledge when it appears:

| When this happens | It goes to |
|---|---|
| A choice someone may later question | `decisions/<date>-<slug>.md` |
| A bug whose cause took effort to find | `work/<Key>/NOTES.md` → Problems |
| A tool or environment trap | `work/<Key>/NOTES.md` → Pitfalls |
| An idea or follow-up for later | `WORK.md` → Backlog |
| A handoff: review found X, e2e passed, PR opened | `work/<Key>/NOTES.md` → State |

You can also ask directly: "remember this", "record why we chose X", "add this to the backlog".

Claude commits each change by itself (only its own files) and tells you in one line what it recorded.

### After a PR merges → `knowledge-closeout` (Mode A)

Say: "Close out 123-Login-Timeout" or "the PR is merged, wrap it up".

Claude:
1. Confirms in <TRACKER> that all PRs are merged (main and release, if both).
2. Moves the lasting knowledge into `areas/<feature>.md`: map, decisions, limits, resolved problems.
3. Moves open follow-ups to the Backlog, and drafts issue texts for you; it never posts them itself.
4. Lists agent memory or skills that are now wrong and proposes fixes.
5. Archives `work/<Key>/`, and lists worktrees, branches and containers to clean ([CLEANUP.md](CLEANUP.md)), asking before it deletes anything.
6. Offers a **recovery test**: a fresh agent with no context tries to answer six questions from the records alone. It uses quota, so you decide.

### End of the week → `knowledge-closeout` (Mode B)

Say: "Run the weekly knowledge check."

Claude runs `knowledge_check.py` (missing headers, stale docs, broken links, open PR numbers, unreviewed commits), checks the tracker, and **proposes** a plan with sizes. You pick what to do this week; it does only that.

### Start of the week → your review

Claude reminds you. Then:

```sh
git log --stat reviewed..HEAD     # what the sessions recorded last week
git tag -f reviewed HEAD          # after you are satisfied
```

Fix anything wrong with a normal commit.

## 4. Who may do what

| Claude does freely | Claude asks you first | Never |
|---|---|---|
| Add and correct records, commit them | Delete a file (archiving is free) | Write secrets |
| Fix stale status from the tracker | Run a recovery test | Copy notes into a product repo |
| Draft issue and PR texts | The weekly plan | Post issues or comments in <TRACKER> |
| | Edit memory or skills outside this repo; delete branches, worktrees, containers | Commit other people's files |

## 5. Writing rules (when you write by hand)

- Mark facts `[verified]` (seen in code, test, git, tracker) or `[assumed]`.
- Use PR/issue numbers and function names; not line numbers or commit hashes.
- Write roles ("the owner", "a reviewer"), never personal names.
- Keep entries short: a problem is 3–5 lines; long reports are separate files, linked.
- Never write passwords, keys or tokens; write *how* they are set (`from $APP_TEST_PASSWORD`).
- Long-lived docs start with the front matter shown in the closeout skill.
- Commits: Conventional Commits, `type(scope): title`, in <COMMIT_LANG>.

## 6. A typical week

| Day | You say | What happens |
|---|---|---|
| Mon | "Start the export feature, issue #200." | Resume reads related areas, gives a brief, creates `work/200-Export/` |
| Tue | (debugging) | Capture records the root cause under Problems |
| Wed | "Why not stream the file instead?" | Capture writes a decision with the rejected option |
| Thu | "PR merged, close it out." | Closeout updates `areas/export.md`, archives, lists cleanup |
| Fri | "Weekly knowledge check." | Proposed plan; you pick two items |
| Next Mon | — | Claude reminds you; you review `git log reviewed..HEAD` and move the tag |

## 7. FAQ

**A note says one thing, the code another?** The code wins. Claude reports it under "Records out of date" and corrects the note.

**Where does status live?** In <TRACKER>. Notes only store the number.

**Do I need this for a one-line fix?** No. Capture only what a future reader would otherwise have to rediscover.

**The skills stopped triggering.** The repo was probably moved or renamed. Run the check script with `--skill-links <SKILL_LINK_DIR>`; it reports `BROKEN` and which link to fix.

**Can the repo get a remote?** Only when the owner decides, and only a private one. After that, Claude pushes every knowledge commit as a backup.
