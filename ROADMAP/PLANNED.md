# Planned work

## FIT-004 — GitHub enforcement activation — completed

The owner created active ruleset DOOM — Protect Main (ID 31064892) targeting the default branch. API evidence confirms one approval, Code Owner review, approval of the latest push, conversation resolution, required FitStep City validation, deletion prevention, force-push prevention and Admin PR-only bypass. The branches API now reports main protected. Owner screenshots showed the requested Dependabot and secret-protection switches enabled; the connected reader cannot access Administration security endpoints, so those switches are not described as API-verified. Non-destructive PR #24 was merged by the owner at 9cf5769f616e0b1296d208273640d15776eb6214 using the configured Admin PR-only bypass. Post-merge City validation run #53223522151 passed. No AI self-approval or independent human review is claimed. Administration security switches remain screenshot-supported, not API-verified.

## FIT-005 — Multi-agent coordination fire drill — completed

Final evidence closeout merged through PR #21 at f96532feb709ef6c3d2ffbb69f03ef2d9e672baf; issue #12 closed. The accepted ChatGPT Manager worker session is counted under the owner-approved FIT-005-only same-provider exception. The platform-generated Copilot branch/PR remains historical non-compliant evidence and is not accepted as the worker contribution.

## FIT-006 — First governed development workflow — completed

Issue #23. The first scoped delivery is the Home accessibility baseline: semantic named links for Hydration, Running and Sleep cards; visible keyboard focus; 44px minimum heights for compact buttons and shared form controls; static regression tests. Nutrition and Anatomy Atlas remain protected and untouched. Android PR must target work/expand-v4-source, not Android main. Android validation is correctly routed through better-apk.yml and android-instrumentation.yml for PRs targeting work/expand-v4-source. Exact-head build/JVM and preview APK run #53221522243, API 35 emulator run #53221522242, and layout run #53221522887 all passed. Owner merged Android PR #4 into work/expand-v4-source at 71f11df76b6955a6438c0530157f6c660bd21a74; Android main remained unchanged at 9544e555544b7562b557a9b0a875df9bf01b1e6d. Issue #23 will be closed after Parent closeout records merge.

## FIT-007 — Dependabot PR validation fix — completed

Merged via PR #15. The exemption requires both a configured dependabot/ head prefix and verified PR author dependabot[bot]; human/AI branches still require registry entries. Exact PR-head CI run #53203650055 passed 20/20 tests and 145/145 local links.

## Quality and maintenance backlog

- Complete app architecture, dependency and data-flow maps.
- Complete feature catalogue and feature-to-code/test traceability.
- Generate a CycloneDX SBOM from the Android Gradle build and release artifact.
- Reconcile cross-repository branch/build history and local-only unknowns.
- Add scheduled city-health reporting and drift repair workflows.
- Validate provider adapters as new AI tools are adopted.
- Complete the formal license and organization/team ownership decisions.
