# FitStep Master Specification — Implementation Audit

> **Live status notice (28 December 2026):** the original page-by-page classifications below were written before the 2.3.1 consolidation work. For the current branch, build/test evidence and remaining backlog, see `docs/PROJECT_PROGRESS.md`. Historical pending statements below are superseded where the live ledger and current source/tests show newer evidence.

- Specification: `FitStep_Master_AI_Handoff_Specification (1).pdf`
- Version/date: 1.0 / 27 December 2026
- Reviewed: all 15 PDF pages, including page-preserving text extraction
- Audited source baseline: `57ba0563ef26bfe542e97296192ae22fab8ad79c`
- Audit changes: `a151005defca6c8e7689175708782f88b4659b89` (backup v2), `3bc9e7469946eba021f09b2c8721999cf5bf1116` (backup instrumentation test)
- Working branch: `work/expand-v4-source`
- Current comparison vs `main`: **diverged**; `main` has a commit not present in the working branch. `main` remains untouched; do not merge/reset without a separate review.

## Status legend

- **Implemented** — visible in source and/or covered by tests.
- **Partial** — some implementation exists, but acceptance criteria or integration are incomplete.
- **Not implemented** — no working implementation found in the inspected source.
- **Deferred by specification** — explicitly requires a backend/approval that is not configured; must not be faked.
- **Verification pending** — source change exists but current GitHub Actions/device verification is not yet complete.

## Executive summary

FitStep V4 is not an empty project. It already has a Kotlin/WebView shell, Room v3 database, a controlled action bridge, modular activity/running/sleep/hydration/nutrition/analytics/achievement/social/feedback code, an offline Anatomy Atlas, migration and Recycle Bin support, backup/export code, and meaningful JVM/instrumentation tests.

However, the PDF's complete release definition is **not yet met**. The largest verified gaps are:
1. The original backup implementation exported/restored only step records and hydration entries, not all Room tables. A format-v2 all-table backup/restore implementation and cross-module instrumentation test have now been committed. The latest APK build passed on commit `d25e3f5b9c3dbec528392d9a99ce94976d98100d`; 28 JVM tests passed, with zero failures. The Android API 35 instrumentation workflow is still in progress.
2. Scheduled encrypted local automatic backups have now been added: an initial snapshot, daily refresh when the app is used after 24 hours, a weekly WorkManager safety refresh, Android Keystore AES-GCM encryption, and a four-snapshot retention limit. Emulator verification is pending.
3. Automatic sleep estimates are now integrated as an opt-in local screen-inactivity tracker with a delayed WorkManager confirmation, morning wake-time bounds and low-confidence labels. Device false-positive/time-zone testing remains.
4. The Anatomy Atlas explicitly uses one standard adult base model; male/female model selection is not implemented.
5. Social/account networking and online leaderboards are intentionally unavailable without an authenticated backend. The current code correctly reports that it does not simulate online friends.
6. Nutrition catalogue entries are explicitly unverified prototype estimates; official IFCT 2017 / ICMR-NIN verification has not been completed.
7. User-facing PIN lock setup/disable and lock-on-return enforcement have now been added, with optional BiometricPrompt fallback to PIN. A PIN lifecycle instrumentation test is committed; the latest APK build passed, while Android API 35 instrumentation and physical-device verification remain pending. Database-wide at-rest encryption remains separate.
8. The WebView's previous `addJavascriptInterface` bridge was frame-exposed. A secure WebMessageListener bridge is now committed: it is limited to the app-assets HTTPS origin and rejects subframes. The latest APK build passed with the new bridge; Android API 35 instrumentation and target-device verification remain pending.
9. Running recovery has been improved: a null `START_STICKY` restart now reattaches only to a persisted ACTIVE session, and app relaunch reattaches a still-active run. INTERRUPTED sessions remain user-controlled. The latest APK build passed with the recovery code; process-kill/reboot/GPS-permission device tests remain.
10. Latest verification: GitHub Actions run `52143787160` succeeded on `d25e3f5b9c3dbec528392d9a99ce94976d98100d`; 28 JVM tests passed, APK package and Atlas asset checks passed. API 35 instrumentation run `52143787269` is still in progress. These results do not establish physical-device behaviour, battery impact, reboot recovery, or complete accessibility/performance acceptance.

## Page-by-page audit

### Page 1 — document identity
- **Implemented as governance:** the specification is treated as the controlling requirements baseline for this audit.

### Page 2 — receiving-AI workflow and staged delivery
- Preserve the existing app and inspect before editing: **Implemented** — the original `legacy_v26.html` is preserved alongside the current `index.html`; work remains on the existing development branch.
- Contract-first modules and shared architecture: **Partial** — module folders and shared contracts exist, but contracts are not yet fully frozen/documented for every module.
- No fabricated demo data: **Partial / mostly implemented** — explicit `is_demo` and source fields are present; tests verify demo exclusion in key calculations. Full cross-module regression is pending.
- Runnable source, dependencies and tests: **Partial** — Gradle source, workflows and tests exist; documentation and acceptance evidence are incomplete.
- Staged inventory → contracts → modules → integration → device validation → release: **Partial** — source is modular and CI exists, but device/release gates remain.

