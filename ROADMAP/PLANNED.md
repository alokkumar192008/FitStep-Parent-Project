# Planned work

## FIT-004 — GitHub enforcement activation — blocked on owner action

Configure repository rulesets/branch protection, required status checks, code-owner review, secret scanning and push protection. The ChatGPT Codex Connector lacks Administration read/write, so the owner must apply these settings in GitHub and provide settings/test-PR evidence. No protections are claimed active.

## FIT-005 — Multi-agent coordination fire drill — in progress

Run one real, small, isolated change with ChatGPT as lead and at least one separately declared worker. The lead setup merged in PR #13. Copilot PR #17 is preserved as historical evidence but rejected for task acceptance because its platform-generated `copilot/` branch violates the mandatory `ai/<agent-short-name>/FIT-005-<purpose>` convention. A different execution path/provider must create and register a compliant branch before implementation. No exception is permitted. Branch-name enforcement is in PR #18; previous exact-head CI #53207501114 passed 28/28 tests, 150/150 links, six schemas and 100% accountable branch coverage; exact-head run #53209892700 passed on `80e6d1a2f4cdea78e1c0bd9c759509ab0c7d2020`; subsequent independent review found an integration-branch bypass, now corrected in this PR with regression tests. A fresh exact-head CI run is required. Because PR #18 changes governance/CI enforcement, it needs the accountable project owner's explicit review. If GitHub attributes the integration-mediated PR to the owner and blocks a formal self-approval, the owner records sign-off by personally reviewing and merging; no outside reviewer is required.

## FIT-006 — First governed development workflow — planned

After FIT-005, execute a real FitStep Android task through intake, requirement mapping, branch registration, isolated implementation, tests/build, independent review, integration, version/build records and handover. Preserve Anatomy Atlas and Nutrition unless explicitly authorized.

## FIT-007 — Dependabot PR validation fix — completed

Merged via PR #15. The exemption requires both a configured `dependabot/` head prefix and verified PR author `dependabot[bot]`; human/AI branches still require registry entries. Exact PR-head CI run #53203650055 passed 20/20 tests and 145/145 local links.

## Quality and maintenance backlog

- Complete app architecture, dependency and data-flow maps.
- Complete feature catalogue and feature-to-code/test traceability.
- Generate a CycloneDX SBOM from the Android Gradle build and release artifact.
- Reconcile cross-repository branch/build history and local-only unknowns.
- Add scheduled city-health reporting and drift repair workflows.
- Validate provider adapters as new AI tools are adopted.
- Complete the formal license and organization/team ownership decisions.
