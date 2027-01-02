# Planned and remaining work

## FIT-004 — Parent GitHub enforcement — completed

Parent ruleset DOOM — Protect Main (ID 31064892) is active and targets the default branch. GitHub API evidence confirms PR-required merging, one required approval, Code Owner review, latest-push approval, conversation resolution, required FitStep City validation, deletion prevention, force-push prevention and Admin PR-only bypass. Parent main reports protected=true. PR #24 merged at 9cf5769f616e0b1296d208273640d15776eb6214; closeout PR #25 merged at 777a114e52d876149b3b015bb9578ec0f185ecd5; issue #22 closed. Post-merge City validation run #53223522151 passed. Owner screenshots show several GitHub security settings enabled, but the current reader cannot verify Administration security endpoints; retain that evidence limitation.

## FIT-005 — Multi-agent governance fire drill — completed with bounded exception

Final closeout merged through PR #21 at f96532feb709ef6c3d2ffbb69f03ef2d9e672baf; issue #12 closed. ChatGPT Manager was accepted under the owner-approved FIT-005-only same-provider exception. The Copilot PR #17/branch remains historical non-compliant worker evidence and does not count as external-provider diversity. Cross-provider participation remains unproven.

## FIT-006 — First governed Android accessibility delivery — completed

Android PR #4 merged into work/expand-v4-source at 71f11df76b6955a6438c0530157f6c660bd21a74. Parent PR #26 merged at 5747b7cc9dc8b0bd3f0672a96164dad208cd9841; issue #23 closed. Scope was Home semantic links, visible keyboard focus, 44dp compact control sizing and static regression checks. Exact-head build/JVM #53221522243, API 35 emulator #53221522242 and layout #53221522887 passed. These checks do not constitute whole-app WCAG or physical TalkBack certification. Nutrition and Atlas were preserved.

## FIT-007 — Dependabot branch validation fix — completed

PR #15 merged at d5400597c1b6fd0b5dc996c04952d105e75b8a71; closeout PR #16 merged; issue #14 closed. The bot exemption requires both a dependabot/ branch prefix and a verified dependabot[bot] PR author. Human/AI branches still require registered accountability.

## FIT-008 — City-wide remaining-work execution — in progress

Issue #27 is open. Separate task branches are registered in Parent and Android repositories. Work includes live ref/PR/check reconciliation, stale record correction, current-source architecture and feature-to-test mapping, provider-neutral onboarding, a repository-aware City branch audit, and CycloneDX preview-runtime dependency SBOM generation. The SBOM code and CI wiring are implemented and validated on Android PR #5 head c603ec20de9da58e4b70aaa542e5d1f8f3cf3bf7: 47 JVM tests, 15 API 35 instrumentation tests, layout/agent guards, CycloneDX JSON/XML and preview APK all passed. Artifact hashes and four-file checksum manifest were verified. PR #5 is still open and unmerged. Parent status/map/health updates are in the Parent task branch. No PR will be merged by the worker.

## Remaining work, ordered by dependency

### A. Finish and verify the current repository programme