### Page 3 — existing project preservation
- Kotlin/WebView shell in `com.fitstep.app`: **Implemented**.
- Original V26 baseline retained: **Implemented** — `legacy_v26.html` remains in assets; current UI is `index.html`.
- Legacy migration with IDs/data/demo preservation: **Partial** — `LegacyV26Migrator` and idempotency/demo tests exist; every legacy key/record family still needs a migration reconciliation report.
- Atlas hosted separately over HTTPS: **Changed implementation** — the app now packages a local offline Atlas in APK assets and no longer relies on Netlify. This improves offline availability but differs from the PDF's earlier hosted-Atlas description; current code comments and workflow confirm local packaging.
- Step sensor permission/baseline: **Implemented / device verification pending**.
- Room primary structured storage; localStorage only UI preferences: **Implemented in current UI** — current `index.html` uses localStorage for theme preference; bridge client reads legacy state only during one-time migration.

### Page 4 — product scope
- Activity/steps: **Partial; reboot restart implemented** — phone step counter, foreground service, calibration, manual activity, step goals, history, estimated distance/calories and deduplication code exist. Boot/package-replaced receiver now marks the sensor baseline pending and restarts the health foreground service only when ACTIVITY_RECOGNITION and the step sensor are available. OEM/process/active-minute accuracy still need device verification.
- Running/stamina: **Partial** — timer-first start/finish, Sprint/Endurance/Jog/Other categories, 4-second GPS request interval, GPS filtering/gaps, moving pace, Dash numbering, PR/stamina logic and interrupted-session resolution exist. Process-death recovery and real-device GPS/battery testing remain.
- Sleep/recovery: **Partial; automatic estimate path implemented** — manual logging/correction, wake-date grouping, nap exclusion and recovery analytics exist. An opt-in receiver now stores only screen-off/on timestamps locally and schedules a 15-minute wake confirmation; only 3–14 hour spans with a morning wake time become low-confidence estimates. OEM/process/device false-positive tests remain.
- Hydration: **Partial** — plain-water-only totals, manual logging, adaptive pending goals and WorkManager reminders with quiet hours/caps exist. Reminder scheduling/reboot/device behaviour needs verification.
- Nutrition: **Partial** — Indian food catalogue and meal logging exist; all default seed values are marked unverified. The official ICMR-NIN IFCT 2017 publication was located and confirms 528 analytically sampled foods, but its copyright notice restricts storing/reproducing the data in electronic product formats without prior written permission. The app therefore does not copy that dataset; a licensed dataset or written permission is required. Source: https://nin.res.in/ebooks/IFCT2017_16122024.pdf
- Anatomy: **Partial** — bundled 3D muscular/skeletal viewer, rotation, educational information and disclaimer exist. Separate male/female model selection is explicitly omitted because only one base model is packaged.
- Achievements: **Partial** — milestones, personal records, flexible streak shields and weekly challenges exist; engine TODOs and broader challenge safety tests remain.
- Friends/accounts: **Deferred by specification** — local username/code and permission state exist; real friend requests, accounts, cross-device sync and leaderboards require an approved authenticated backend and are correctly not faked.
- Feedback: **Partial** — local bug/feature feedback capture and local status list exist; online submission/status workflow is not configured.

### Page 5 — architecture and module boundaries
- Native shell, WebView UI, Kotlin capability layer, Room database and shared contracts: **Implemented in structure**.
- Module ownership folders: **Implemented in structure** for activity, running, sleep, hydration, nutrition, anatomy, achievements, social and feedback.
- Analytics derived from source records: **Partial** — analytics engine exists; cross-module reconciliation and archived-history regression need more tests.
- Backup/restore with integrity and merge: **Implemented in source; verification pending** — v2 all-table snapshot/restore, consistent read transaction, incomplete-archive rejection, smart merge, legacy v1 compatibility, and encrypted Keystore automatic snapshots are implemented. JVM/APK verification has passed for the v2-only increment; latest emulator verification is pending.
- Online services only after backend/privacy approval: **Deferred by specification**.

### Page 6 — shared data contracts and integrity
- Stable IDs, type/source, timestamps, local-date assignment, confidence, schema version, audit timestamps, demo flag and soft-delete fields: **Mostly implemented** across core entities; some child/event tables intentionally have narrower schemas.
- Local-day grouping for activity/running/water and wake-date grouping for sleep: **Implemented and unit-tested**.
- Rolling 7-day plus Monday–Sunday views; archive retention: **Partially implemented** — date utilities exist; full UI/history archive behaviour needs verification.
- Running Start → Finish only, no pause/resume: **Implemented**.
- GPS loss creates a gap and does not interpolate distance: **Implemented and unit-tested**.
- Active session recovery after app kill/reboot: **Partial; source improved** — null sticky-service restart and app relaunch now reattach to persisted ACTIVE sessions; reboot receiver leaves sessions INTERRUPTED for explicit user resolution. Device-level process-kill, force-stop and reboot tests remain.
- 30-day Recycle Bin and soft-delete exclusion: **Implemented in data layer**; full module coverage and expiry execution need further tests.
- Corrections separated from original sensor evidence: **Partial** — correction entity and APIs exist; verify all edits preserve originals.

