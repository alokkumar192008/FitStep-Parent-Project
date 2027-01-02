# Current project status

**Snapshot:** 2027-01-02  
**Parent main:** f96532feb709ef6c3d2ffbb69f03ef2d9e672baf — includes FIT-005 final closeout through PR #21; issue #12 is closed.  
**Android main:** 9544e555544b7562b557a9b0a875df9bf01b1e6d — unchanged.  
**Android development:** work/expand-v4-source at 48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42.

## Completed and integrated

- FIT-001 / PR #2 merged at c39625cd05572109d7a048cd31c970ea39a5ce74.
- FIT-002 / PR #4 merged at dba313647ad26b9677de5e1ef1889708a29d32e4.
- FIT-003 / PR #6 merged into FIT-002 at c0310bcd20e867f03f52b6f5e03c41865ea09899, then included through PR #4.
- FIT-005 final closeout / PR #21 merged at f96532feb709ef6c3d2ffbb69f03ef2d9e672baf; issue #12 closed. The accepted worker is ChatGPT Manager under the owner-approved FIT-005-only same-provider exception. Copilot PR #17 remains rejected as a non-compliant worker attempt.
- FIT-007 / PR #15 merged at d5400597c1b6fd0b5dc996c04952d105e75b8a71; issue #14 closed.

## Security and governance

- Repository ruleset DOOM — Protect Main, ID 31064892, is active and targets the default branch.
- GitHub ruleset API confirms PR-required merging, one approval, Code Owner review, latest-push approval, conversation resolution, required FitStep City validation check, deletion prevention and force-push prevention.
- Admin bypass is configured for pull requests only. GitHub branches API reports main as protected.
- Owner-provided screenshots showed Dependency Graph, Dependabot alerts/security updates, malware alerts, Secret Protection and push protection enabled. The connected GitHub reader cannot access Administration security endpoints, so those feature switches are documented from screenshots, not API-verified.
- FIT-004 remains in progress until the non-destructive PR test and final evidence reconciliation are complete. No destructive branch-operation probes will be performed.

## Active work

- FIT-004 / issue #22: active ruleset and security evidence recorded. Parent PR #24 is open; exact-head City validation run #53221783875 passed on ceebf89fb8dc12b0006c5393e71f4d301e459ff3. No formal reviews or unresolved review threads are recorded. The project policy permits owner inspection and merge as owner sign-off when GitHub prevents self-approval; no AI self-approval is claimed.
- FIT-006 / issue #23: active. Android branch ai/chatgpt/FIT-006-home-accessibility was created from the exact development base. The Home Hydration, Running and Sleep cards have been changed to semantic named links; keyboard focus styling, 44px compact-button/form-control sizing and static regression tests are added.
- Android validation is correctly routed through the development-branch workflows: better-apk.yml run #53221522243 (JVM/build/preview APK), android-instrumentation.yml run #53221522242 (API 35 emulator), and repository layout run #53221522887 all passed on exact FIT-006 head 8483509879d8ddbe155b448cb040b3d04f4543f6. The separate android-build.yml workflow is main-only and is not the required development gate.
- Android PR must target work/expand-v4-source; Android main stays unchanged. Nutrition Home card and all Anatomy Atlas/Nutrition implementation, data, tests and assets remain outside the change.

## Android candidate and remaining product gaps

- v1.0 remains a preview/debug-compatible candidate, not production-signed. Previously recorded development build passed 45/45 JVM tests and API 35 emulator instrumentation passed 15/15 on its tested source.
- APK SHA-256 previously recorded: 512b4f56e8a9067a706b5f660b2c13bfccc468b4f1cf2d8e956d6588f5324c76; artifact #18425545939.
- No physical OPPO A9 / Android 11 acceptance is recorded. Under the owner's X.Y rule, v1.0 is not a successful feature milestone until v2.0 exists and is accepted.
- Accessibility work remains partial and is not a whole-app WCAG or physical TalkBack certification. Room DB encryption at rest, production signing, supported-device matrix, Nutrition data rights/verification, backend-dependent social capabilities and full release QA remain open.
- Local uncommitted/unpushed workstation state cannot be inferred from GitHub.

## Next actions

1. Complete FIT-004 non-destructive test-PR evidence and close out remaining screenshots/API limitations.
2. Finish FIT-006 implementation review and run the Android build/JVM + API 35 emulator workflows on the exact source head.
3. Reconcile exact PR/merge/build/handover evidence; never merge Android work into Android main as part of FIT-006.
