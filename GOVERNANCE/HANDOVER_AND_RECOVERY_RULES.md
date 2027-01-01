# Handover and recovery rules

A handover is mandatory when a task is completed, paused, interrupted, blocked, transferred, or a contributor stops participating.

A complete handover records:
- Task ID, task title, repository, branch, base SHA and current HEAD SHA.
- Contributor/agent declaration and accountable human principal.
- Completed work and evidence.
- Changed paths and why they changed.
- Exact commits, PRs, review comments and workflow run links.
- Builds/artifacts/checksums and their source commit.
- Tests run and explicit results; tests not run and why.
- Known defects, risks, uncertainties and protected areas not touched.
- Unfinished work, dependencies, owner and next action.
- Exact next files, original specifications, history records or other resources the next contributor must inspect first.

After interruption, recover from the latest handover, branch head, working tree (if local), PR, CI and progress ledger. Preserve uncommitted changes. Never repeat completed work unless new evidence shows regression or a new acceptance criterion.
