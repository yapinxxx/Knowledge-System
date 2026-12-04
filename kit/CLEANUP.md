# Closing an item

Run when the item's PRs are merged and its issue is closed. Search by the item's key; ask the owner before deleting anything pushed or anything that needs `sudo`.

1. **Containers and servers** started for the item (`docker ps -a`, dev servers): stop and remove them.
2. **Temporary worktrees** with the key (`*-Dev/<Key>`, `*-Test/<Key>`): restore tracked files, then `git worktree remove`.
3. **Role worktrees** back to idle (fix, review): `git switch --detach origin/<MAIN_BRANCH>` (restore runtime changes first).
4. **Branches** with the key: local; remote only after the PR is merged. Check a squash-merged branch's content is on `<MAIN_BRANCH>` before deleting it.
5. **Backup tags** made for the item (`backup/*`).
6. **Notes:** decisions and pitfalls → `areas/` (and agent memory if used); open follow-ups → Backlog lines; move `work/<Key>` to `archive/`; update WORK.md Done.
