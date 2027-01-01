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
