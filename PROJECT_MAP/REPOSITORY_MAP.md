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

- Default branch: main at `9afbba7b7f32a2b66cb8059cc407878503e0f210`; FIT-008 Parent PR #28 is merged.
- Main protection: active ruleset DOOM — Protect Main (ID 31064892); branch API reports protected=true. Rules require PR, one approval, Code Owner review, approval of latest push, conversation resolution, City validation and block deletion/force-push; Admin bypass is PR-only.
- Live branches: 22 refs at this observation, comprising 17 accountable/task branches and five Dependabot automation branches. Exact-head City validation on follow-up PR #29 confirmed 17/17 accountable refs registered, five automation refs classified, and no stale or unregistered refs.
- FIT-008 Parent task branch `ai/chatgpt/FIT-008-city-completion` was merged by the owner in PR #28 at `9afbba7b7f32a2b66cb8059cc407878503e0f210`. A follow-up branch `ai/chatgpt/FIT-008-post-merge-reconciliation` records the post-merge state.
- Parent PRs #2, #4, #6, #13, #15, #16, #17, #18, #19, #20, #21, #24, #25 and #26 are closed/merged. PR #17 is preserved as a historical non-compliant Copilot attempt, not a valid cross-provider contribution.
- Open Parent dependency PRs: #7 upload-artifact v7, #8 setup-python v7, #9 checkout v7, #10 PyYAML 6.0.5 and #11 jsonschema 4.26.0. All five have been rebased onto current Parent `main` and passed their own exact-head City validation; their downloaded audit artifacts and archive digests were inspected. The PRs remain unmerged and require owner review/approval.

### Android application (private)

- Default branch main: 9544e555544b7562b557a9b0a875df9bf01b1e6d; not modified by FIT-008.
- Development branch `work/expand-v4-source`: `474e58f5fdd738c5438bc00f44175773677f2d69`; owner merged Android PR #5 here only.
- Android task branch ai/chatgpt/FIT-008-android-audit was created from that exact development SHA; it contains SBOM tooling and current architecture/onboarding documentation.
- Android branch API currently reports `protected=false` for all 10 refs, including `main` and `work/expand-v4-source`. Parent ruleset does not protect Android. This is a separate owner-side governance decision.
- Android PRs #1–#5 are merged into `work/expand-v4-source`; PR #6 is closed unmerged as superseded by #5. No open Android PRs were observed. Android `main` remains `9544e555544b7562b557a9b0a875df9bf01b1e6d`.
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


## FIT-008 post-merge observation — 2027-01-02 (UTC)

- Parent PR #28 is merged at `9afbba7b7f32a2b66cb8059cc407878503e0f210`; Parent main push City validation #53278781982 passed.
- Android PR #5 is merged at `474e58f5fdd738c5438bc00f44175773677f2d69` into `work/expand-v4-source`. The post-merge preview build #53278826494 passed on that exact commit and produced inspected APK/SBOM/provenance files. Android merge-commit instrumentation #53278826607 passed all 15 API 35 tests. Android main remains unchanged.
- Parent PRs #7–#11 are the remaining open dependency updates. All five refreshed exact-head City validation runs passed; none is auto-approved or merged.
- FitStep City FIT-008 remains in progress because device, legal, security, signing, branch-protection, backend/privacy and genuine external-provider acceptance tasks remain open.


## Final post-merge reconciliation check — 2027-01-02

Parent PR #29 final head `488354266ac8f7c25aa0685b0be82479be5393eb` passed exact-head City validation [#53280203018](https://github.com/alokkumar192008/FitStep-Parent-Project/actions/runs/53280203018). Its report artifact #18459170516 matched GitHub's SHA-256 metadata. The audit validated all six registries, six build records, 159/159 local links, 17/17 accountable Parent refs, five Dependabot automation refs, 45/45 Library snapshot hashes and 24/24 external asset digests with zero errors.
