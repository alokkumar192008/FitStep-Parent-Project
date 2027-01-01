# Hybrid agent-team architecture

## Purpose

FitStep uses a **hybrid, provider-neutral team**. The system must remain usable from a phone, keep durable recovery records in GitHub, and avoid making a paid API the single point of failure.

## Two cooperating planes

### 1. Execution plane — Antigravity Swarm

Use Google Antigravity Remote Agents and `/swarm` as the primary live multi-agent runtime when available.

- The coordinator creates named research, implementation, verification, and continuity workers.
- Swarm workers share one visible board. Assignments, questions, blocker reports, handoffs, and verification reports are posted there.
- A verifier reviews implementation work; a monitor calls out a silent/stalled team.
- Idle workers wait on the board. Keep the swarm small because every active worker consumes agent quota.
- The free Individual plan includes `/swarm` and Remote Agents, but has a baseline weekly quota. It is not unlimited.
- Workers use a different model only when that model is actually available in the account's model picker. Do not assume cross-vendor models are included in the free plan.

Official details: https://antigravity.google/docs/swarm/ and https://antigravity.google/pricing/

### 2. Control plane — GitHub

GitHub is the durable cross-provider record and source of truth:

- **Issue thread:** task brief, assignment, status, questions, blockers, user decisions, and cross-provider handoffs.
- **Task branch:** isolated work, created from `work/expand-v4-source`.
- **Pull request:** reviewable implementation and independent verification evidence; target `work/expand-v4-source`.
- **Checkpoint files:** per-agent exact resume point under `docs/agent-team/runs/<task-slug>/<agent-name>.md`.
- **Project ledger:** `docs/PROJECT_PROGRESS.md` remains the application implementation ledger. `docs/agent-team/ACTIVE.md` and `DECISIONS.md` track coordination.

A provider that cannot see the Antigravity Swarm board must communicate through the GitHub task issue and its own branch/PR. The coordinator mirrors only consequential board decisions into GitHub. A GitHub issue is the cross-provider bridge; it does not magically join an external model to the Swarm board.

## Provider switching

The leader is appointed per task, not permanently tied to one vendor.

- Antigravity can be the live coordinator and spawn a Swarm.
- ChatGPT can be the coordinator/reviewer when the GitHub connector is available; it can inspect and modify repository files through that connector, but it cannot launch or control an Antigravity Swarm from this chat.
- A Claude, Gemini, or other agent can take a bounded research or implementation role if it has legitimate access to the same private repository. It must follow the same root `AGENTS.md`, issue brief, branch, and checkpoint rules.
- Use separate branches for independent writers. Never have two agents concurrently edit the same branch or file. Research-only workers may run in parallel.
- When an agent is blocked, it must mention the upstream owner and coordinator in the shared channel and state the exact input needed. If the upstream owner cannot answer, the coordinator assigns bounded research or replans.

## Phone-first operation

For this FitStep owner's Android 11 phone, use the Antigravity web experience in the mobile browser: https://antigravity.google. The current Antigravity Mobile native app requires Android 14+; do not rely on installing it on Android 11. GitHub issue threads, branch pages, PRs, and checkpoint Markdown are also usable in the mobile GitHub app or browser.

## Free-tier and cost rules

- Antigravity Individual is listed at $0/month and includes a baseline weekly agent quota. Start with a small Swarm (coordinator, one or two workers, verifier) and expand only when the tasks are genuinely independent.
- The free Antigravity model set is narrower than paid plans. A request for Claude or another vendor does not make that model available on the free tier.
- ChatGPT subscriptions and OpenAI API billing are separate. Claude's API currently has no free tier. Do not add API calls or paid secrets without explicit user approval.
- GitHub Free includes a limited monthly Actions compute allowance and 500 MB of Actions artifact storage. Use Actions for short, deterministic validation—not as an unlimited AI-agent host. Check current usage in GitHub Billing before adding heavier jobs.
- No part of this design promises unlimited AI, unlimited free compute, or unattended background work beyond the hosting provider's current quota.

References:
- Antigravity Swarm: https://antigravity.google/docs/swarm/
- Antigravity Remote Agents: https://antigravity.google/docs/remote-agents/
- Antigravity Mobile requirements: https://antigravity.google/docs/mobile/overview/
- Antigravity pricing: https://antigravity.google/pricing/
- ChatGPT/API billing separation: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
- Claude API pricing/free-tier status: https://platform.claude.com/docs/en/about-claude/pricing
- GitHub Actions included usage: https://docs.github.com/en/billing/reference/product-usage-included

## Security boundary

- Never put API keys, Personal Access Tokens, passwords, signing keys, or private user data in issue bodies, comments, checkpoints, commits, or prompts.
- Do not paste private repository source into a third-party agent unless the user has deliberately connected/authorized that provider.
- Treat Anatomy Atlas files, models, viewer, dictionaries, fullscreen behavior, offline assets, related tests, and all nutrition catalogues/data/calculations as protected. This system setup must not edit them.
- All repository changes must be branch-based. The protected `main` branch remains untouched; PRs for development target `work/expand-v4-source`.

## Activation boundary

This implementation is being prepared on the development branch. GitHub only displays issue forms and runs repository-level `issues`/`issue_comment` Actions workflows when those files exist on the repository's default branch. The repository default branch is `main`, and project rules prohibit changing it without a separately approved activation plan. Therefore this branch provides the collaboration protocol and validation guard, but does **not** claim that an issue bot or issue-form automation is already active. Use ordinary GitHub issues/comments manually until a separate default-branch activation is approved.
