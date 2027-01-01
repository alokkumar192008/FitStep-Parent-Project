# Sub-branch and dependency rules

A sub-branch is a separately registered unit of work that depends on or decomposes a parent task. It is not an excuse to hide work from the parent.

Every child branch must identify parent_task_id and parent_branch_id, explain why it cannot be completed safely in the parent branch, list the exact files/interfaces it owns, state its merge destination, and identify the parent agent/human principal.

Before creation:
- Inspect the parent branch and its dependency graph.
- Confirm the parent owner/lead has accepted the split.
- Allocate a child task ID and branch ID.
- Record prerequisites, expected outputs, contract/interface changes and integration owner.
- Decide whether the child branch should be based on the parent branch or the common integration base. Record the exact base SHA and why.

During work:
- Do not duplicate changes already made by the parent.
- Keep the child scope narrow and independently testable.
- Report upstream changes that may affect the child.
- Never merge a child into main directly. Integrate it into its declared parent or destination through review.

The parent task is not complete until every child is merged, explicitly cancelled, or handed over with an owner and next action. Dependency cycles must be rejected and escalated.
