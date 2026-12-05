# Knowledge System

**en-US** · [fs-TW](docs/README.fs-TW.md)

A Git-based system for preserving the context behind software work. A dedicated knowledge repo sits alongside your code repositories and records why decisions were made, how difficult problems were solved, and what the next person or agent session should do.

Use the [starter kit](kit/README.md) to set up a knowledge repo for your own project. It includes Markdown templates, three agent skills, a closeout checklist, and a read-only health check.

## Where information belongs

| When you need to know… | Start here |
| --- | --- |
| What the software does today | Code and tests in the product repo |
| Whether an issue is open or a PR has merged | The issue tracker or code forge. Store the issue or PR number in the notes so readers can check the live status. |
| Why an option was chosen or rejected | `decisions/<date>-<slug>.md` |
| Where to pick up active work | [`WORK.md`](kit/WORK.md) and `work/<Key>/NOTES.md` |
| How an area fits together, including known limits and fixes | `areas/<feature>.md` |
| What still needs attention and has no tracker issue | The Backlog in [`WORK.md`](kit/WORK.md) |

Give each item a key such as `123-Login-Timeout`. Use it in notes, worktrees, and branches so the records and checkouts are easy to find at handoff and closeout.

## How the workflow works

| When | Skill | What it produces |
| --- | --- | --- |
| Start or resume work | [`knowledge-resume`](kit/skills/knowledge-resume/SKILL.md) | A short brief based on the notes, Git, and the tracker, with the current state and next step |
| Learn something worth keeping | [`knowledge-capture`](kit/skills/knowledge-capture/SKILL.md) | A decision record, debugging note, handoff, or backlog entry |
| Finish an item | [`knowledge-closeout`](kit/skills/knowledge-closeout/SKILL.md), Mode A | An updated area note, open follow-ups in the backlog, and an archived work folder |
| Review the week | [`knowledge-closeout`](kit/skills/knowledge-closeout/SKILL.md), Mode B | A health report and a proposed plan for the owner to review |

For example, start issue **#123** by creating `work/123-Login-Timeout/NOTES.md`. While debugging, record what caused the timeout and why the team chose its fix. After the PR merges, put the lasting explanation in `areas/login.md` and archive the working notes under `archive/123-Login-Timeout/`. The next session can read the area note and follow the links to verify the details.

## Set it up for a project

1. Copy the contents of [`kit/`](kit/README.md) into a new folder such as `<WORKSPACE>/<PROJECT>-Knowledge/`, outside every code repo, and run `git init` there.
2. Fill in the project name, repo paths, issue tracker, branches, and language preferences. Set the `verified` date in `GOVERNANCE.md` when you review it.
3. Give the skills project-specific names and symlink their folders into the discovery directory for your agent. The kit documents setup for Claude.
4. Commit the configured kit and mark the baseline with `git tag reviewed HEAD`.
5. Add a short pointer in each code workspace's `README.md` or `CLAUDE.md` so new sessions know where to find the project knowledge.

From the new knowledge repo, run the read-only check with Python 3.

```sh
python3 -I skills/*knowledge-closeout/scripts/knowledge_check.py
```

The check reports stale documents, missing metadata, broken links, and commits awaiting review. Review changes with `git log reviewed..HEAD`, then move the `reviewed` tag to the commit you approved.

Keep project records local during setup and use a private remote if you later need one. Keep credentials out of the notes and link back to authoritative sources. The owner reviews knowledge changes and posts updates to the tracker.

## Read more

| Topic | en-US | fs-TW |
| --- | --- | --- |
| Design principles and adoption | [Design guide](Knowledge%20System.md) | [設計佮導入](Knowledge%20System.fs-TW.md) |
| Kit layout and conventions | [Starter kit](kit/README.md) | [Starter kit](kit/README.fs-TW.md) |
| Example prompts and weekly review | [User guide](kit/USER-GUIDE.md) | [使用指南](kit/USER-GUIDE.fs-TW.md) |

[Governance](kit/GOVERNANCE.md) covers roles, evidence, and owner approvals. The [closeout checklist](kit/CLEANUP.md) covers archiving and workspace cleanup.
