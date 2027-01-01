# Review and merge policy

All work enters integration through a PR. Direct pushes to main are prohibited by project law and must be technically blocked using GitHub rulesets/branch protection.

No agent or human approves their own PR. The author may respond to feedback but cannot count their own approval as independent review. Changes affecting GOVERNANCE, security, release signing, legal/licensing, CODEOWNERS, CI enforcement, protected feature areas or original requirements require a human reviewer.

Before merge:
- Task, contributor, branch and base SHA are registered.
- The PR template is complete and links source requirements.
- The diff is within approved scope and no unreviewed destructive change exists.
- Schemas, links, tests and branch registration checks pass.
- Relevant maps, registries, timeline and handover are updated.
- All review threads are resolved and required independent approvals are present.
- Build and release claims point to exact evidence.

CODEOWNERS is only a review-routing file. It does not enforce approvals until repository rulesets/branch protection require code-owner reviews and status checks. The owner must verify settings in GitHub.