### Page 7 — behaviour and accuracy
- Phone-only launch; no wearable dependency: **Implemented**.
- Background step tracking with permission/sensor/battery/reboot degradation: **Partial; boot path implemented** — permission/sensor checks, health foreground service and boot/package-replaced restart are wired. Reboot baseline reset, vendor battery restrictions and real-device reliability need target-device tests.
- No fabricated missed steps: **Implemented in calculator logic and tests**.
- GPS measured distance vs step-estimated distance: **Implemented in model/UI labels**.
- Calorie estimates and overlap deduplication: **Implemented in calculation/tests**.
- GPS 3–5 second target, accuracy/jump filtering, moving vs elapsed pace, no elevation: **Implemented in core logic**; real GPS acceptance pending.
- Sleep overnight-only primary analytics, naps excluded, wake-date assignment and estimate labels: **Implemented in logic**; opt-in screen-inactivity receiver and delayed estimate worker are now wired. Real-device false-positive and lifecycle tests remain.
- Plain-water-only total: **Implemented and unit-tested**.
- Adaptive goals require approval: **Implemented for hydration**; confirm all other goal types use the same approval path.
- Central notification manager with quiet hours and frequency caps: **Implemented** for configured reminder worker; all reminder categories not yet fully integrated.
- Nutrition provenance/verification: **Partial** — explicit unverified status prevents false accuracy claims. ICMR-NIN IFCT 2017 is the preferred authoritative source, but its copyright notice restricts electronic reproduction in a product without prior written permission; do not embed it until licensed. Source link is recorded in the nutrition module audit.
- Social permissions, GPS route opt-in, revocation and no automatic sharing: **Local policy implemented**; backend enforcement remains deferred.

### Pages 8–9 — UI/UX design system
- Premium hybrid identity, semantic multi-colour tokens, layered surfaces, typography, rounded cards: **Implemented in tokens/current UI**.
- Activity blue, nutrition orange, sleep purple, hydration cyan, anatomy teal, analytics emerald: **Implemented in CSS tokens**.
- Rings/bars/charts/achievement visuals: **Partial** — dashboard ring, progress bars, analytics and achievement UI exist; full adaptive visual system is not complete.
- Bottom navigation + secondary module menu: **Implemented**.
- Light/dark mode and reduced-motion CSS: **Implemented in CSS/current UI**; accessibility contrast audit remains.
- Responsive layouts/touch targets: **Partial** — base responsive CSS and 44px controls exist; target-device accessibility audit pending.
- Rearrangeable dashboard cards: **Not implemented**.
- Centralized English strings for future localization: **Partial** — strings are mostly inline in HTML/JS, not extracted to a localization resource.

### Page 10 — Android, security and platform requirements
- Kotlin owns sensors/GPS/notifications/permissions/foreground services: **Implemented in structure**.
- Narrow, validated bridge action allowlist: **Implemented** — versioned envelope, payload size cap and action allowlist exist.
- WebView origin/frame isolation: **Implemented in current source; verification pending** — the bridge now uses origin-restricted `WebViewCompat.addWebMessageListener`, accepts only the trusted HTTPS app-assets origin in the main frame, and rejects all subframes. The bundled Atlas is served on a separate `https://fitstep-atlas.local` origin, preventing same-origin access to the parent document and native bridge. The old `addJavascriptInterface` exposure was removed. A unit test covers trusted origin, HTTPS, Atlas/foreign-origin, host spoofing and subframe rejection. CI/device verification is pending.
- Foreground service declarations and Android 13+ notification permission: **Implemented in manifest/config**; target SDK 35 compatibility needs current-device verification.
- Permission denial alternatives and sensor absence: **Partial** — UI offers manual steps/activity and timer-only run path; device-specific denial states need full test.
- Offline core: **Implemented by local Room data and bundled Atlas**; verify all screens offline.
- Keystore-backed encryption/app lock: **Partial; UI now implemented** — portable backups use optional passphrase AES-GCM, automatic snapshots use Android Keystore AES-GCM, and the app exposes PIN setup/disable with optional BiometricPrompt and locks on return to foreground. Database-wide at-rest encryption is not implemented; instrumentation/device verification is pending.
- Account deletion/export: **Deferred** — no online account backend exists.
- Local-only diagnostics by default: **Implemented for current feedback store**.
- Atlas unavailable state/retry: **Partial** — UI has unavailable state; bundled local Atlas reduces network dependency.

### Page 11 — staged implementation, tests and definition of done
- Staged work plan: **Partially followed**; continue module-by-module.
- Unit tests: **Partial but meaningful** — existing CI previously reported 27/27 JVM tests passing for the prior commit; new backup code is awaiting CI.
- Module/integration/database migration tests: **Partial** — some instrumentation tests exist; full module interaction and backup/migration coverage incomplete.
- Recovery tests (force-stop/process death/reboot/GPS loss/permission revoke/low storage): **Not complete**.
- Backup/export/import duplicate/conflict/corruption tests: **Partial** — checksum/encryption tests exist; new all-table round-trip instrumentation test added; JVM test/build passed on commit `6453d8d09a554db3016d3b9b1339a7ba83c0f7ef`, while emulator execution remains pending.
- Real-device battery/background/touch/performance: **Not complete** in this audit.
- Security tests: **Partial** — action allowlist and bridge-origin policy tests exist; WebView runtime/frame behaviour and local data protection still require verification.
- Release definition of done: **Not met yet**.

### Pages 12–13 — reusable module assignment and folder template
- UI/domain/data/contracts/tests/docs separation: **Partially implemented** — code folders exist; not every module has a complete integration guide and error/empty/loading/permission/offline test matrix.
- Complete source/dependency/setup/permissions/test deliverables: **Partial** — Gradle versions and CI exist; per-module docs are incomplete.

