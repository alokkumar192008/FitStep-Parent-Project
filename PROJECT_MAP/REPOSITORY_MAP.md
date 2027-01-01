# Repository map and system boundaries

## Repositories

| System | Repository | Visibility | Role |
|---|---|---|---|
| FitStep Parent Project | alokkumar192008/FitStep-Parent-Project | Public | Governance/control plane; canonical home for rules, maps, registries, original-source catalogue and cross-repository evidence |
| FitStep Android app | alokkumar192008/FitStep-Android-v4 | Private | Android source, app tests, original private specification/archive, model assets and APK workflows |

## Boundary law

The Parent Project owns governance, master maps, structured cross-project registries, original-document catalogues, coordination and release records. The Android repository owns Android source code, app-specific tests and build workflows. The Parent Project links to exact source commits and workflow/artifact records; it does not become a second source-code home.

Cross-repository tasks must state which repository owns each file and which commit is authoritative. Do not create a cross-repository PR or copy application source unless a reviewed ADR authorizes it. Private APKs, source ZIPs and original PDF bytes remain in the private Android repository / Actions artifacts.

## Current refs — observed 2027-01-02

- Parent Project default branch at FIT-005 closeout PR #21 base: `main` at `ed07aa0ddda727611b9e0583dc8691cd9100890a`; PRs #2, #4, #6, #13, #15, #16, #17, #18, #19 and #20 are merged. PR #17's Copilot branch is preserved as abandoned/non-compliant and is not accepted for FIT-005.
- Historical Parent task refs: FIT-001 `ai/chatgpt/FIT-001-city-foundation` at `82ef0f0a51b09c18d97e4f43b69113c6b59097e6`; FIT-002 `ai/chatgpt/FIT-002-library-preservation` at `079475819050ba98494793abec95ba541763d179`; FIT-003 `ai/chatgpt/FIT-003-android-audit` at `8c58b0e8e7caa6d3fc541f1180d0a826422c5d44`.
- FIT-005 lead branch `ai/chatgpt/FIT-005-multiai-fire-drill` was integrated through PR #13. Copilot PR #17 merged at `6234baa56c3c4178bcceb57882aa458d475dd1f4`, but branch `copilot/fit-005-multi-agent-coordination-fire-drill` is marked abandoned/non-compliant and does not satisfy FIT-005. Corrective PR #18 on `ai/chatgpt/FIT-005-branch-compliance` merged into main at `746343fa5a9575ed194e2c59589f39ddda9df530`, fixing the integration-branch exemption bypass. Exact PR-head CI [#53210981658](https://github.com/alokkumar192008/FitStep-Parent-Project/actions/runs/53210981658) passed on head `0f9b20b3d9d6bef89b2718584c0d9ace23573bf6`; merge-commit push CI [#53211208320](https://github.com/alokkumar192008/FitStep-Parent-Project/actions/runs/53211208320) passed. Registry status is `merged`; PR #18's original base remains `6234baa56c3c4178bcceb57882aa458d475dd1f4`.
- FIT-005 accepted worker: `AI-CHATGPT-MANAGER-001` on compliant branch `ai/chatgpt-manager/FIT-005-governance-reconciliation`, PR #19 merged at `fe1fbc2b3de8f35c67b60695842fac7cd002b8b8`; accepted as a distinct ChatGPT session under the owner-approved FIT-005-only same-provider exception recorded in PR #20 (merge `ed07aa0ddda727611b9e0583dc8691cd9100890a`). This does not claim cross-provider diversity or cryptographic identity. Final evidence review and closeout are in PR #21 from `ai/chatgpt/FIT-005-closeout`.
- FIT-007 implementation branch `ai/chatgpt/FIT-007-dependabot-pr-audit` and closeout branch are merged; PR #15 is integrated into main at `d5400597c1b6fd0b5dc996c04952d105e75b8a71`.
- Five short-lived Dependabot refs and five Dependabot PRs (#7–#11) remain open for separate revalidation/review.
- GitHub reports Parent branches unprotected and repository rulesets collection empty. FIT-004 owner activation remains pending.
- Android default branch: `main` at `9544e555544b7562b557a9b0a875df9bf01b1e6d`; unchanged.
- Android development branch: `work/expand-v4-source` at `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`.
- Android PR #3 merged into `work/expand-v4-source` at `48c6661...`; not into Android `main`.
- Android PR #2 remains draft/open, head `027d9284365f62b85965a2287a1d59e9b355cacc`, base `work/expand-v4-source`.
- Android PR #1 merged into development at `d3a7f5fea2669b5a8a76584dd92195f0170a3b23`.
- Standalone `feature/fitstep-preview-ui-fix` remains at `7645b43aecc4e4a427ea2c5c2aeb5aa80f41472c`; no task/PR attribution has been verified.

## Repository maps and audit

- The exact Android branch/PR inventory, source history, PDF provenance, protected-feature file paths, preserved tree identities, CI/build evidence and remaining product gates live in [Android repository audit](../REPORTS/ANDROID_REPOSITORY_AUDIT.md).
- The current audit task and continuation instructions live in [FIT-003 handover](../DEVELOPMENT/HANDOVERS/FIT-003.md).
- The Parent branch registry tracks Parent-repository branches only. Do not add Android branch names to `REGISTRY/BRANCHES.yml`; they belong in the cross-repository audit and repository map.
