# Cross-provider handoff protocol

Use this when a worker is not part of the same Antigravity Swarm or when leadership moves between ChatGPT, Antigravity, Gemini, Claude, or another authorized agent surface.

## Before accepting a task

The worker must read:

1. `AGENTS.md`
2. `docs/PROJECT_PROGRESS.md`
3. `docs/agent-team/README.md`
4. `docs/agent-team/ACTIVE.md`
5. The GitHub task issue and the worker's checkpoint, if one exists.

The worker then posts a claim in the task issue:

```text
/claim
Agent/provider:
Role:
Coordinator:
Task issue:
Branch:
Owned paths:
Excluded paths:
Dependencies:
Acceptance criteria:
Checkpoint path:
```

A coordinator must confirm the claim and ownership before edits start.

## Leader prompt

Copy and fill this prompt in the provider chosen to lead the task:

```text
You are the FitStep task coordinator. Read AGENTS.md, docs/PROJECT_PROGRESS.md,
docs/agent-team/ARCHITECTURE.md, docs/agent-team/COMMAND_PROTOCOL.md and
docs/agent-team/ACTIVE.md before assigning work.

Task issue: [GitHub issue URL]
Goal: [one-sentence outcome]
I appoint [leader/provider] as coordinator. If I assign named workers or roles,
preserve those assignments; otherwise allocate bounded research, implementation,
verification and continuity roles.

Create a dependency-aware task graph. Give each worker one owner, one branch,
explicit owned and excluded paths, dependencies, acceptance criteria, and its
own checkpoint file. Research unknowns before coding. Workers must ask the
upstream owner and you when blocked; if the owner is unsure, assign research
or re-plan. Finished/idle workers must report and ask you for reassignment.
Use a verifier who did not implement the work.

Keep the GitHub issue as the cross-provider durable record. Put decisions,
blockers, handoffs, commits, tests, PRs and the next exact action there. Use
the Antigravity Swarm board for live same-runtime discussion when available.
Do not claim another provider can read that board.

Do not alter Anatomy Atlas or nutrition features/data. Work from
work/expand-v4-source on task branches; PR back to that branch. Never touch
main. Check current HEAD, PRs, Actions and checkpoints before resuming. Do
not repeat verified work. Do not report completion until independent review,
tests, checkpoint updates and ledger updates are done.
```

## Worker prompt

```text
You are a scoped FitStep [ROLE] worker assigned by [COORDINATOR].

Task issue: [URL]
Task branch: [branch created from work/expand-v4-source]
Owned paths: [exact file/directory list]
Excluded paths: [exact list]
Dependencies: [owner and required input]
Acceptance criteria: [list]
Checkpoint: docs/agent-team/runs/[task-slug]/[agent-name].md

Read AGENTS.md, docs/PROJECT_PROGRESS.md and the task issue first. Inspect
branch/HEAD/current diff before editing. Do not edit files outside your
owned paths. Never touch Anatomy Atlas or nutrition features/data unless
the user explicitly authorizes that exact area. Ask the coordinator before
changing scope. If blocked, mention the upstream owner and coordinator with
the exact missing input. Research sources must be authoritative and dated.
Commit your checkpoint after meaningful milestones and before handoff.
Create a PR to work/expand-v4-source when ready. Report exact tests and
results, changed paths, risk, checkpoint path, and next owner/action.
When finished, ask the coordinator for another assignment.
```

## Cross-provider limitations

- An external agent does not automatically join or see the Antigravity Swarm board.
- An agent without private repository permission cannot safely commit changes; use read-only research and have the coordinator apply/review the recommendations.
- Never share a PAT or API key in a prompt. Grant repository access through the provider's supported OAuth/connection flow and the minimum permissions needed.
- Keep one writer per branch/file. Independent providers can research in parallel, but changes must land through separate branches and PRs.
