# Planned work

## FIT-004 — GitHub enforcement activation — blocked on owner action

Configure repository rulesets/branch protection, required status checks, code-owner review, secret scanning and push protection. The ChatGPT Codex Connector lacks Administration read/write, so the owner must apply these settings in GitHub and provide settings/test-PR evidence. No protections are claimed active.

## FIT-005 — Multi-agent coordination fire drill — in progress

Run one real, small, isolated change with ChatGPT as lead and at least one separately declared worker (GitHub Copilot cloud agent is intended). Trace identity declaration, task and branch registration, scope isolation, PR, CI, independent review, handover and integration. Never claim an unconnected agent was controlled or simulate a second identity.

## FIT-006 — First governed development workflow — planned

After FIT-005, execute a real FitStep Android task through intake, requirement mapping, branch registration, isolated implementation, tests/build, independent review, integration, version/build records and handover. Preserve Anatomy Atlas and Nutrition unless explicitly authorized.

## Quality and maintenance backlog

- Repair Dependabot PR-head validation: automated `dependabot/` PR heads should bypass manual branch registry validation; human/AI task branches remain registered.
- Complete app architecture, dependency and data-flow maps.
- Complete feature catalogue and feature-to-code/test traceability.
- Generate a CycloneDX SBOM from the Android Gradle build and release artifact.
- Reconcile cross-repository branch/build history and local-only unknowns.
- Add scheduled city-health reporting and drift repair workflows.
- Validate provider adapters as new AI tools are adopted.
- Complete the formal license and organization/team ownership decisions.
