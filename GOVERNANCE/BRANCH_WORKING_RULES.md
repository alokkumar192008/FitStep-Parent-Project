# Working in an existing branch

Joining an existing branch is different from creating one.

1. Read the branch registry entry and its task; confirm the named owner/principal authorizes the join.
2. Inspect the branch's current HEAD, base, complete diff against base, commits, PR, review threads, CI, uncommitted work and active contributors.
3. Confirm the new assignment is within the registered scope. A new scope needs a task amendment or child task.
4. Add the joining contributor/agent to the task/branch record with responsibility and time window. Do not overwrite the original branch owner.
5. Coordinate file ownership. Use separate worktrees/local checkouts where possible; do not have two agents edit the same working tree concurrently.
6. Never reset, rebase, force-push, amend away, revert, or delete another contributor's commits without explicit authorization.
7. Commit only your own reviewed changes with task references. Re-check the diff before pushing.
8. Update the branch/task registry, activity log, relevant documentation, and handover.
9. If the branch has drifted or conflicts with a newer base, report and propose a merge/rebase plan before changing its history.

A contributor who merely reviews or researches may be recorded as read-only and need not be granted write access.
