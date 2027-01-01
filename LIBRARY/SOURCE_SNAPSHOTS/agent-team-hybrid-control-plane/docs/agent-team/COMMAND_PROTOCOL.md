# Shared task command protocol

These are **human/agent conventions**, not GitHub slash-command bots. They work as plain comments in the task's GitHub issue and as structured posts on the Antigravity Swarm board. This repository does not currently parse them automatically.

Use the GitHub issue for cross-provider history. Use Antigravity's shared board for live Swarm discussion. Mirror important decisions and handoffs to the issue.

## Commands

```text
/claim
Agent/provider, role, coordinator, branch, owned paths, dependencies, checkpoint.

/status queued
No worker has accepted the task yet.

/status working
A named worker has accepted the task and is actively working.

/status blocked
State the dependency and identify the upstream owner. Use /block for details.

/status review
Implementation is ready for independent verification; include commit/PR and test results.

/status done
The assigned work is complete. Include final commit/PR, verifier, tests, risks and checkpoint.

/block @upstream-owner
Exact input needed:
Why this blocks the task:
What has already been tried:
Coordinator: @coordinator

/unblock
What changed:
Who supplied the missing input:
How work can resume:

/handoff @next-owner
Completed:
Remaining:
Files/branch:
Risks:
Next exact action:

/checkpoint
Completed step:
Current branch and HEAD:
Working-tree state:
Tests and evidence:
Next exact action:
```

## Protocol rules

1. The coordinator acknowledges each claim and owns the assignment table.
2. One worker owns each implementation path. Avoid two writers in the same file/branch.
3. A blocker must mention both the upstream owner and coordinator. The upstream owner must respond with the missing input, a decision, or a bounded research task.
4. If the upstream owner does not know, the coordinator assigns a research specialist or replans; nobody invents an interface.
5. Each worker updates its own checkpoint at start, meaningful milestones, before stopping, and at handoff.
6. A finished worker asks the coordinator for more work; it does not start unrelated work.
7. The coordinator marks a task done only after independent verification, required tests, a reviewable PR, and ledger/checkpoint updates.
8. Do not mark the entire project done merely because one worker's task is done. The coordinator asks the user for the next priority when the queue is empty.

## GitHub status labels

Labels such as `agent:queued`, `agent:working`, `agent:blocked`, `agent:review`, and `agent:done` can be added manually by a repository maintainer when useful. The slash conventions above do not create labels or trigger Actions. A status remains visible in the issue timeline even when labels are unavailable.
