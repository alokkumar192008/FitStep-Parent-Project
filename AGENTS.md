# FitStep City — mandatory instructions for agents

This file is the root entry point for coding agents. The constitution and linked policies are authoritative. These instructions apply before reading or changing any project file.

## STOP: before doing anything

1. Read this file completely.
2. Read PROJECT_MAP/MASTER_INDEX.md, PROJECT_MAP/CITY_MAP.md, GOVERNANCE/PROJECT_CONSTITUTION.md and GOVERNANCE/POLICY_PRECEDENCE.md.
3. Read GOVERNANCE/PROJECT_ENTRY_AND_HISTORY_INSPECTION.md and GOVERNANCE/REPOSITORY_INSPECTION_RULES.md.
4. Read the task record, current status, related feature map, architecture map, applicable original requirements, related ADRs, previous implementation records, build/test records, and latest handovers.
5. Inspect the live GitHub repository state: default branch and SHA, current branch and SHA, uncommitted local changes if a local checkout exists, open/closed PRs, relevant branch refs, checks, and protection/ruleset status. Never infer local uncommitted changes from GitHub.
6. Identify yourself in REGISTRY/AGENTS.yml using a declared name such as ChatGPT, Claude, Gemini, DeepSeek, or another actual agent label. Do not claim cryptographic identity from a self-declared name.
7. Confirm the accountable human principal. An agent may not operate without a responsible human/organizational principal recorded for the task.
8. Register or verify the task and branch before implementation. Follow separate creation, joining, working, and sub-branch procedures.
9. State the exact files, areas, and product features that are protected or out of scope.
10. Only then begin authorized changes.

## During work

- Work only within the registered task and branch scope.
- Never work directly on main or another protected integration branch.
- Never overwrite, reset, force-push, or discard work you did not create.
- Before every edit session, inspect the latest branch head and working tree. Re-check after a context interruption.
- Ask before expanding scope into a protected feature, original requirement, release/security control, or governance law.
- Record meaningful implementation decisions and evidence as work progresses.
- Update every affected map, registry, index, feature record, ADR, changelog, build record and handover. Do not wait for a future maintainer.
- A sub-task that needs a separate branch must register its parent task and parent branch; do not create an untracked side branch.
- Do not claim tests, builds, device checks, approvals, signatures, or merges that were not observed.

## Before finishing or stopping

- Run the applicable checks and preserve raw workflow links and exact source SHAs.
- Record changed paths, reason, task, branch, commit, tests, build IDs, artifacts, checksums, known issues, scope exclusions and next steps.
- Update status, registries, city maps and the timeline.
- Leave a durable handover even when blocked or interrupted.
- Report what another agent should inspect next, including exact file paths, PRs, commits, workflow runs and unresolved decisions.

## Law improvement

Agents must contribute useful improvements to the city. They may propose law amendments, new checks, better maps, and maintenance tasks. They must not silently amend the constitution, lower a non-negotiable requirement, approve their own PR, or merge their own governance change. Use GOVERNANCE/GOVERNANCE_AMENDMENT_PROCESS.md.

## If instructions conflict or evidence is missing

Stop the affected action, preserve all work, record the conflict or uncertainty, and escalate to the accountable human principal. Prefer verified source evidence over stale summaries. Never invent project history.