### Pages 14–15 — decisions and unresolved approvals
- Design decisions 92–100: **Mostly implemented** in CSS tokens and current visual system; final contrast/accessibility audit pending.
- Room primary storage, rolling 7-day history, wake-date sleep, phone-only launch, offline-first: **Implemented in direction**.
- Local automatic backups + manual export + smart merge/integrity: **Implemented in source; verification pending** — manual portable JSON export with SHA-256 and optional passphrase encryption; all-table v2 transactional restore; daily-on-use plus weekly local AES-GCM snapshots protected by Android Keystore; latest four retained; UI can restore the latest snapshot.
- 30-day Recycle Bin: **Implemented in data layer**.
- No pause/resume, GPS gaps marked, no invented distance, user-approved goals, no automatic friend sharing: **Implemented in core logic/local policy**.
- Target SDK/minimum SDK/foreground service policy, final Room/export schema, sleep method, encryption, backend threat model, final colour contrast: **Requires documented technical validation**.
- Atlas communication contract: **Partial** — Atlas currently functions as a read-only bundled iframe; no data exchange contract is needed/implemented.

## Highest-priority implementation backlog

1. **P0 — Verify full-table and automatic backup/restore.** The source now includes all 24 Room tables, transactional snapshots, incomplete/corrupt archive rejection, duplicate merge, legacy v1 compatibility, encrypted daily-on-use/weekly local snapshots and a restore control. Run JVM + emulator tests covering demo flags, GPS child rows, soft-deleted records, Keystore encryption and rollback.
2. **P0 — Verify WebView bridge hardening.** The frame-exposed JavaScript interface has been removed and replaced with an origin-restricted main-frame message listener. Run CI and test the bundled Atlas iframe on the OPPO Android 11 device to confirm it cannot invoke native actions.
3. **P1 — Verify background tracking and running lifecycle recovery.** Step counter service restart after reboot is implemented only when ACTIVITY_RECOGNITION and TYPE_STEP_COUNTER are available; test baseline reset and OEM battery restrictions. Running service reattaches to persisted ACTIVE sessions after sticky restart/app relaunch and leaves INTERRUPTED post-reboot sessions for explicit user resolution. Test app kill, force-stop, reboot, GPS provider loss, permission revocation and interrupted-session choices on device.
4. **P1 — Verify automatic sleep estimates.** The opt-in screen-state tracker, 15-minute wake confirmation, 3–14 hour span limits, morning wake-time check and low-confidence estimate path are implemented. Validate false positives, timezone changes, screen interruptions, app process death and OEM background restrictions; never imply clinical sleep staging.
5. **P1 — Complete app-lock protection model.** PIN/biometric controls and lock-on-return are implemented. Verify lifecycle/biometric behaviour on device, add rate limiting/recovery UX, and document that Room database files are not yet encrypted at rest.
6. **P1 — Complete Atlas model variants.** Acquire/licence distinct male/female model assets before exposing selectors; do not add fake toggles to the current single-model Atlas.
7. **P1 — License and verify nutrition sources.** The official IFCT 2017 source is identified, but its notice requires prior written permission for electronic storage/reproduction in a product. Obtain permission or another compatible licensed dataset before importing; until then keep estimates visibly unverified and unknown values unknown.
8. **P2 — Dashboard/accessibility polish.** Optional card rearrangement, string resources, contrast testing, touch target review, screen reader labels and reduced-motion behaviour.
9. **P2 — Social/feedback backend.** Only after backend choice, threat model, authentication, consent, access revocation and deletion semantics are approved. Keep current local-only status honest.

## Verification notes

- Original PDF: 15 pages, 7,252,636 bytes; extracted using Poppler with page separators.
- Current source archive was inspected from the successful FitStep Actions artifact.
- Local Gradle test execution in this environment could not download Gradle because outbound DNS/network access is unavailable. GitHub Actions is the authoritative build path.
- Step reboot recovery implementation commit: `b89652fd56bedfd039b890f4996ab900e6a75ee0` (baseline reset then permission/sensor-gated health FGS restart).
- Running recovery implementation commits: `f4513e04293cb853634fc3d296d42df7ed8fb211` (null sticky-intent reattachment and final motion-stat persistence), `77c12701452be1c168bdef3a287056f0d49beff9` (app relaunch reattachment).
- Sleep inactivity implementation commits: `53b33984bb7ee33eaa51f178460b65eb736215a0` (opt-in screen-state tracker), `0fe15102f7fc9a4ea0ba3aecfb276e61853dc9cc` (estimate worker), `dc1a41ef8650565fd945cd0337f7e46fef53b057` (application registration), `42f229c02e217320adb53a81675d911d9d2fdca9` (bridge controls), `432cdaf78bea7ec529ba473e418b594c8db37b1a` (sleep UI), `00a9e2c7e622d5c606de7e86840f0b8608206c86` (opt-in test).
- App-lock implementation commits: `8199d4d99cddc2fe3723c95727138c755a67ff10` (native PIN/biometric lifecycle lock), `f280232c539dce9ef6eac2f5ed4cccb33726e764` (settings UI), `46918a8e3fbbf9dffab113471e6483375e55f363` (PIN test), `9cf11a1277a3161d70b54caea0368d9acec12be8` (foreground unlock lifecycle).
- Automatic backup implementation commits: `77f143a77a8de447cff48f00aeec44b7faa22899` (Keystore manager), `d947946e1475f87336d4fca386a2664d1711baa8` (weekly worker), `2d8f378206f3e3494b83cefc320d1ab2c08eccc7` (application scheduling), `470f91ad8138740dfe312d30e2868b22193c0bd9` (restore action), `d90728a302a5629ad098f0d75879ff5464303443` (UI restore), `9e7a2ec62d83aee565906c49aaf55527d9c827e0` (Keystore instrumentation test), `c6f7077bd75e11529dcbfb5e70eab8ffed319ce1` (initial snapshot scheduling guard). CI pending.
- Secure bridge implementation commits: `eeb1e23aeb45734e311eceee11f195f38bc121ba` (WebMessageListener), `8ed77cc4a67bc926a6b361e7d8580ae130c95245` / `141d4b30b641cc1e2e858b7258e4aa7690e6f4df` (Atlas origin isolation), and `9e206c7fbdb52ecad6d524a899b2b0374e255b34` (restored complete action handlers). Final CI verification is pending.
- Do not call this project release-ready until all P0/P1 items, required device tests and the release checklist are complete.


