# Repository map and system boundaries

## Repositories

| System | Repository | Visibility | Role |
|---|---|---|---|
| FitStep Parent Project | alokkumar192008/FitStep-Parent-Project | Public | Governance/control plane; canonical home for rules, maps, registries, original-source catalogue and cross-repository evidence |
| FitStep Android app | alokkumar192008/FitStep-Android-v4 | Private | Android source, app tests, original private specification/archive, model assets and APK workflows |

## Boundary law

The Parent Project owns governance, master maps, structured cross-project registries, original-document catalogues, coordination and release records. The Android repository owns Android source code, app-specific tests and build workflows. The Parent Project links to exact source commits and workflow/artifact records; it does not become a second source-code home.

Cross-repository tasks must state which repository owns each file and which commit is authoritative. Do not create a cross-repository PR or copy application source unless a reviewed ADR authorizes it. Private APKs, source ZIPs and original PDF bytes remain in the private Android repository / Actions artifacts.

## Current refs — live API observation 2027-01-02

### Parent Project (public)

- Default branch: main at 5747b7cc9dc8b0bd3f0672a96164dad208cd9841 (FIT-008 PR has not been merged).
- Main protection: active ruleset DOOM — Protect Main (ID 31064892); branch API reports protected=true. Rules require PR, one approval, Code Owner review, approval of latest push, conversation resolution, City validation and block deletion/force-push; Admin bypass is PR-only.
- Live branches: 21 refs. This includes 16 accountable branches and five Dependabot branches. All 16 accountable refs are represented by Parent registry entries in FIT-008; five Dependabot branches are exempt from the manual contributor registry.
- FIT-008 Parent task branch: ai/chatgpt/FIT-008-city-completion, created from the main SHA above. It carries the new task/branch registry, status, CI and health corrections and targets main.
- Parent PRs #2, #4, #6, #13, #15, #16, #17, #18, #19, #20, #21, #24, #25 and #26 are closed/merged. PR #17 is preserved as a historical non-compliant Copilot attempt, not a valid cross-provider contribution.
- Open Parent dependency PRs: #7 upload-artifact v7, #8 setup-python v7, #9 checkout v7, #10 PyYAML 6.0.5 and #11 jsonschema 4.26.0. Their patches are isolated to GitHub Actions action refs or pinned Python dependencies. Their current validation attempts fail because the PR author/head context is not passed into the initial audit step; FIT-008 corrects workflow env wiring. The owner should merge FIT-008 before expecting those PRs to rerun against corrected workflow code.

### Android application (private)

- Default branch main: 9544e555544b7562b557a9b0a875df9bf01b1e6d; not modified by FIT-008.
- Development branch work/expand-v4-source: a05353a6baeae36bbe9ba0ffd66a1bebd2dcc627 at the start of FIT-008; this is the approved integration base and target.
- Android task branch ai/chatgpt/FIT-008-android-audit was created from that exact development SHA; it contains SBOM tooling and current architecture/onboarding documentation.
- Android branch API currently reports protected=false for all nine refs, including main and work/expand-v4-source. Parent ruleset does not protect Android. This is a separate owner-side governance decision.
- Android PRs #1, #2, #3 and #4 are closed/merged into work/expand-v4-source. No open Android PRs were observed.
- Remaining refs include agent-team/bootstrap, agent-team/hybrid-control-plane, ai/chatgpt/FIT-003-spec-review, ai/chatgpt/FIT-006-home-accessibility, chore/clean-repository-versioning and feature/fitstep-preview-ui-fix. The standalone feature branch has no verified task/PR attribution and must be preserved pending owner attribution.

### Historical integration facts

- FIT-001 PR #2 merged at c39625cd05572109d7a048cd31c970ea39a5ce74; FIT-002 PR #4 at dba313647ad26b9677de5e1ef1889708a29d32e4; FIT-003 PR #6 was integrated into FIT-002 and carried through PR #4.
- FIT-004 PR #24 merged at 9cf5769f616e0b1296d208273640d15776eb6214; closeout PR #25 at 777a114e52d876149b3b015bb9578ec0f185ecd5; Parent issue #22 is closed.
- FIT-005 final closeout PR #21 merged at f96532feb709ef6c3d2ffbb69f03ef2d9e672baf; issue #12 is closed. Same-provider exception was limited to the owner-approved FIT-005 worker.
- FIT-006 Android PR #4 merged at 71f11df76b6955a6438c0530157f6c660bd21a74; Parent closeout PR #26 merged at 5747b7cc9dc8b0bd3f0672a96164dad208cd9841; issue #23 closed.
- FIT-007 implementation PR #15 merged at d5400597c1b6fd0b5dc996c04952d105e75b8a71; closeout PR #16 merged; issue #14 closed.

## Repository maps and audit

- The exact Android branch/PR inventory, source history, PDF provenance, protected-feature file paths, preserved tree identities, CI/build evidence and remaining product gates live in [Android repository audit](../REPORTS/ANDROID_REPOSITORY_AUDIT.md).
- The current audit task and continuation instructions live in [FIT-003 handover](../DEVELOPMENT/HANDOVERS/FIT-003.md).
- The Parent branch registry tracks Parent-repository branches only. Do not add Android branch names to `REGISTRY/BRANCHES.yml`; they belong in the cross-repository audit and repository map.
