# FitStep AI team

This repository contains a **hybrid, provider-neutral multi-agent workflow**. It combines a live multi-agent runtime with GitHub as the durable task, code, review, and recovery system.

## The team architecture

- **Live execution:** Google Antigravity Remote Agents with `/swarm` is the recommended team runtime. It provides a named coordinator, parallel workers, a verifier, a monitor, and a shared @mention board.
- **Provider switching:** ChatGPT, Gemini, Claude, or another authorized agent can lead or take a bounded worker role. Agents outside Antigravity cannot see its Swarm board; use the task's GitHub issue, branch, PR, and checkpoint as the cross-provider bridge.
- **Durable source of truth:** GitHub stores issue discussions, branches, commits, PR reviews, agent checkpoints, and the app progress ledger.
- **Scope control:** Root `AGENTS.md` protects existing product features. Anatomy Atlas and all nutrition content/data/calculations remain out of scope for this system setup.

Read `ARCHITECTURE.md`, `COMMAND_PROTOCOL.md`, and `PROVIDER_HANDOFF.md` before starting a team task.

## Phone setup

This project owner uses Android 11. Use the browser path:

1. Open Chrome and go to https://antigravity.google.
2. Sign in with a personal Google account.
3. Create/open a Remote project and connect `alokkumar192008/FitStep-Android-v4` using the provider's GitHub OAuth flow.
4. Select `work/expand-v4-source`, not `main`.
5. Confirm that `AGENTS.md` and `.agents/agents/` are present.
6. Start with the coordinator prompt in `PROVIDER_HANDOFF.md`, or run `/swarm` in Antigravity when you want parallel named workers.

The Antigravity native mobile app currently requires Android 14+. For Android 11, use the mobile browser; do not waste time trying to install the native app.

## What is available on the free plan

As checked against Google's current official pages on 2026-12-28:

- Antigravity Individual is listed at **$0/month** and includes Remote Agents, parallel agents/subagents, and a baseline agent quota refreshed weekly.
- `/swarm` is available on all plans (preview). Each active worker consumes quota; idle workers wait without using tokens.
- The currently listed free models are Gemini Helium and Gemini Hydrogen. A worker can use a different model only when it is available in the account's model picker.
- `/teamwork` and deeper paid orchestration features are not part of the free baseline. Do not assume free accounts include Claude or other third-party models.
- The free tier is quota-limited, not unlimited. Use a small team and reserve the strongest available model for coordination or verification.

Sources: https://antigravity.google/pricing/ ; https://antigravity.google/docs/swarm/ ; https://antigravity.google/docs/mobile/overview/

## Other AI providers

The design is provider-neutral, but a ChatGPT/Claude/Gemini web subscription does not automatically become an API credential:

- OpenAI states ChatGPT and API billing are separate: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
- Anthropic currently states the Claude API has no free tier: https://platform.claude.com/docs/en/about-claude/pricing

Use the providers' own web/agent surfaces when available, and have each worker communicate through the same GitHub task issue and its own branch/PR. Do not add API keys or paid API automation unless the repository owner explicitly approves the provider, budget, and secret setup.

## GitHub operating flow

1. Create one GitHub issue per task. Prefix the title with `[Agent Task]`. Put the goal, acceptance criteria, allowed/excluded paths, coordinator, workers, dependencies, and verification plan in the issue body.
2. Appoint the leader and workers in the issue. If no leader is named, the primary agent becomes coordinator. Use `COMMAND_PROTOCOL.md` for claim, status, blocker, handoff and checkpoint conventions.
3. Create a separate task branch from `work/expand-v4-source` for each implementation owner. Do not use a task branch based on `main`.
4. Workers post blockers, decisions, handoffs, commits and evidence in the issue thread. Swarm members also use the live Swarm board. Cross-provider workers must use the GitHub issue because they cannot see the Swarm board.
5. Each worker commits its own checkpoint under `docs/agent-team/runs/<task-slug>/<agent-name>.md`.
6. Open a PR to `work/expand-v4-source`. A different agent verifies the integrated diff and tests. Keep `main` untouched.
7. Update `docs/PROJECT_PROGRESS.md` only for verified application milestones. Update `ACTIVE.md` and `DECISIONS.md` for team coordination.
8. When a worker finishes, it asks the coordinator for another assignment. When no useful task remains, the coordinator asks the user.

## Branches and safety

- Development branch: `work/expand-v4-source`.
- Protected branch: `main` — do not push or merge to it.
- Pull requests from task branches target `work/expand-v4-source`.
- No AI provider is allowed to change Anatomy Atlas or nutrition areas without explicit user authorization for that exact change.
- Never include secrets, API keys, user health data, or private account data in task issues, comments, checkpoints or prompts.

## Durable team records

- `ACTIVE.md` — current team tasks, owners, blockers, branches, PRs, checkpoints, and next actions.
- `DECISIONS.md` — architectural and coordination decisions.
- `CHECKPOINT_TEMPLATE.md` — required per-worker recovery format.
- `runs/<task-slug>/<agent-name>.md` — one detailed checkpoint per worker.

Before resuming, read the app progress ledger, team active register, your checkpoint, recent commits, PRs, Actions, and the current branch/diff. Verify each claimed completion and resume from the first unfinished action.

## Current limitations (do not overclaim)

- This ChatGPT session has GitHub repository access but no Antigravity plugin or control channel. It cannot start, inspect, or message an Antigravity Swarm directly.
- A third-party provider is not automatically wired into the Swarm board. GitHub issues/PRs/checkpoints are the durable bridge.
- This development-branch setup does not install issue forms or issue/comment automation into the repository's default branch. GitHub only activates those repository-wide surfaces when their files are on `main`; project policy keeps `main` untouched. Use ordinary issue creation/comments for now.
- The added lightweight Actions validator checks the team configuration's allowed paths and required safety/checkpoint documents. It is not an autonomous AI scheduler and does not run model APIs.
- No unlimited free AI/compute service exists in this design.