## Requirement-by-requirement ledger

This ledger decomposes the normative bullets, table rows and acceptance statements in the 15-page PDF into individual checks. "Partial" means some source exists but the full acceptance condition is not yet evidenced.

### Page 2 — receiving-AI workflow
- P2.01 Preserve the existing app; do not rewrite it: **Implemented** — changes are incremental on the existing branch.
- P2.02 Contract-first shared models, naming, events, navigation and tokens: **Partial** — common contracts/tokens exist; complete freeze/review record is missing.
- P2.03 Do not invent requirements; flag ambiguity: **Implemented as process** — unresolved items are recorded in this audit.
- P2.04 Demo/sample data visibly labelled and isolated from real records: **Partial** — `is_demo` and demo-aware analytics exist; cross-module regression remains.
- P2.05 Module ownership; no unrelated module edits: **Partial** — module folders/DAOs exist; foundation changes still span shared shell/database as expected.
- P2.06 Runnable source, dependencies, setup, permissions and tests: **Partial** — Gradle/CI exist; per-module setup guides are incomplete.
- P2.07 Evidence from actual builds/tests, not screenshots: **Implemented in CI practice** — Actions build, package checks and test runs are recorded.
- P2.08 Stage 1 inventory with no overwrite: **Implemented** — original assets and branch baseline preserved.
- P2.09 Stage 2 contracts frozen: **Partial**.
- P2.10 Stage 3 independently building/tested modules: **Partial**.
- P2.11 Stage 4 integration tests/no duplicate sources of truth: **Partial**.
- P2.12 Stage 5 device validation: **Partial** — owner-reported OPPO test exists; this audit did not control the physical device.
- P2.13 Stage 6 release candidate/checklist: **Not complete**.

### Page 3 — preservation and local data
- P3.01 Keep original `FitStep_v26.html` unchanged: **Implemented** — preserved as `legacy_v26.html`.
- P3.02 Retain Kotlin/WebView package `com.fitstep.app`: **Implemented**.
- P3.03 Main UI served from Android assets `index.html`: **Implemented**.
- P3.04 Keep large Atlas GLBs outside the main HTML bundle: **Implemented** — model files remain separate assets; **hosting changed** to an offline local origin.
- P3.05 Depend on the specified Netlify Atlas only after availability verification: **Changed** — app now uses bundled local Atlas; it no longer depends on Netlify availability.
- P3.06 Physical Activity permission and phone step counter: **Implemented**; reboot/vendor reliability verification pending.
- P3.07 Audit real code instead of assuming features: **Implemented** — this audit maps source and tests.
- P3.08 Git baseline/full backup before edits: **Implemented** — working branch baseline and source artifact retained.
- P3.09 Original V26 file unchanged: **Implemented**.
- P3.10 Inventory all HTML IDs, localStorage keys, data shapes, event handlers and screens: **Partial** — migration and bridge were inspected; a complete machine-readable UI inventory is not yet maintained.
- P3.11 Preserve sample/demo labels and dates: **Partial** — schema and migration tests cover representative records.
- P3.12 Do not delete/rename existing project files without approval: **Implemented for existing app files** — only a temporary workflow created during PDF retrieval was removed.
- P3.13 Room/SQLite primary; localStorage only UI preferences/temporary state: **Implemented in current UI**.

