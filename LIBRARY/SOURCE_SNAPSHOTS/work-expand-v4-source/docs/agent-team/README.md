# FitStep AI team

This repository now contains a reusable coordination contract for an AI team built around **Google Antigravity Remote Agents and Swarm**. GitHub remains the source of truth for code, branches, commits, pull requests, and durable work notes. Antigravity's Swarm board is the live team room for assigning work, asking questions, resolving blockers, and watching progress.

## Why this stack

Antigravity Remote Agents can work in a Google-managed cloud workspace connected to a GitHub repository. They keep running when the browser is closed or you switch devices. The web app works from desktop and mobile browsers, so no computer or always-on server is needed.

The Antigravity `/swarm` command creates a coordinator, named workers, a verifier, and a shared board. Workers publish task briefs and reports to the board using `@mentions`; idle workers sleep without using tokens until another member mentions them. A monitor watches for a team that has gone quiet.

Official references:
- Remote Agents and mobile/web setup: https://antigravity.google/docs/remote-agents/
- Swarm coordination and shared message board: https://antigravity.google/docs/swarm/
- Custom subagents: https://antigravity.google/docs/subagents/
- Individual plan and quota overview: https://antigravity.google/pricing/

## Important free-tier facts

- The Antigravity Individual plan is listed at $0/month and includes Remote Agents, parallel background agents, subagents, and baseline agent quota refreshed weekly.
- `/swarm` is documented as available on all plans, including Remote Agents. Each worker consumes its own agent quota, so larger swarms exhaust the free allowance faster.
- The free model selection is narrower than paid plans. Current published Individual models are Gemini Helium and Gemini Hydrogen. Different workers can be asked to use different models only when those models are available in your model picker. Cross-vendor options such as Claude models are plan-dependent; do not assume a free account includes them.
- Scheduled cloud Automations are not included in the free Individual plan. Use `/swarm` when you start a task; do not promise unattended scheduled runs on the free plan.
- No provider offers unlimited high-quality AI usage for free. Expect rate limits, weekly quotas, and occasional pauses.

## Phone compatibility

This FitStep owner currently uses Android 11. The Antigravity native mobile app is documented for Android 14+, so it is not the right install path for this phone. Use Chrome (or another current mobile browser) and open:

https://antigravity.google.com

The Remote Agents web experience is documented for desktop and mobile browsers. Sign in with a personal Google account and work in the remote cloud project. The phone does not need to host Docker, a Git server, or an always-on computer.

## One-time setup

1. Open https://antigravity.google.com in Chrome on the phone and sign in with your personal Google account.
2. Create a **Remote** project and attach the private GitHub repository `alokkumar192008/FitStep-Android-v4` using GitHub OAuth.
3. Select the development branch `work/expand-v4-source`. Do not select `main`; the project ledger says `main` is protected and the development branch is where work belongs.
4. Confirm that `AGENTS.md` and the `.agents/agents/` role profiles are visible in the repository.
5. Set remote permissions to **Request Review**. Do not leave the default **Turbo / Always proceed** mode enabled for this project. Ask before sensitive actions, destructive commands, or changes outside the assigned scope.
6. Start the main conversation with the AI you want as leader. You may select `team-lead` as the primary custom agent or appoint another available model and tell it to be coordinator.
7. For independent parallel work, start with `/swarm`. The current conversation becomes the coordinator. Tell it the desired team size, named roles, deliverables, constraints, and verification expectations. The coordinator will brief workers and open the shared Swarm board.
8. Require all workers to checkpoint to `docs/agent-team/runs/<task-slug>/<agent-name>.md` and ask the coordinator for reassignment when their assigned work is complete.
9. Review changes in Antigravity's Review Changes panel. Push the task branch and open a pull request targeting `work/expand-v4-source`. Do not merge app work to `main`.

For Android build setup, use the repository's existing GitHub Actions workflows and the progress ledger. Do not guess Gradle commands or claim Android device acceptance without real evidence.

## How to give the leader a task

Use a single task prompt in the coordinator conversation. Example:

```text
/swarm
You are the leader. The goal is: [describe the task].

First read AGENTS.md, docs/PROJECT_PROGRESS.md, and docs/agent-team/ACTIVE.md.
I am appointing you as coordinator. Assign roles based on the repository's custom agents.
Split the work into independent tracks and name each worker. Give every worker explicit owned paths, dependencies, acceptance criteria, and a checkpoint path.
Workers must ask you before changing scope. If blocked, they must ask the upstream owner and you; the upstream owner must provide an unblock response or you must re-plan.
When a worker has no work, it must report and ask you for another task. Do not let workers silently stop or duplicate completed work.
Use a separate verifier. Research unknowns deeply and record primary sources.
Preserve all existing FitStep functionality, especially the Anatomy Atlas and all nutrition data/features.
Work only on branches based on work/expand-v4-source. Never push or merge to main.
Commit checkpoints after meaningful milestones. Resume from the exact checkpoint after interruption.
Do not report completion until all work and verification evidence is recorded.
```

## Team communication rules

- The coordinator is the single decision point for task scope, priorities, and assignment.
- Workers use the shared Swarm board and `@mentions`; the whole team should be able to see task handoffs and decisions.
- A dependent worker that cannot proceed must mention both its upstream owner and the coordinator. The upstream owner must supply the missing interface, decision, or bounded unblocking task.
- If the upstream owner does not know the answer, the coordinator must assign a research task, bring in another specialist, or change the dependency plan. A dependent worker must not invent a result.
- A finished worker must report evidence and ask the coordinator for more work; it must not select unrelated work independently.
- The coordinator asks the user when there is no suitable remaining work or a decision requires user authority.

## Durable notes and recovery

Every task has a task slug and a separate checkpoint for each agent under:

`docs/agent-team/runs/<task-slug>/<agent-name>.md`

Use `CHECKPOINT_TEMPLATE.md`. The coordinator updates:
- `ACTIVE.md` — current tasks, owners, status, dependencies, branches, and next action.
- `DECISIONS.md` — durable decisions and why they were made.

Before resuming after a disconnect, inspect the branch, working tree, HEAD, recent commits, Actions, progress ledger, active register, and the last checkpoint. Confirm which actions really completed, then do only the next unfinished step.

## Custom agent profiles

Antigravity discovers workspace custom agents stored in `.agents/agents/`. Profiles supplied here are:
- `team-lead` — coordinator and task router.
- `research-specialist` — read-only deep research and root-cause analysis.
- `implementation-specialist` — scoped coding and regression coverage.
- `verification-specialist` — independent read-only review and tests.
- `continuity-steward` — handoffs and interruption recovery.

The root `AGENTS.md` is the mandatory repository-wide contract. The custom role profiles reinforce specific responsibilities.
