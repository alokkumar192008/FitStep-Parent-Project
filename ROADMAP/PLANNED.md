# Planned work

## FIT-004 — GitHub enforcement activation — blocked on owner action

Configure repository rulesets/branch protection, required status checks, code-owner review, secret scanning and push protection. The ChatGPT Codex Connector lacks Administration read/write, so the owner must apply these settings in GitHub and provide settings/test-PR evidence. No protections are claimed active.

## FIT-005 — Multi-agent coordination fire drill — in progress

Run one real, small, isolated change with ChatGPT as lead and at least one separately declared worker (GitHub Copilot cloud agent is intended). The lead setup has merged in PR #13; the distinct worker still needs to be assigned to issue #12 and must self-declare its actual identity and registered branch. The fire drill is not complete.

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
