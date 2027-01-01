# Branch creation rules

## Required sequence

1. Complete project entry and repository inspection.
2. Create or confirm a task record with unique ID and human principal.
3. Declare the agent/person in AGENTS.yml.
4. Identify the exact base repository, ref and commit SHA.
5. Check for existing branches, open PRs, duplicate work and conflicting file ownership.
6. Allocate a unique branch ID and register intent in BRANCHES.yml before implementation. For a new branch, the branch record must land in the same initial PR/change set; a PR without a matching registry record fails CI.
7. Create the branch from the recorded SHA/ref.
8. Verify the branch head equals the intended base before editing.
9. Update the task record with the branch ID and branch name.
10. Record the branch creation in the activity timeline or task log.

## Naming

- AI: ai/<agent-short-name>/<TASK-ID>-<short-purpose>
- Human: human/<contributor-short-name>/<TASK-ID>-<short-purpose>
- Automation: automation/<system>/<TASK-ID>-<short-purpose>
- A sub-branch uses the same pattern and records its parent_branch_id. The parent is a registry relationship, not an invented slash path.

Names are lowercase kebab-case except the stable task ID. Branch names are not identity proof.

## Required metadata

Branch ID, exact name, repository, task ID, agent/person ID, accountable human principal, purpose, base ref and base SHA, intended destination, parent branch if any, creation date, status and PR link/number when opened.

GitHub knows the ref and commits; the registry records why it exists, who owns it, and which task governs it. Store exact base SHA where lineage must remain auditable. CI reconciles live refs with the registry.


## Strict enforcement — no exceptions

The naming formats above are mandatory for every contributor and every new task branch. A platform-generated prefix does not override project law. Do not begin substantive work on a branch that does not match the contributor namespace, registered short name, task ID and purpose.

CI validates branch names and rejects non-compliant active branches and PR heads. A non-compliant historical attempt may remain visible only when explicitly marked `compliance_status: non_compliant`, `status: abandoned`, and accompanied by a factual disposition note. Such a branch is not an accepted contribution, cannot be used as a PR head, and cannot satisfy task acceptance. Preserve its history; do not relabel it as compliant or grant a naming exception.

If a platform cannot create a branch in the required namespace, do not accept its generated branch as the project worker branch. Use a different compliant execution path/provider or stop and report the blocker to the accountable principal.
