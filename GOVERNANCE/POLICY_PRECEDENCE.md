# Policy precedence and conflict resolution

The project has one constitution and one master index. AI-specific adapters are pointers, not parallel rulebooks.

When two instructions conflict:
1. Preserve data and existing behavior.
2. Apply the highest-ranked authority in the Constitution.
3. Prefer an approved requirement/ADR over an informal message or stale summary.
4. Check dates, commit refs, branch heads, workflow runs and source-document authority.
5. Pause only the affected action, record the conflict and evidence, and ask the responsible human principal.
6. Do not resolve ambiguity by choosing the easiest implementation or silently reducing the requested scope.

A task may add stricter safeguards. It may not remove a non-negotiable capability without an explicit constitutional amendment approved by the project owner.