### Page 4 — product principles and feature scope
- P4.01 Offline-first core: **Implemented in architecture**; full offline screen-by-screen regression pending.
- P4.02 Private by default/no automatic cloud upload: **Implemented** — social is local-only and no backend is configured.
- P4.03 Source-labelled measurements and no fabricated missing data: **Partial** — source/confidence fields and estimates are labelled; full module audit pending.
- P4.04 Adaptive goals require user approval: **Partial** — hydration approval flow exists; verify every goal type.
- P4.05 Retain history and analytics: **Partial** — Room history exists; archive UX and retention regression pending.
- P4.06 Modular architecture/contracts: **Partial**.
- P4.07 Premium design plus accessibility: **Partial** — tokens, themes and touch styling exist; formal accessibility audit pending.
- P4.08 Graceful degradation for missing hardware/permissions/network: **Partial** — manual steps, timer-only running, local Atlas and offline storage exist; all denial states need tests.
- P4.09 Activity: automatic phone step counting: **Implemented**.
- P4.10 Activity: background tracking/reboot: **Partial; source implemented** — foreground service plus permission/sensor-gated boot restart; device validation pending.
- P4.11 Activity: calibration, active minutes/intensity, goals and history: **Partial** — calibration/goals/history exist; intensity and active-minute accuracy need review.
- P4.12 Activity: measured vs estimated distance and deduplicated calories: **Implemented in calculation/display logic**; regression pending.
- P4.13 Running: timer-first sessions and category selection: **Implemented**.
- P4.14 Running: 3–5 second GPS, filtering, gaps and moving pace: **Implemented in source**; physical GPS verification pending.
- P4.15 Running: Dash numbering, records and stamina/workload trends: **Implemented in source**; broader regression pending.
- P4.16 Sleep: automatic phone estimates and manual correction: **Partial; source implemented** — opt-in local screen-inactivity tracker, delayed confirmation, wake-time bounds and correction path exist; false-positive/device tests pending.
- P4.17 Sleep: overnight-only, wake-date assignment and interruption indicators: **Implemented in core logic**; consistency insight UX partial.
- P4.18 Hydration: plain-water manual logging: **Implemented**.
- P4.19 Hydration: adaptive target approval and contextual reminders: **Partial** — adaptive approval and quiet-hour/frequency controls exist; contextual categories need verification.
- P4.20 Nutrition: Indian food education/meal guidance: **Partial**.
- P4.21 Nutrition: verified nutrient data and source/confidence: **Partial** — seed values are visibly unverified. IFCT 2017 requires prior written permission for electronic product reproduction; do not embed without permission.
- P4.22 Nutrition: activity-calorie estimates and no double counting: **Implemented in logic**; regression pending.
- P4.23 Anatomy: rotate muscular/skeletal models and regional education: **Implemented**.
- P4.24 Anatomy: male/female model selection: **Not implemented** — only one base model is packaged; no fake selector added.
- P4.25 Anatomy: no diagnosis claims: **Implemented** — educational disclaimer present.
- P4.26 Achievements: milestones, PRs, badges, flexible streaks and weekly challenges: **Implemented in source**; overtraining-safety review pending.
- P4.27 Friends/accounts/leaderboards: **Deferred by specification** — backend is not configured and offline simulation is prohibited.
- P4.28 Feedback: local bug/feature/rating/comments/status: **Partial** — local capture/status exists; remote status tracking requires backend.
- P4.29 Online accounts/friends/sync must not be faked: **Implemented** — current social status explicitly reports local-only mode.

### Page 5 — architecture and ownership
- P5.01 Android shell owns lifecycle/permissions/notifications/navigation/foreground services: **Implemented**.
- P5.02 WebView is presentation, not a second persistent record store: **Implemented in current UI/bridge design**.
- P5.03 Kotlin owns sensors/GPS/OS notifications/device checks: **Implemented**.
- P5.04 Shared contracts own IDs/timestamps/provenance/validation/events: **Partial** — common contracts exist, full contract review missing.
- P5.05 Room repositories/transactions/migrations: **Implemented**.
- P5.06 Analytics derive from source records: **Implemented in architecture**; reconciliation coverage partial.
- P5.07 Backup/restore with integrity and safe merge: **Implemented in source; verification pending** — all-table transactional v2, SHA-256, legacy v1, duplicate merge, Keystore snapshots and restore control.
- P5.08 Online services only after backend/privacy/threat-model approval: **Deferred by specification**.
- P5.09 Module ownership boundaries: **Mostly implemented** — dedicated folders/repositories exist; verify every public contract and test.

### Page 6 — shared contracts and integrity
- P6.01 Stable unique IDs: **Implemented**.
- P6.02 Explicit record type/category: **Partial** — common entities use record types; some child/event tables are narrower.
- P6.03 Exact timestamps and timezone context: **Implemented in primary records**.
- P6.04 Explicit local-date grouping: **Implemented**.
- P6.05 Source provenance: **Implemented in primary records**.
- P6.06 Confidence/quality indicators: **Partial**.
- P6.07 Schema version: **Implemented**.
- P6.08 Created/updated audit timestamps: **Implemented in primary records**.
- P6.09 Explicit demo flag: **Implemented in primary records**.
- P6.10 Soft-delete timestamp: **Implemented where Recycle Bin applies**.
- P6.11 Steps/running/water/calories/weekly activity use local calendar date: **Implemented in date conventions**.
- P6.12 Sleep uses wake-up date: **Implemented**.
- P6.13 Preserve exact timestamps and timezone offset: **Implemented in primary record models**.
- P6.14 Rolling seven-day view retains older history/archive: **Partial** — rolling summaries exist; complete archive UX needs verification.
- P6.15 Rolling 7-day and Monday–Sunday views: **Implemented in analytics options**.
- P6.16 Running session contract fields: **Implemented in entity/schema**.
- P6.17 Running lifecycle Start → Finish only/no pause-resume: **Implemented**.
- P6.18 GPS loss records gap/no interpolated distance: **Implemented in repository/engine tests**.
- P6.19 App-kill active-session restore: **Partial; source improved** — sticky restart and app relaunch reattach to ACTIVE session; device test pending.
- P6.20 Reboot interruption requires user choice: **Implemented in receiver/repository/UI flow**; device test pending.
- P6.21 Dash numbering chronological per local day: **Implemented in repository**.
- P6.22 Correctable manual details and separate correction records: **Partial** — correction records/APIs exist; verify every module preserves original evidence.
- P6.23 Recycle Bin 30 days: **Implemented in data layer**; scheduled purge timing/UX verification pending.
- P6.24 Analytics exclude deleted records and avoid overlaps: **Implemented in calculation paths**; full cross-module regression pending.
- P6.25 Suspicious readings flagged/preserved: **Implemented in core logic**; review UI partial.