1. Complete Parent current-status, roadmap, health, architecture/feature/repository maps, changelog, registry and handover reconciliation.
2. Create the Android PR to work/expand-v4-source and the Parent PR to main. Run City checks, Android agent-team validation, JVM build/tests, API 35 emulator checks, preview APK packaging and SBOM validation on exact PR heads.
3. Review the five open Dependabot PRs (#7–#11) for their actual patches and exact-head checks. Record disposition; owner performs merges.
4. The exact Android preview artifact and SBOM are now recorded in REGISTRY/BUILDS.yml from successful exact-head CI. After Android PR #5 is merged, run the build again on the resulting work/expand-v4-source merge head before treating it as the current dev-branch candidate.

### B. Product acceptance requiring a physical device or human execution

- Test install/upgrade, permissions, sensors, activity tracking, running GPS, sleep inactivity, hydration reminders, boot recovery, notifications, app lock, backup/restore and offline Atlas behaviour on the owner's OPPO A9 / Android 11.
- Complete broader supported-device / Android-version coverage and physical TalkBack/accessibility review.
- Confirm release installation, performance, thermal/battery behaviour and recovery after process death. Emulator CI does not substitute for these.

### C. Owner decisions and protected design work

- Decide whether and how to enable Android repository main protection and required checks. Parent ruleset evidence does not apply to Android.
- Choose the FitStep legal licence and confirm rights/attribution for third-party nutrition and Atlas dependencies; no license is selected by this task.
- Decide organization/team ownership and contributor access model.
- Approve production signing ownership, key custody and release process. Do not create keys or change release status without approval.
- Commission a Room database at-rest encryption threat model and migration/backup compatibility design. Implement only after explicit design and data recovery plan approval.
- Decide whether to activate online Social/Feedback, including backend, consent, privacy, hosting, data retention and account deletion.
- Resolve Nutrition data source and verification; catalogue estimates remain labelled as estimates.
- Any Atlas variant, new anatomy model or protected feature change requires original requirement tracing and an explicit separate authorization.

### D. Genuine multi-provider validation

- The portable City workflow is GitHub-first and provider-neutral. A human, local tooling or any authorized AI provider can perform tasks against the same records.
- A genuine cross-provider test is only possible when a different provider actually accepts and completes an assigned task. Simulations or a different session from the same provider do not count.
- Antigravity Remote Agents and /swarm are optional conveniences, not dependencies for City operation.

### E. Automation and drift monitoring

- Scheduled City validation already exists in .github/workflows/city-validation.yml (weekly schedule) and uploads audit evidence. FIT-008 improves its branch-accounting accuracy.
- Automated checks may report drift and create evidence; they must not silently mutate source, governance, or registries. Any automatic repair should be proposed as a PR under the same review rules.

No remaining task is deferred merely because an AI provider is unavailable. Only work that actually needs the owner's device, an explicit legal/security/product decision, Android Administration changes or real external-provider participation stays gated.


### FIT-008 final validation state

- Android PR #5: all four workflow groups passed on exact head c603ec20de9da58e4b70aaa542e5d1f8f3cf3bf7; 47 JVM tests and 15 API 35 instrumentation tests passed. Preview APK and 80-component CycloneDX 1.6 SBOM were uploaded and checksums verified (artifact #18451303715).
- Parent PR #28: latest completed success before the latest handover/health/registry edits was run #53263649647 at head 0f523b1d68ea40abced49971018a0e67edf54890. Wait for a successful City validation on the final current Parent PR head before merging.
### FIT-008 latest follow-up review state — 2027-01-02 (UTC)

- Parent PR #28 currently points to `d08886f06904abdd68a9993bf78bdf6ee72a8543`; the latest successful exact-head Parent run #53264617988 covered earlier head `59ee7c0bad9e9ffd4902a393bd97c5e29cb1109a`. Re-run City validation on the current head.
- Android PR #5 is now the sole Android FIT-008 review PR. PR #6 was closed unmerged after its module guide, UI scanner, baseline inventory, tests and CI freshness check were copied into PR #5.
- Consolidated Android PR #5 head `0ec5372f5c430d05569fff28f12f0bb189b4577a`: agent guard/UI inventory #53276150731 and layout #53276150685 passed; build/SBOM/APK #53276150674 and API35 instrumentation #53276150669 were still running at observation.
- The older 80-component SBOM artifact #18451303715 belongs to PR #5 head c603ec... and must not be treated as the output from the consolidated head. Reinspect the new artifact after the current build completes.
- No merge has been performed. Android main and Parent main remain untouched by FIT-008.

 
### FIT-008 latest follow-up review state — 2027-01-02 (UTC)

- Parent PR #28 current branch head at this record is `d08886f06904abdd68a9993bf78bdf6ee72a8543`; its last green exact-head run #53264617988 covered earlier head `59ee7c0bad9e9ffd4902a393bd97c5e29cb1109a`. Re-run City validation on the current head.
- Android PR #5 is now the sole Android FIT-008 review PR. PR #6 was closed unmerged after its module guide, UI scanner, baseline inventory, tests and CI freshness check were copied into PR #5.
- Consolidated Android PR #5 head `0ec5372f5c430d05569fff28f12f0bb189b4577a`: agent guard/UI inventory #53276150731 and layout #53276150685 passed; build/SBOM/APK #53276150674 and API35 instrumentation #53276150669 were still running at observation.
- The older 80-component SBOM artifact #18451303715 belongs to PR #5 head c603ec... and must not be treated as the output from the consolidated head. Reinspect the new artifact after the current build completes.
- No merge has been performed. Android main and Parent main remain untouched by FIT-008.


## FIT-008 post-merge checkpoint — 2027-01-02 (UTC)

The two integration PRs are now merged: Parent #28 at `9afbba7b7f32a2b66cb8059cc407878503e0f210`; Android #5 at `474e58f5fdd738c5438bc00f44175773677f2d69` into `work/expand-v4-source` only. Android `main` remains unchanged at `9544e555544b7562b557a9b0a875df9bf01b1e6d`.

Parent post-merge City run #53278781982 passed. Android post-merge build/JVM/SBOM/APK run #53278826494 passed with 47 JVM tests, zero failures, and an inspected 80-component CycloneDX 1.6 SBOM; artifact #18458616197 file hashes matched the manifest. The separate Android post-merge API 35 emulator run #53278826607 passed all 15 tests on the exact merge commit.

Dependabot PRs #7–#11 have each been rebased onto current Parent main, passed their own exact-head City validation runs (#53279014241, #53279015733, #53278982602, #53279106338, #53279343234), and had their audit-artifact ZIP digests checked. They remain open and require owner review/approval; no bot PR was merged.

FIT-008 remains in progress. The remaining work is no longer the two integration merges; it is physical OPPO A9 / Android 11 acceptance, Android branch-protection and legacy-branch owner decisions, project licensing and Nutrition rights, signing/release approval, Room at-rest encryption design, backend/privacy decisions, and a genuine external-provider drill. These gates cannot be represented as complete through documentation or hosted CI alone.
