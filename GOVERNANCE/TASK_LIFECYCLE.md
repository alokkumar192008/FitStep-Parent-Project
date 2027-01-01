# Task lifecycle and identifiers

Task IDs use FIT-### with three or more digits and are allocated centrally in REGISTRY/TASKS.yml. IDs are never reused, even when a task is cancelled. For a future product family, the owner may approve a new prefix through an ADR.

Every task contains a title, objective, requesting principal, accountable human principal, declared agent/person, repository, status, scope, non-goals, dependencies, relevant features, controlling requirements, acceptance criteria, branch IDs, PR/issue links, verification evidence, and handover.

Lifecycle: proposed → accepted → planned → in_progress → blocked or in_review → done. Cancelled and superseded tasks remain in history with a reason. A GitHub issue is the discussion/work queue view; TASKS.yml is the structured project register. Link them and reconcile periodically.

A task is done only when its acceptance criteria are evidenced, required reviews are complete, registries/maps/changelog are updated, generated artifacts are recorded, and a handover explains the resulting state.
