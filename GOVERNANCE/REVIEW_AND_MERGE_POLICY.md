# Review and merge policy

All work enters integration through a PR. Direct pushes to main are prohibited by project law and must be technically blocked using GitHub rulesets/branch protection.

No contributor may approve their own work. An AI agent cannot approve its own work or impersonate a human reviewer. The accountable project owner is the trusted human reviewer and retains final review and merge authority for every PR, including governance, security, release-signing, legal/licensing, CODEOWNERS and CI-enforcement changes. The owner may use AI-assisted technical review as supporting evidence; no outside or additional human reviewer is required unless the owner explicitly sets that requirement.

GitHub may identify integration-mediated commits and PRs under the owner's account even when the owner delegated the technical work to an AI agent. In that case, the owner may personally inspect the complete diff and evidence, then record the decision by merging the PR. A separate GitHub "Approve" review is not required where GitHub treats the owner as the PR author and prevents self-approval. This owner sign-off is not an AI self-approval: the AI cannot make or record the owner's decision.

Changes affecting GOVERNANCE, security, release signing, legal/licensing, CODEOWNERS, CI enforcement, protected feature areas or original requirements require explicit project-owner review before merge.

Before merge:
- Task, contributor, branch and base SHA are registered.
- The PR template is complete and links source requirements.
- The diff is within approved scope and no unreviewed destructive change exists.
- Schemas, links, tests and branch registration checks pass.
- Relevant maps, registries, timeline and handover are updated.
- All review threads are resolved.
- The project owner's review decision is recorded through an approval where GitHub permits it, or by the owner merging after personally reviewing the PR when GitHub prevents self-approval.
- Build and release claims point to exact evidence.

CODEOWNERS is only a review-routing file. It does not enforce approvals until repository rulesets/branch protection require code-owner reviews and status checks. The owner must verify settings in GitHub.
