# Repository and working-state inspection rules

Before any edit:
- Confirm repository name/URL, visibility, default branch and permissions.
- Fetch current branch heads, commit SHAs, open PRs, recent commits, Actions/checks, releases and rulesets/branch protection where permissions allow.
- Inspect status and uncommitted changes in the actual local checkout if available. GitHub cannot reveal unpushed local files.
- Check the current working branch, upstream, merge base, changed files, staged and unstaged changes, and untracked files.
- Review the relevant architecture, feature and file maps; original requirements; tests; ADRs; task history; implementation records; prior PR feedback; and handovers.
- Identify other agents' active branches and overlapping file ownership.
- Establish a recovery point and record the inspected base SHA.

If a check is unavailable due to permissions, tool limitations or repository access, mark it unavailable. Do not translate lack of access into a claim that no rule or data exists.
