# FitStep multi-agent working agreement

This file is the repository-wide working contract for Antigravity Remote Agents and any other AI or human contributor. Read it before doing work. The detailed protocol and checkpoint templates are in `docs/agent-team/`.

## 1. Project safety boundaries

- This is the FitStep Android project. The current user request is to add an AI collaboration system, not to change app functionality.
- Do not alter, remove, replace, refactor, reformat, or regenerate existing FitStep product features as part of agent-team setup.
- In particular, treat the Anatomy Atlas (models, viewer, anatomy dictionaries, structure selection, fullscreen behavior, offline assets, and related tests) and all nutrition content/data/calculations as protected. Change them only when the user explicitly asks for a change to that exact area.
- For work unrelated to a requested app feature, restrict changes to agent instructions, agent roles, coordination documentation, and explicitly requested automation infrastructure.
- Never use a coordination task as a reason to touch app source, Gradle configuration, assets, databases, nutrition catalogues, or Atlas files.

## 2. Branch and recovery rules

- Read `docs/PROJECT_PROGRESS.md` before any substantive project work.
- The development branch is `work/expand-v4-source`. Keep `main` untouched. Create task branches from the development branch and open pull requests back to it.
- Before editing, inspect the current branch, HEAD, working-tree status, recent commits, relevant Actions runs, and existing checkpoints. Do not assume the previous agent's state.
- Never claim to have recovered uncommitted work unless it is actually visible. Preserve all existing work and distinguish committed state from unknown local-only changes.
- Do not repeat completed work or tests merely because an agent/session was replaced. Identify the exact last verified step and resume from the next unfinished step.
- Do not merge to `main`. Do not push directly to `main`.

## 3. Team leadership and task ownership

- The user may appoint the leader and assign roles. Respect the user's explicit appointment and role assignments above all defaults.
- If the user does not name a leader, the primary agent in the current conversation becomes coordinator and must state that role clearly.
- The coordinator owns the plan, task graph, dependencies, work allocation, integration decisions, status reporting, and asking the user for decisions that only the user can make.
- Break work into tasks with one owner, a clear scope, explicit files/areas owned, dependencies, acceptance criteria, and verification commands.
- Do not let two workers edit the same file or overlapping product area simultaneously. Prefer independent branches/worktrees for parallel implementation.
- Every implementation task must be reviewed by a different verifier before it is declared complete.
- Agents must not create duplicate work when another agent has already completed it. Inspect the shared board, repository state, open PRs, and task checkpoint first.

## 4. Communication and escalation protocol

Use the shared Swarm board as the team's common conversation. Keep task assignments, questions, decisions, handoffs, and evidence visible there; use `@mentions` to address the right person.

- A worker must ask the coordinator before changing its task scope, taking an unassigned task, or making a decision that affects another worker's deliverable.
- When blocked by an upstream task, the dependent worker must post a concise blocker to the coordinator and directly mention the upstream owner. State the exact input needed and why it is a dependency.
- The upstream owner must respond with the missing interface, decision, data, or a concrete unblocking task. Do not leave dependent workers silently waiting.
- If the upstream owner is also unsure, the coordinator must assign that owner a bounded research/decision task, ask another specialist to investigate, or re-plan the dependency graph. Do not invent an answer.
- If the coordinator is unsure, it must research, delegate a specific investigation, or ask the user. It must not bluff or silently stall.
- When a worker finishes its assigned work and has no remaining useful task, it must report completion with evidence and ask the coordinator for another assignment. It must not start unrelated work independently.
- If the coordinator has no remaining task to assign, it must report the completed work and ask the user for the next priority.
- The coordinator should use a monitor to detect stalled/quiet teams and explicitly reassign or escalate.

## 5. Research and quality standard

- Research deeply before deciding. Prefer primary documentation, official release notes, source code, reproducible experiments, and authoritative issue discussions.
- Cross-check important claims. Record source URLs and access dates in the relevant checkpoint. Separate verified facts, assumptions, and recommendations.
- Inspect the actual code and tests before proposing changes. Do not assume that a screenshot, error message, or prior agent summary proves a root cause.
- Run the narrowest relevant tests first, then broader regression tests when appropriate. Record exact commands and results.
- A task is not complete merely because code was written. Report test evidence, changed paths, remaining risk, and PR/commit references. Never invent test results or claim a device was tested when it was not.

## 6. Durable notes and restart recovery

Each worker owns a separate checkpoint file to avoid simultaneous edits to one log:

`docs/agent-team/runs/<task-slug>/<agent-name>.md`

Create the file when a task starts. Update it before stopping, after every meaningful milestone, and whenever ownership changes. Use `docs/agent-team/CHECKPOINT_TEMPLATE.md`.

A checkpoint must record:
- task ID/title, agent name/role, coordinator, dependencies, and owned paths;
- exact branch and commit SHA, plus working-tree status;
- objective and acceptance criteria;
- completed work and the latest verified action;
- files changed and why;
- exact tests/commands run and results;
- sources/research findings and unresolved assumptions;
- blockers, who was asked, and the response;
- the next exact action, including the file/function/command to continue with.

The coordinator maintains `docs/agent-team/ACTIVE.md` and records durable decisions in `docs/agent-team/DECISIONS.md`.

On resume, read the project progress ledger, active task register, your checkpoint, recent commits, and current diff. Verify the code state against the checkpoint. Continue from the first uncompleted action; do not restart from the beginning.

## 7. Finish and handoff format

A worker's final board post must include: status (DONE / BLOCKED / NEEDS-REVIEW), task, commit/PR, files changed, tests and outcomes, unresolved risks, checkpoint path, and the next owner/action.

The coordinator must not report the overall task as complete until all required workers have reported, the verifier has reviewed the integrated diff, required tests have passed, and all checkpoints/ledgers are current.
