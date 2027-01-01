# Agent team active register

Last updated: 2026-12-28

This register tracks the hybrid team setup separately from application feature work. The application progress ledger remains `docs/PROJECT_PROGRESS.md`.

| Task | Coordinator | Worker(s) | Status | Dependency | Branch / PR | Checkpoint | Next action |
|---|---|---|---|---|---|---|---|
| Base role profiles and safety contract | ChatGPT setup coordinator | ChatGPT setup coordinator | DONE | None | PR #1 merged to `work/expand-v4-source` | `docs/agent-team/README.md`, `AGENTS.md` | Do not repeat; profiles are already present |
| Hybrid control-plane documentation and scope guard | ChatGPT coordinator | ChatGPT coordinator | NEEDS REVIEW | Independent Antigravity verifier not yet run | `agent-team/hybrid-control-plane` (PR pending) | `docs/agent-team/runs/hybrid-control-plane/chatgpt-coordinator.md` | PR #2 opened as draft; quality Actions run 52297640184 passed; request independent review |
| Connect live mobile runtime | User-appointed coordinator in Antigravity | Research, implementation, verifier and continuity roles | NOT STARTED | User must sign in and attach the private repository | `work/expand-v4-source` | Per-task checkpoint files | Open Antigravity web on the phone, attach the development branch, and start a small `/swarm` |

## Live task rules

- Keep one row for each meaningful task; never delete completed history.
- Update status/owner/dependency/branch/PR/checkpoint/next action whenever it changes.
- Each worker owns a separate detailed checkpoint under `runs/<task-slug>/`.
- Do not mark a row DONE until an independent verifier confirms the diff and required checks.
- Issues/PRs are the durable cross-provider record. Swarm board posts are the live same-runtime conversation.
- Slash-style commands in `COMMAND_PROTOCOL.md` are conventions only; there is no GitHub comment bot installed in this branch.
