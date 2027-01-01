# Multi-agent coordination and integration policy

The project is provider-neutral. A human principal may appoint a lead agent and delegate work to other agents. The lead coordinates task decomposition, dependency order, integration, test strategy and handovers. The human retains approval authority.

Each delegated worker receives a task ID, scope, repository, base ref/SHA, branch or read-only role, accountable principal, interfaces, dependencies, protected areas, expected evidence and handover destination. No agent may invent another agent's output or identity.

Before parallel work, partition files/interfaces or use independent branches. Shared-file edits need explicit ownership and integration order. The lead inspects all diffs and reruns the combined test plan. Conflicting outputs are preserved for review, not overwritten.

Provider adapters (AGENTS.md, CLAUDE.md, GEMINI.md, Copilot instructions and future adapters) point to the same canonical laws. No adapter may create a competing constitution.
