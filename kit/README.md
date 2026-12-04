# <PROJECT>-Knowledge

**en-US** · [fs-TW](README.fs-TW.md)

The **knowledge role** for <PROJECT> work: what is in progress, why, what comes next, and what was learned. It sits beside the code workspaces and covers <REPOS>.

```
<WORKSPACE>/
├── <PROJECT>-Code/          code roles (README, ROLES, worktrees)
└── <PROJECT>-Knowledge/     this repo: knowledge role
```

**Start here:** [WORK.md](WORK.md) — Active, Waiting, Backlog, Done. **Rules:** [GOVERNANCE.md](GOVERNANCE.md) — roles, what goes where, rhythm, approvals. **How to use it:** [USER-GUIDE.md](USER-GUIDE.md).

## Guardrails

This repo holds internal notes, drafts and decisions. It must never end up in a product repo or a release.

1. **Outside the code repos.** Not inside any worktree, so no `git add` in a product repo can pick it up.
2. **Local first.** No remote until the owner decides it is mature; then only a private repo. Once a remote exists, every knowledge commit is pushed to it as a backup.
3. **No secrets.** Never write passwords, API keys or tokens; write how they are set (e.g. "throwaway, from `$APP_TEST_PASSWORD`").
4. **One exit, through the owner.** PR texts and issue replies are drafted here; only the owner posts them to <TRACKER>.
5. **Code workspaces only point here.** Their README/CLAUDE.md mention this path; no content is copied into a product repo.

## Layout

| Path | What |
|---|---|
| [WORK.md](WORK.md) | The one index of work across all covered repos |
| [GOVERNANCE.md](GOVERNANCE.md) | Rules: roles, authorities, rhythm, approvals, writing rules |
| `work/<Key>/` | One folder per active item: `NOTES.md` plus drafts, reports, images |
| `areas/` | What a feature is **now**: map, settled decisions, known limits. Long-lived |
| `archive/<Key>/` | Finished items, moved from `work/` |
| `decisions/` | One file per decision, `<YYYY-MM-DD>-<slug>.md` ([template](templates/decision.md)) |
| `skills/` | The three skills that maintain this repo: resume, capture, closeout |
| [templates/](templates/NOTES.md) | Outlines for NOTES, area notes and decisions |
| [CLEANUP.md](CLEANUP.md) | Checklist for closing an item (worktrees, branches, containers, notes) |

## The key

One key `<Issue>-<Topic>` ties an item together, e.g. `123-Login-Timeout`:

| Thing | Name |
|---|---|
| Notes | `work/123-Login-Timeout/` |
| Temporary worktrees | `<repo>-Dev/123-Login-Timeout`, `<repo>-Test/123-Login-Timeout` |
| Branches | `dev/123-login-timeout`, `pr/123-login-timeout` (adapt to the team's convention) |

Closing an item is mechanical: find everything with its key, clean it ([CLEANUP.md](CLEANUP.md)), move `work/<Key>` to `archive/`.

## Lifecycle

| Stage | When | Job |
|---|---|---|
| Capture | During work, at every handoff (review findings, test results, PR comments) | One line in WORK.md Backlog, with its source |
| Organize | An item starts | Create `work/<Key>/NOTES.md` from the template; add it to Active |
| Keep current | Each step: fix → review → PR → merge | Update the item's State and Next step |
| Triage | Weekly, or per release | Each Backlog line: tracker issue, keep, or drop |
| Close out | PR merged, issue closed | Lasting decisions and pitfalls → `areas/`; clean up; archive |
| Retire | A doc is no longer true | Mark it `superseded` or delete it (with approval) |

## Weekly rhythm

- **During the week:** sessions record and commit knowledge without asking (only their own files), and push when a remote exists.
- **End of week:** the knowledge check (`knowledge-closeout`, Mode B). Claude proposes the week's plan; the owner picks what to do.
- **Start of week:** the owner reviews the knowledge commits since the tag `reviewed` (`git log reviewed..HEAD`). Sessions remind the owner. After the review: `git tag -f reviewed <commit>`.

<TRACKER> owns the **status** of anything that has an issue; this repo owns the **thinking** (why, how, what was learned) and the untracked Backlog.

## Other roles

The code roles (developer, reviewer, fixer, tester, PR preparer) keep their worktrees in the code workspaces. At each handoff they leave one line for this role: "review found X", "e2e passed, report at …". This role files it.
