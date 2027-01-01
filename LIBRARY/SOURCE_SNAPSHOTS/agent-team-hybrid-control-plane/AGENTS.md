# FitStep multi-agent working agreement

This file is the repository-wide contract for Antigravity and any other AI or human contributor. The protocol is provider-neutral; runtime-specific capabilities are optional.

## 1. Project safety boundaries

- The current team setup task is coordination infrastructure, not a request to change app functionality.
- Do not alter, remove, replace, refactor, reformat, or regenerate existing FitStep product features as part of team setup.
- In particular, treat the Anatomy Atlas (models, viewer, anatomy dictionaries, structure selection, fullscreen behavior, offline assets, and related tests) and all nutrition content/data/calculations as protected. Change them only when the user explicitly asks for a change to that exact area.
- For unrelated work, restrict changes to agent instructions, coordination documentation, and explicitly requested automation infrastructure.
- Never use a coordination task as a reason to touch app source, Gradle configuration, assets, databases, nutrition catalogues, or Atlas files.

## 2. Branch and recovery rules

- Read `docs/PROJECT_PROGRESS.md` before any substantive project work.
- The development branch is `work/expand-v4-source`. Keep `main` untouched. Create task branches from the development branch and open PRs back to it.
- Before editing, inspect current branch, HEAD, working-tree status, recent commits, relevant Actions runs, open PRs, and existing checkpoints.
- Never claim uncommitted or local-only work was recovered unless it is visible. Distinguish committed repository state from unknown workstation-only changes.
- Do not repeat completed work or tests merely because an agent/session was replaced. Verify the last completed action and continue from the next unfinished step.
- Do not push or merge to `main`.

## 3. Leadership, ownership and verification

- The user may appoint the leader and assign roles. Respect explicit assignments above defaults.
- If the user does not name a leader, the primary agent in the current conversation becomes coordinator.
- The coordinator owns the plan, dependency graph, assignments, integration, status reporting, and user decisions.
- Every task has one owner, explicit owned/excluded paths, dependencies, acceptance criteria, a branch, and a checkpoint.
- Do not allow two writers to edit the same file or overlapping product area concurrently. Use separate branches/PRs for independent implementers.
- Every implementation task is reviewed by a different verifier. Self-review alone is not independent verification.
- Inspect the active register, issues, PRs and checkpoints before assigning work to avoid duplicates.

## 4. Communication and escalation

Use the Antigravity Swarm board for live communication when all workers are in that runtime. Use the task's GitHub issue thread as the durable cross-provider channel.

- A cross-provider agent must not assume it can read the Antigravity board. Mirror important decisions, questions, blockers, handoffs and evidence to the GitHub issue.
- Use @mentions to identify the responsible worker and upstream owner. On GitHub, mention the actual account; on the Swarm board, mention the named agent.
- A worker must ask the coordinator before changing scope, taking an unassigned task, or making a decision that affects another deliverable.
- If blocked by an upstream dependency, the worker must mention both the upstream owner and coordinator, identify the exact missing input, and explain impact.
- The upstream owner must provide the missing interface/decision/data or a concrete unblocking task. If unsure, the coordinator assigns bounded research or replans. Nobody invents an answer.
- A finished/idle worker reports evidence and asks the coordinator for another assignment. It must not start unrelated work.
- When no useful task remains, the coordinator reports the result and asks the user for the next priority.

## 5. Research and quality

- Prefer official documentation, source code, release notes, tests, and authoritative issue discussions.
- Cross-check important claims and record source URLs plus access dates in checkpoints.
- Separate verified facts, assumptions, recommendations and unresolved risks.
- Run focused checks first, then broader regression tests when appropriate. Record exact commands and results.
- Completion requires a different verifier, evidence, PR, checkpoint updates and accurate ledger status.

## 6. Durable notes and interruption recovery

Every worker maintains its own file at `docs/agent-team/runs/<task-slug>/<agent-name>.md`. Use `CHECKPOINT_TEMPLATE.md`.

A checkpoint records task/role/coordinator/dependencies, owned and excluded paths, exact branch/HEAD/working-tree state, objective/acceptance criteria, completed steps, changed paths, test commands/results, sources/decisions, blockers/upstream responses, and the next exact action.

The coordinator maintains `ACTIVE.md` and `DECISIONS.md`. On resume, read these records, the app progress ledger, recent commits, PRs, Actions and the current diff. Verify the recorded state instead of trusting a summary.

## 7. Finish and handoff

A final worker report includes status (DONE / BLOCKED / NEEDS-REVIEW), task ID, commit/PR, changed paths, tests/evidence, risks, checkpoint path, and next owner/action. Do not mark the overall task complete until independent review and required checks are complete.