### Page 7 — accuracy and privacy rules
- P7.01 Phone-only at launch/no wearable dependency: **Implemented**.
- P7.02 Background step tracking with permission/sensor/battery/reboot degradation: **Partial** — permission/sensor checks and boot restart exist; OEM battery/device testing pending.
- P7.03 Never fabricate missed intervals: **Implemented in calculation logic**.
- P7.04 GPS distance measured vs steps distance estimated: **Implemented in source labels/UI**.
- P7.05 Calories labelled estimates and overlapping running/steps deduplicated: **Implemented in logic**.
- P7.06 GPS sampling 3–5 seconds: **Implemented in service constant**; device cadence pending.
- P7.07 Filter inaccurate points/implausible jumps and preserve quality markers: **Implemented in engine**.
- P7.08 Moving pace excludes stationary time; elapsed time separate: **Implemented**.
- P7.09 Motion sensors support stop/movement detection: **Implemented in service**; device accuracy pending.
- P7.10 No elevation tracking: **Implemented**.
- P7.11 Timer-only runs cannot set GPS distance/pace records: **Implemented in logic**.
- P7.12 Sleep overnight primary analytics; naps excluded; estimates labelled: **Implemented in logic**.
- P7.13 Hydration total includes plain water only: **Implemented and unit-tested**.
- P7.14 Adaptive water/sleep/step/running goals require approval: **Partial** — verify approval flow for each module.
- P7.15 Central reminders with quiet hours/priorities/frequency/preferences: **Partial** — central notification manager exists; all reminder categories not fully integrated.
- P7.16 Nutrition traceable verified dataset; unverified clearly marked: **Partial** — current seed is marked unverified; licensed verified data not embedded.
- P7.17 No automatic social sharing: **Implemented in local policy**.
- P7.18 GPS route visibility separate/revocable: **Implemented in local permissions model**; backend enforcement deferred.
- P7.19 Manual values cannot qualify as sensor evidence for GPS leaderboards: **Not applicable yet** — no online leaderboard exists.
- P7.20 Suspicious GPS data flagged, not deleted: **Implemented in source**.
- P7.21 Friendship end revokes access but retains original history: **Local model supports revocation; online behaviour deferred**.

### Pages 8–9 — approved design system
- P8.01 Premium hybrid identity: **Implemented in direction/tokens**.
- P8.02 Custom multi-colour semantic system: **Implemented in tokens**; contrast audit pending.
- P8.03 Layered surfaces/cards/borders/shadows: **Implemented in current UI**.
- P8.04 Geometric sans-serif/readable numeric hierarchy: **Partial** — typography hierarchy exists; font availability/accessibility review pending.
- P8.05 Bold filled icon family: **Partial** — navigation icons exist; consistent icon audit pending.
- P8.06 Rings/bars/charts/achievement visuals: **Partial** — rings/progress/charts exist; full system coverage incomplete.
- P8.07 Subtle premium animations: **Partial** — transitions/motion tokens exist; reduced-motion verification pending.
- P8.08 Rounded premium cards: **Implemented**.
- P8.09 Unified premium + module-specific expression: **Implemented in visual direction**.
- P9.01 Central tokens for colour/type/spacing/radius/elevation/icons/motion: **Partial** — colour/type/motion tokens exist; verify all CSS values use them.
- P9.02 Module-specific layout while recognisably FitStep: **Implemented in direction**.
- P9.03 Personalised dashboard with progress/actions/insights: **Partial** — dashboard cards exist; card rearrangement not implemented.
- P9.04 Optional dashboard card rearrangement: **Not implemented**.
- P9.05 Bottom navigation + secondary menu: **Implemented**.
- P9.06 Rounded cards/not every screen dense grid: **Implemented in current UI**.
- P9.07 Bold filled icons/illustrations only when useful: **Partial** — nav icons present; full icon audit pending.
- P9.08 Light/dark mode, responsive layouts, contrast and touch targets: **Partial** — theme/responsive CSS and touch sizing exist; formal contrast/assistive-tech audit pending.
- P9.09 Reduced-motion support: **Implemented in CSS direction**; device preference verification pending.
- P9.10 English launch and centralised strings: **Partial** — English UI exists; strings remain largely inline rather than fully centralised.

### Page 10 — Android, security and privacy
- P10.01 Kotlin owns sensors/GPS/notifications/permissions/FGS: **Implemented**.
- P10.02 Narrow validated WebView bridge: **Implemented in source** — action allowlist, versioned envelope, payload limit, origin-restricted WebMessageListener and isolated Atlas origin.
- P10.03 Android-supported background patterns/FGS declarations: **Implemented in source**; target-API/device checks pending.
- P10.04 In-context permission explanations: **Partial** — permission launcher exists; verify every rationale.
- P10.05 Graceful sensor fallback: **Implemented in source**; device test pending.
- P10.06 Actual target-phone/current-Android tests: **Partial** — owner reports OPPO A9 Android 11 Atlas test; this audit cannot independently operate the device.
- P10.07 Private local-first/no cloud by default: **Implemented**.
- P10.08 Protect local storage/sensitive settings/Keystore secrets: **Partial** — automatic backups use Android Keystore AES-GCM and PIN hashes are salted; Room DB is not encrypted at rest.
- P10.09 Secure backend/auth/transport for online features: **Deferred by specification**.
- P10.10 Optional PIN/biometric app lock: **Implemented in source/UI**; lifecycle/biometric device test pending.
- P10.11 Account deletion/export/local retention choice: **Not implemented for online accounts** — no account backend exists; local manual export is available.
- P10.12 Diagnostics separate and local-only by default: **Implemented in current local feedback store**.
- P10.13 Activity sensor denied: **Partial** — manual activity entry exists; device permission-denial test pending.
- P10.14 Location denied: **Implemented** — timer-only run path, no GPS distance/pace.
- P10.15 Notifications denied: **Partial** — tracking remains; in-app reminder status needs verification.
- P10.16 Network unavailable: **Implemented in architecture** — local core and bundled Atlas; full offline regression pending.
- P10.17 Biometrics unavailable: **Implemented** — PIN fallback.
- P10.18 Atlas unavailable/retry state: **Implemented in UI**; offline bundle now reduces network dependency.

