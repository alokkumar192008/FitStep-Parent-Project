# Review and merge policy

All work enters integration through a PR. Direct pushes to main are prohibited by project law and must be technically blocked using GitHub rulesets/branch protection.

No contributor may approve their own PR. An AI agent cannot approve its own work or provide the human approval required for sensitive changes. The accountable project owner is the trusted human reviewer and may review and approve any PR, including governance, security, release-signing, legal/licensing, CODEOWNERS and CI-enforcement changes. The owner may use AI-assisted technical review and retains the final approval and merge decision; no outside or additional independent human reviewer is required unless the owner explicitly sets that requirement. A contributor other than the owner must not treat their own approval as independent review.

Changes affecting GOVERNANCE, security, release signing, legal/licensing, CODEOWNERS, CI enforcement, protected feature areas or original requirements require project-owner review and approval. The contributing agent must not approve or merge its own PR.

Before merge:
- Task, contributor, branch and base SHA are registered.
- The PR template is complete and links source requirements.
- The diff is within approved scope and no unreviewed destructive change exists.
- Schemas, links, tests and branch registration checks pass.
- Relevant maps, registries, timeline and handover are updated.
- All review threads are resolved and required approvals are present from the project owner where owner review is required.
- Build and release claims point to exact evidence.

CODEOWNERS is only a review-routing file. It does not enforce approvals until repository rulesets/branch protection require code-owner reviews and status checks. The owner must verify settings in GitHub.
