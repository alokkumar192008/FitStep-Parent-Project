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

- Parent Project default branch: `main` at `dba313647ad26b9677de5e1ef1889708a29d32e4`; PRs #2, #4 and #6 are merged.
- Historical Parent task refs: FIT-001 `ai/chatgpt/FIT-001-city-foundation` at `82ef0f0a51b09c18d97e4f43b69113c6b59097e6`; FIT-002 `ai/chatgpt/FIT-002-library-preservation` at `079475819050ba98494793abec95ba541763d179`; FIT-003 `ai/chatgpt/FIT-003-android-audit` at `8c58b0e8e7caa6d3fc541f1180d0a826422c5d44`.
- Active Parent task ref: `ai/chatgpt/FIT-005-multiai-fire-drill`, based on main SHA `dba313647ad26b9677de5e1ef1889708a29d32e4` (FIT-005 issue #12).
- Five short-lived Dependabot refs exist under `dependabot/`; these are automated refs, not manual AI/human task branches.
- Open Parent PRs #7–#11 are Dependabot dependency updates. No other Parent task PR was open at this snapshot.
- GitHub reports Parent branches unprotected and repository rulesets collection empty. FIT-004 owner activation remains pending.
- Android default branch: `main` at `9544e555544b7562b557a9b0a875df9bf01b1e6d`; unchanged.
- Android development branch: `work/expand-v4-source` at `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`.
- Android PR #3 (v1.0 repository reorganisation) merged into `work/expand-v4-source` at `48c6661...`; not merged into Android `main`.
- Android PR #2 (hybrid multi-agent control plane) remains draft/open, head `027d9284365f62b85965a2287a1d59e9b355cacc`, base `work/expand-v4-source`.
- Android PR #1 merged into `work/expand-v4-source` on 2026-12-28; merge SHA `d3a7f5fea2669b5a8a76584dd92195f0170a3b23`.
- Standalone `feature/fitstep-preview-ui-fix` remains at `7645b43aecc4e4a427ea2c5c2aeb5aa80f41472c`; no task/PR attribution has been verified.
- FIT-003 used `ai/chatgpt/FIT-003-spec-review` at `f62a4f264e72808d7e0ef9f0e4c9f08b041cb962` as a read-only PDF extraction helper; it is recorded in the audit report.

## Repository maps and audit

- The exact Android branch/PR inventory, source history, PDF provenance, protected-feature file paths, preserved tree identities, CI/build evidence and remaining product gates live in [Android repository audit](../REPORTS/ANDROID_REPOSITORY_AUDIT.md).
- The current audit task and continuation instructions live in [FIT-003 handover](../DEVELOPMENT/HANDOVERS/FIT-003.md).
- The Parent branch registry tracks Parent-repository branches only. Do not add Android branch names to `REGISTRY/BRANCHES.yml`; they belong in the cross-repository audit and repository map.
