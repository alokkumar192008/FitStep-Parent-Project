# ADR-0003: Self-declared agent labels with a human accountability principal

- Status: Proposed
- Date: 2027-01-01
- Task: FIT-001

## Context
Different AI providers cannot be assumed to expose a common verifiable identity. A declared name such as ChatGPT, Claude, Gemini or DeepSeek is useful for human-readable traceability but is not proof of which model generated a change.

## Proposed decision
Record a stable project Agent ID, declared name/provider/model, self-declared identity status, accountable human/organizational principal, execution channel and actual GitHub actor separately. Store commit signature/verification evidence separately. No agent acts without a responsible principal; no agent approves its own PR.

## Alternatives
Trust the agent name alone; identify work only by GitHub account; prohibit external AI agents.

## Consequences
Agent records are useful and honest without overstating identity guarantees. GitHub authentication, permissions, review and signed commits remain separate controls.

## Approval
Requires human owner approval before status becomes accepted.