### Page 11 — roadmap, tests and definition of done
- P11.01 Foundation inventory/contracts/schema/tokens: **Partial** — inventory/audit done; contract freeze and migration approval documentation incomplete.
- P11.02 Data migration/backup/restore/Recycle Bin/recovery logs: **Partial** — migration, Recycle Bin and new backup code exist; emulator acceptance pending.
- P11.03 Core tracking/recovery: **Partial** — implementation exists; target-device recovery testing pending.
- P11.04 Wellness source labels/day grouping/reminder limits: **Partial** — implemented in part; verified nutrition dataset blocked by licensing.
- P11.05 Insights derived totals/goal approval: **Partial** — engines exist; full reconciliation and cross-module approval tests pending.
- P11.06 Atlas/navigation/design/onboarding/accessibility: **Partial** — Atlas and navigation exist; accessibility/onboarding acceptance incomplete.
- P11.07 Online backend/threat model/consent/revocation: **Deferred by specification**.
- P11.08 Release regression/security/performance/docs: **Not complete**.
- P11.09 Calculation/date/pace/filter/goal/data-validation unit tests: **Partial** — existing suite and new bridge policy tests; broader coverage pending.
- P11.10 Every module repository/state/error/loading/permission/offline tests: **Partial**.
- P11.11 Shared contract/navigation/notifications/database/cross-module integration tests: **Partial**.
- P11.12 Migration tests across supported schemas/demo preservation: **Partial** — existing migration instrumentation tests; all historical schema paths need review.
- P11.13 Force-stop/process death/reboot/GPS/sensor/permission/low-storage recovery tests: **Partial** — tests/source paths exist; target device acceptance pending.
- P11.14 Backup duplicate/conflict/corrupt archive tests: **Partial** — duplicate/tamper tests added; emulator execution pending.
- P11.15 Real-device battery/background/touch/performance: **Not complete in this audit**.
- P11.16 Security bridge/local data/sharing/account deletion tests: **Partial** — bridge origin and PIN tests added; DB encryption/backend deletion not implemented.
- P11.17 Definition of done (traceability/no fabricated data/no data loss/tests/accessibility/docs): **Not met yet** — several P0/P1 and external prerequisites remain.

### Pages 12–13 — reusable assignment and folder template
- P12.01 Module scope/inclusions/exclusions explicit: **Partial** — module folders exist; not every module has a formal assignment doc.
- P12.02 Shared contracts and approval before coding: **Partial**.
- P12.03 File ownership restrictions: **Mostly implemented** in module folder structure.
- P12.04 Complete source/dependencies/entities/DAOs/repos/UI/states/tests/setup/limitations/integration guide: **Partial** — source and tests exist; per-module docs and full UI state coverage incomplete.
- P12.05 Folder pattern ui/domain/data/contracts/tests/docs: **Partial** — several modules follow it; not every module has every folder/document.

### Pages 14–15 — decision record and unresolved approvals
- P14.92–100 Approved design decisions: **Mostly implemented** in current tokens/UI; formal contrast and motion verification pending.
- P14.01 Room primary/localStorage UI only: **Implemented**.
- P14.02 Rolling seven-day views retain history: **Partial** — analytics exist; archive UX needs verification.
- P14.03 Sleep wake-date/activity local-date grouping: **Implemented**.
- P14.04 Phone-only current scope/no wearable: **Implemented**.
- P14.05 Offline-first core; online features need approval: **Implemented**.
- P14.06 Local automatic backups + manual export + smart merge/integrity: **Implemented in source; emulator verification pending**.
- P14.07 30-day Recycle Bin: **Implemented in data layer**.
- P14.08 No running pause/resume; GPS gaps; no invented distance: **Implemented**.
- P14.09 User-approved adaptive goals: **Partial** — confirm every goal module.
- P14.10 No automatic friend sharing/manual granular permission: **Implemented in local policy**.
- P14.11 Target/min SDK and current FGS/notification rules: **Chosen in source (min 23/target 35); full compatibility validation pending**.
- P14.12 Exact Room schema/migrations/export format: **Implemented in source; schema and migration audit not fully signed off**.
- P14.13 Step baseline/reboot feasibility: **Implemented in source; OEM/device test pending**.
- P14.14 GPS thresholds/filter/pace calculations: **Implemented in source; empirical tuning/device test pending**.
- P14.15 Sleep estimation method/limitations: **Implemented as opt-in low-confidence screen-inactivity estimate; false-positive testing pending**.
- P14.16 Backup encryption/format/conflict rules: **Implemented in source** — SHA-256, v1/v2 formats, passphrase AES-GCM manual export, Android Keystore AES-GCM local snapshots, smart merge; emulator tests pending.
- P14.17 Backend/threat model: **Deferred by specification**.
- P14.18 Final colour HEX/contrast/font/motion: **Partial** — tokens exist; accessibility audit pending.
- P14.19 Atlas communication contract if exchange needed: **Not required for current read-only Atlas**; no data exchange is implemented.
- P15.01 One product/independent modules/preserve project/contracts/incremental verification: **Partially implemented** — branch remains existing source and the audit records outstanding gates.
