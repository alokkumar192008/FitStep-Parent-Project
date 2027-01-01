# FitStep project progress ledger

## 2027-01-01 — Repository cleanup / FitStep v1.0 verification checkpoint

- **Working PR:** [#3 — Organize FitStep repository and introduce v1.0 naming](https://github.com/alokkumar192008/FitStep-Android-v4/pull/3), from `chore/clean-repository-versioning` into `work/expand-v4-source`. `main` remains unchanged.
- **Head commit:** `b27d290454b34adf6b5ee144be3c4b805626603c` (includes the corrected relative path in the Atlas packaging unit tests).
- **Repository layout check:** [run 53109789871](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/53109789871) passed. The original ZIP, V26 baseline and Atlas models retained their original Git blob IDs. A path-by-path comparison checked 147 relocated source/document blobs: no missing files and no unintended content changes were found (apart from the intentional app-version/test-path/doc/workflow updates).
- **APK/JVM workflow:** [run 53109789976](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/53109789976) passed. **45 tests, 0 failures, 0 ignored**. Debug and preview APKs assembled; the preview package ID and bundled Atlas viewer/models were verified. Uploaded artifact: `FitStep_v1.0_Preview`, artifact ID `18390230361`.
- **APK:** `FitStep_v1.0.apk`, 15,716,858 bytes, SHA-256 `747649243bd32f69ecbb4de5a34fef14df86c09385267121c555ff267db28d76`. This is a preview/debug-compatible APK, not a production-signed release.
- **Android instrumentation:** API 35 run [53109789882](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/53109789882) was still in progress at the time of this checkpoint; do not report it as passed until GitHub records a successful conclusion.
- **Version policy:** product version **1.0**, Android `versionCode 10`; next fix-only release is 1.1, and next feature release is 2.0. APK filename format is `FitStep_vX.Y.apk`.
- **Physical device:** OPPO A9 / Android 11 acceptance was not performed for this repository cleanup build.



## 2027-01-01 — Repository organization and product version reset

**Task branch:** `chore/clean-repository-versioning`, created from `work/expand-v4-source` at `d3a7f5fea2669b5a8a76584dd92195f0170a3b23`.

- Last verified application build before this task: commit `f004d991390fb9e43b4590f22e01b633464a079c`; APK workflow [52219195469](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52219195469) passed with 45/45 JVM tests; API 35 instrumentation [52219195601](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52219195601) passed with 15/15 tests. Subsequent commits through the task base were documentation/agent setup only.
- Active Android Studio project moved to `android/`; Anatomy Atlas source moved to `anatomy-source/`. Original ZIP, V26 baseline/checksum manifest, old project docs, old agent instructions and retired source-expansion workflow are retained under `archive/`.
- Root README, Android build guide, docs index and contributor guide identify Android as the entry point. WebView HTML files are embedded UI/migration/Atlas assets, not separate installable apps.
- Product version starts at **1.0**. New features increment X and reset Y to 0; fixes to existing functionality increment Y. APK name is exactly `FitStep_vX.Y.apk`.
- Android `versionCode` is 10 (previously 9), avoiding a downgrade when installing v1.0 over the previous preview.
- New CI evidence for this organized tree and FitStep 1.0 will be appended after the build and emulator workflows complete.

> This is the durable source of project progress between ChatGPT sessions. Read it before changing code. The master specification PDF in the repository remains the controlling product specification; this file tracks the verified implementation state and test evidence.

## Current repository checkpoint

| Field | Verified value |
|---|---|
| Repository | `alokkumar192008/FitStep-Android-v4` |
| Development branch | `work/expand-v4-source` |
| Latest source commit tested | `7db2ba4906258382708eb31addcf237f01f22c39` — Order same-day profile measurements and test shared estimates |
| Protected `main` | `9544e555544b7562b557a9b0a875df9bf01b1e6d` — unchanged |
| Open pull requests | None |
| Active Actions runs | None at checkpoint time |
| Remote uncommitted changes | GitHub branch state is a committed snapshot. No separate remote uncommitted patch exists. GitHub cannot report unpushed local files on a workstation, so those cannot be verified from this session. |

## Latest successful build and test evidence

| Workflow | Run | Tested commit | Result |
|---|---:|---|---|
| FitStep better APK — development branch | [52181332664](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52181332664) | `7db2ba4906258382708eb31addcf237f01f22c39` | **Passed** — 41/41 JVM tests, debug APK, package verification, bundled Atlas model/viewer verification and source ZIP |
| FitStep Android instrumentation tests | [52181332709](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52181332709) | `7db2ba4906258382708eb31addcf237f01f22c39` | **Passed** — API 35 emulator completed 15/15 instrumentation tests |

Previous preview artifact (before the X.Y version reset): **FitStep-Profile-Strength-Atlas-Preview**, artifact ID `18005270456`, uploaded by run [52181332664](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52181332664). The archive contains a 15,714,784-byte APK, an 8,240,938-byte complete source ZIP and the Gradle unit-test report (41 tests, zero failures/ignored). The extracted APK SHA-256 is `38a22d77be05443ac6a55be0174506530c5370d9cdaee8a4ffb4a42dde91f308`. The package is FitStep **2.3.1**, version code 9, application ID `com.fitstep.app.preview`; it is not a production-signed release.

Recent acceptance milestones:
- Backup regression coverage: API 35 [run 52171790005](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52171790005), 10/10 instrumentation tests passed on `e4f6c064`.
- Actual AndroidX WebMessageListener runtime tests: API 35 [run 52174618567](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52174618567), 12/12 passed on `1ada2a2e`.
- Null-versus-zero analytics and daily activity data-presence tests: API 35 [run 52178553046](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52178553046), 13/13 passed on `0e9da68`.
- Profile/measurement ordering and profile-driven activity calculations: API 35 [run 52181332709](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52181332709), 15/15 passed on `7db2ba49`.

## Completed implementation — do not repeat without a regression

| Area | Verified implementation |
|---|---|
| V4 preservation and navigation | V4 Android shell retained; V26 HTML/migration material preserved; V25-labelled Home action no longer opens the legacy workbook window |
| Central profile | Room-backed canonical `UserProfileEntity` with editable personal settings and fitness preferences |
| Measurements | Room-backed dated body measurements, trend/history views, soft-delete/Recycle Bin support and current-weight synchronization |
| Home dashboard | Cross-module steps, hydration, nutrition and recovery cards; user-arrangeable Home cards |
| Anatomy Atlas | Dark, integrated immersive fullscreen; no automatic Inspect prompt; Back/focus handling; locally bundled model files and viewer |
| Strength | Original offline 19-exercise catalogue, five plans, equipment-aware filtering, session logging and local history |
| Meal ideas | Deterministic local suggestions based on profile preferences; clearly labelled unverified, without fabricated macros or live-price claims |
| Backup | Version-2 backup for all 24 FitStep-owned Room tables, transactional restore, SHA-256 integrity check, compatibility and encrypted automatic snapshots; regression suite covers manifest parity, soft-deleted measurement round-trip, missing-table rejection and transaction rollback |
| Native bridge | AndroidX WebMessageListener restricted to HTTPS app-assets main frame; same-origin subframes rejected; Atlas/foreign/HTTP origins cannot invoke or receive the bridge object; no legacy `addJavascriptInterface` fallback |
| Background and security foundation | Step reboot recovery guards, interrupted-run recovery, opt-in sleep inactivity estimate, PIN/optional biometric app lock |
| Research / architecture | Fitness-app feature research and architecture/module inventory docs maintained |

## Profile and Analytics audit — COMPLETE on `7db2ba49`

### Canonical profile and calculator data flow

- **Activity distance:** `ActivityRepository` reads the shared profile. A valid custom stride takes precedence; otherwise height derives an estimated stride; otherwise the engine uses its generic stride fallback.
- **Activity calories:** manual/sensor activity estimates read the shared profile weight. If no weight exists, the current algorithm uses its 65 kg reference fallback; the UI labels these calories as estimates, not measured values.
- **Running:** GPS distance and pace come from filtered GPS samples. Running calorie estimates read profile weight at session completion; the resulting session value is a stored estimate.
- **Cross-module Analytics:** deduplicated walking burn reads profile weight and combines activity/run records from the requested real/demo scope.
- **Strength suggestions:** duration, focus area, equipment and training level come from the shared profile. The exercise catalogue is local and deterministic.
- **Meal suggestions:** diet, grain and budget preferences come from the shared profile. Food nutrient data remains unverified; Home shows an estimate badge. Do not present these values as medically or laboratory verified.
- **Hydration goals:** the current target is stored separately as an approved `user_goals` record, not duplicated into the profile.
- **Sleep:** sleep history and recovery summaries derive from sleep records; the UI states that phone-based sleep values are estimates and does not infer clinical sleep stages.

### Measurement-to-profile consistency

- Saving the latest non-demo body measurement containing weight synchronizes it into `user_profile.weightKg`.
- Deleting the currently synchronized matching weight measurement rolls profile weight back to the latest remaining active non-demo weight measurement.
- The DAO now orders measurements by local date, then end/creation/update timestamps, so multiple entries on the same date have a deterministic newest record. A regression test verifies this ordering.
- Editing the profile's current weight field updates the canonical profile value; dated measurement charts remain based on dated measurement records entered through the measurement form. This keeps current profile data distinct from explicit historical measurements.

### Data integrity and no-data semantics

- Analytics range queries are scoped by the requested `isDemo` value. Activity, Running, Sleep, Hydration and Nutrition DAOs used by Analytics exclude soft-deleted records.
- Daily point values were already nullable, but the old window aggregates converted absent step, distance, intake and burn readings into zero. This made an empty date range look like real zero activity.
- Window totals are now nullable when no records exist and remain zero when an actual zero-valued record exists. The aggregate calculator only sums observed values.
- Daily activity summaries now expose `hasStepData` and `hasActivityData`, and return `no_data` as the source when no step row exists.
- The bridge emits JSON null for missing aggregate values. Home, Profile and Analytics render “No data” rather than fabricated zeros; hydration and meal cards check whether entries exist before showing totals.
- Nutrition totals continue to be sourced from logged meal snapshots and marked as estimates/unverified. A missing meal log is distinct from an observed meal-log value of zero.

### Focused regression tests added

- Four JVM tests cover empty-window nulls, preserving an actual recorded zero, partial module coverage and hydration/sleep-only days.
- API 35 instrumentation confirms no activity rows are distinct from a recorded zero-step row.
- API 35 instrumentation confirms canonical profile height/custom stride and weight affect step-distance/calorie estimates.
- API 35 instrumentation confirms same-day body measurements are ordered by timestamp for current-weight synchronization.
- Latest API 35 result: 15/15 tests passed. Latest build-test workflow and APK verification also passed.

## Remaining work — not represented as completed

### P1 — Physical-device acceptance
Not performed by this assistant. The API 35 emulator tests do not replace testing on the target OPPO A9 / Android 11 device. Verify:
- Step counter permission, reboot/counter reset, OEM battery restrictions and sensor availability.
- Running process interruption, GPS loss/revocation, recovery/discard and background lifecycle.
- Sleep estimate behavior, false positives, time-zone changes and OEM background restrictions.
- PIN/biometric lifecycle and fallback.
- Reminder quiet hours, permission denial and offline operation.

### P1 — Accessibility and UI acceptance
Formal screen-reader navigation, contrast, touch-target, reduced-motion and localisation/string-resource audits remain.

### P2 — Release prerequisites
- Nutrition catalogue needs a permitted and traceable verified source before claiming verified nutrient data.
- Only one Anatomy base model is packaged; do not expose unsupported model/sex variants.
- Online accounts, social sync and leaderboards require a real backend, consent, deletion and security model.
- Room database encryption at rest, production signing, supported-device matrix and release QA remain open.

## Change log

| Commit | Change | Verification |
|---|---|---|
| `e4f6c064` | Deterministic backup rollback fixture and full backup acceptance tests | Build passed; API 35 10/10 |
| `50a53860` | Durable project progress ledger and completed backup milestone recorded | Build passed; instrumentation completed on same source |
| `c4f71c8e` / `1ada2a2e` | Extracted secure bridge registrar, fixed Kotlin integration, added WebView frame/origin tests | Corrected source build passed; API 35 12/12 |
| `0e9da68b` | Null-safe Analytics aggregates, daily activity presence flags and honest empty states | Build passed; API 35 13/13 |
| `7db2ba49` | Deterministic same-day measurement ordering and profile-driven estimate integration tests | Build passed; API 35 15/15; artifact `18005270456` |

## Working rules for future sessions

1. Read this ledger, inspect branch/HEAD and Actions before editing.
2. Follow the master specification PDF; verify each requirement against source and tests.
3. Do not redo completed rows without a regression or new acceptance criterion.
4. Make code changes on `work/expand-v4-source`; keep `main` untouched unless an explicit merge plan is approved.
5. Update this ledger in the same commit as substantive code work or immediately after the corresponding CI result is verified.
6. Distinguish emulator evidence from physical-device acceptance; never claim a device was tested unless it actually was.

## Recovery verification — 2026-12-28

The interrupted Profile/Analytics audit was already complete in the committed source. This checkpoint records the recovery inspection; it does not restart or duplicate that audit.

- **Development branch HEAD at recovery:** `b229150e3b98a811f081257fe2a5b5aeebbb98cb`.
- **Latest app/source commit tested:** `7db2ba4906258382708eb31addcf237f01f22c39`.
- **Changes between the tested source commit and recovery HEAD:** two documentation-only commits (`f47cc187ca1679c0cf69351a6ddba74d5b75f8bc` and `b229150e3b98a811f081257fe2a5b5aeebbb98cb`); comparison reports only `docs/PROJECT_PROGRESS.md` changed. No app source changed after the tested commit.
- **Build/test evidence retained:** Actions run [52181332664](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52181332664) succeeded on the tested source commit, including **41/41 JVM tests**, debug APK build and package/Atlas/source verification. API 35 instrumentation run [52181332709](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52181332709) succeeded with **15/15 tests** on that same source commit. All inspected jobs and steps completed successfully. These existing runs remain the relevant evidence because no application code changed afterward; no duplicate test run was started.
- **Remote repository state:** `main` remains at `9544e555544b7562b557a9b0a875df9bf01b1e6d`; no open pull requests were found; all 15 most recent Actions runs inspected were completed, with no active run.
- **Working-tree limitation:** this recovery runtime has no FitStep Git checkout or mounted project files. GitHub exposes the committed branch state but cannot reveal unpushed/uncommitted changes on the interrupted workstation. No claim is made that any such local-only changes were recovered.
- **Audit disposition:** Profile/Analytics remains **COMPLETE** at `7db2ba49`. Do not repeat its fixes or tests unless a regression is found. The separately listed P1 physical-device acceptance and accessibility/UI audit remain open and are not represented as completed by this audit.



## Anatomy Atlas fullscreen black-screen fix — 2026-12-28

- **Development branch source HEAD:** `038068eafe870688e006043ecd9cecf938ae8bd7`.
- **Cause addressed:** fullscreen layout depended exclusively on CSS `100dvh` values while setting the iframe height to zero and relying on flex expansion. Older Android System WebView builds may not parse `dvh`, leaving the Atlas viewport collapsed.
- **Fix:** the fullscreen app uses a fixed `inset: 0` viewport; the Anatomy screen and its card use absolute `inset: 0` sizing. The iframe remains a flex child and expands inside a definite-height container. No `dvh` declaration is required.
- **Regression coverage:** added `AnatomyAtlasFullscreenLayoutTest` to check the bundled stylesheet's fullscreen sizing contract and reject `100dvh` height declarations.
- **Static verification:** the fullscreen CSS block was checked locally for fixed/inset sizing, the iframe flex-fill rule and absence of `dvh` height declarations; all checks passed.
- **Build verification:** GitHub Actions APK workflow [run 52203919629](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52203919629) passed on branch head `367805e5`. Atlas packaging, all **42/42 JVM tests** (including the new fullscreen regression test), debug/preview APK assembly, APK package verification and artifact upload all succeeded. Artifact ID: `18013970901`, expires 2027-01-27. Extracted preview APK size: 15,714,895 bytes; SHA-256: `b1ada3141698b323d8296dfe6187f4b2cd1bc54377bec54b2b120af04cedebe7`. API 35 instrumentation run [52203919692](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52203919692) also passed: **15/15 emulator tests**, with Gradle reporting `BUILD SUCCESSFUL`. OPPO A9 / Android 11 physical-device acceptance remains outstanding; do not claim device verification until the corrected APK is installed and checked.

## Anatomy Atlas offline runtime and diagnostics — 2026-12-28

- **Development source commit:** `ae2be4c5b75acf84f9bbea9f97911f72489838b5`.
- **Root cause clarification:** the earlier Atlas already served its HTML, GLB models, Three.js bundle and Draco decoders from APK assets using AndroidX `WebViewAssetLoader`. The `https://fitstep-atlas.local` host is an app-intercepted secure virtual origin, not a public server. Replacing it with `file://` would weaken the isolation model and risks breaking ES modules, model loading and WebGL.
- **Runtime dependency change:** the maintained Atlas `viewer.js` now imports Three.js r169 and its controls/loaders/environment from local package module paths. Draco uses the relative `./draco/` directory. The viewer source contains no absolute HTTP(S) dependency URLs. The GitHub build installs Three.js/esbuild at build time, bundles the viewer into `viewer.bundle.js`, and packages the Draco decoder plus both GLB models into the APK. Runtime Atlas rendering does not fetch JavaScript libraries or model files from a CDN.
- **UI and diagnostics:** the host Atlas badge now reads “Offline · on-device assets”; the stale internet-required copy was replaced. WebView console errors and required local-asset load errors are forwarded into an on-screen Atlas error panel. A blank viewport should now expose a useful JavaScript/asset error instead of failing silently.
- **Regression coverage:** added `AnatomyAtlasOfflinePackagingTest` for local Three.js imports, the local Draco path, absence of remote viewer URLs, and presence of both model files and viewer assets.
- **Build verification:** APK workflow [run 52207759230](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52207759230) passed on this source commit. Offline Atlas packaging, **44/44 JVM tests** (zero failures/ignored), debug/preview APK assembly, APK package verification, source archive packaging and artifact upload all succeeded.
- **Preview artifact:** artifact ID `18014693328`, [FitStep-Profile-Strength-Atlas-Preview](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52207759230), expires 2027-01-27. Preview APK size: 15,716,679 bytes. SHA-256: `e28eae2fd1d17f8e3ddec211c021e3e0f80697666ad7fc38907d83379d7acb22`.
- **Instrumentation status at ledger update:** API 35 emulator run [52207759249](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52207759249) was still in progress; no instrumentation pass is claimed here. The previous physical-device report of a black screen remains unresolved pending the new APK and the newly visible error panel being checked on the target device.
- **Physical-device acceptance:** OPPO A9 / Android 11 has not been tested by this assistant. Do not claim the black screen is fixed until the user verifies the new build on their phone.
- **Repository safety:** `main` remains at `9544e555544b7562b557a9b0a875df9bf01b1e6d`; no merge was performed.

## Anatomy Atlas fullscreen flex-cascade root cause and correction — 2026-12-28

- **Root cause confirmed from the screenshot and source:** `loadAnatomyAtlas()` assigned inline `display: block` to `#atlas-frame-wrap` each time the Atlas loaded or was reloaded. In fullscreen, `tokens.css` requires the same element to be `display: flex`, because the iframe is deliberately set to `height: 0 !important` and expands through `flex: 1`. The inline declaration outranked the stylesheet, removed the flex formatting context, and collapsed the iframe to zero height. The adjacent Reload Atlas row remained visible at the top, matching the user's screenshot. This is a FitStep-specific CSS/JavaScript cascade bug, not an inherent Android WebView/Three.js limitation or a missing remote model.
- **Correction:** the loader now removes the inline `display` property instead of forcing `block`. Ordinary document flow displays the wrapper as block outside fullscreen; the fullscreen stylesheet sets it to flex. The fullscreen CSS comment describes this requirement.
- **Regression coverage:** `AnatomyAtlasFullscreenLayoutTest` now checks both the fullscreen inset/flex rules and the JavaScript loader, asserting that it does not reintroduce the inline `display: block` override and that it clears the style property. The combined offline-packaging plus fullscreen test suite now reports **45/45 JVM tests passed**, zero failures and zero ignored.
- **Build verification:** APK workflow [run 52219195469](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52219195469) passed: local Atlas packaging, all 45 JVM tests, debug/preview APK builds, APK package verification, source archive packaging and artifact upload all succeeded.
- **Preview artifact:** ID `18018369066`, [FitStep-Profile-Strength-Atlas-Preview](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52219195469), expires 2027-01-27. Preview APK size: 15,716,849 bytes. SHA-256: `68c71eab561600427ffde29a367fb2d6e5689d328425fe059426d4f8e9a6fb50`. The downloaded APK was inspected: the loader contains `frameWrap.style.removeProperty('display')`; no inline block override remains; fullscreen flex CSS, bundled viewer, local Draco decoder, and both GLB models are present.
- **Scope preservation:** the change comparison from the prior offline runtime commit contains only the app HTML loader, a CSS comment, the fullscreen regression test and the CI trigger marker. No Anatomy Atlas model, anatomical dictionary, educational/nutrition copy, structure-selection behavior or nutrition catalogue content was changed.
- **Android emulator verification:** API 35 workflow [run 52219195601](https://github.com/alokkumar192008/FitStep-Android-v4/actions/runs/52219195601) was still in progress at this ledger update; no API 35 result is claimed here.
- **Physical-device acceptance:** the OPPO A9 / Android 11 has not been tested by this assistant. Ask the user to install the new preview and verify fullscreen rendering. Do not claim physical-device acceptance until the user confirms the model renders.
- **Repository safety:** development branch source at the time of this record was `f004d991390fb9e43b4590f22e01b633464a079c`; protected `main` remains at `9544e555544b7562b557a9b0a875df9bf01b1e6d`; no merge was performed.
