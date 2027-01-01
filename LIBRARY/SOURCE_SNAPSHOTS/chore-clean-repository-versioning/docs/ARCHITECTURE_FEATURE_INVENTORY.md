# FitStep architecture and feature inventory

**Reviewed:** 28 December 2026  
**Controlling requirements:** `FitStep_Master_AI_Handoff_Specification (1).pdf` on `main`, 15 pages, Decisions 1–100.  
**Development branch:** `work/expand-v4-source` (master-spec branch remains untouched).

## Repository and preservation inventory

- Active Android project: native Kotlin/Gradle project at `android/` (open this folder in Android Studio). Its WebView-rendered screens are embedded app assets under `android/app/src/main/assets/`; they are not a separate installable HTML app. The Anatomy Atlas source used by the build lives in `anatomy-source/fitstep-anatomy/`.
- Active V4 shell: `app/src/main/assets/index.html`; 14 screens before this phase (Home, Analytics, Anatomy, More, Activity, Running, Sleep, Hydration, Nutrition, Achievements, Social, Feedback, Recycle Bin and Settings).
- Preserved V26 interface: `app/src/main/assets/legacy_v26.html`, about 463 KB / 6,000 lines. It contains setup/profile, daily plan, body measurements, meal diary, food explorer, educational Q&A, flexible streak and tutorial flows. It remains unchanged and is used by legacy migration; it is not a live second app window.
- `baseline/FitStep_v26_original` preserves the original V26 source snapshot. Root `FitStep_v4.zip` remains preserved.
- No separate checked-in `FitStep_v25.html` or separate V25 app project was found in the branch tree. The V25 window mentioned in the request therefore cannot be inspected as a distinct repository file; the actual historical artifacts available are V26 and the active V4 shell.
- Anatomy source/models are separate from the main HTML: muscular and skeletal GLB models, viewer, attribution and source HTML. The APK workflow bundles Three.js locally and copies the model assets into app assets.

## Architecture inventory

| Layer | Current implementation | Ownership / integration rule |
|---|---|---|
| Android shell | Kotlin `MainActivity`, WebViewAssetLoader, permission requests, lifecycle and foreground service coordination | Android permissions, GPS, sensors, notifications and system UI belong here |
| Web UI | One active `index.html`, shared `tokens.css`, controlled `bridge_client.js` | Presentation only; persistent records must not live in localStorage |
| Secure bridge | Origin-restricted WebMessageListener, main-frame allowlist, action allowlist | Add bridge actions with input validation before touching Room |
| Shared persistence | Room `FitStepDatabase`, migrations 1→2→3 | Canonical profile, goals, corrections and body-measurement history |
| Module repositories | Activity, running, sleep, hydration, nutrition, achievements, social, feedback | Each module owns its entities, DAO, domain and public bridge contract |
| Analytics | Cross-module `AnalyticsEngine` reads source DAOs and canonical profile | Charts/summaries are derived views, not independently stored totals |
| Backup | Explicit 24-table allowlist, transactional snapshot, archive integrity checking, automatic encrypted snapshots | Future Room tables must join backup and restore tests |
| Legacy migration | `LegacyV26Migrator` and original HTML state importer | Preserve IDs, dates, source and demo flags where feasible |

## Existing feature inventory

| Feature | Active V4 status | V26 history | Notes |
|---|---|---|---|
| Home dashboard / quick actions | Active | Daily plan / home | Daily steps, water, food and run state |
| Step tracking | Active | Supporting history | Sensor foreground service, manual correction, stride calibration, gaps |
| Activity history | Active | Workout completion diary | Room-backed sessions and source labels |
| Running / GPS / stamina | Active | No equivalent GPS tracker | Timer-first, GPS samples/gaps, pace, run list, stamina |
| Sleep / recovery | Active | Limited planning content | Overnight and naps, corrections, opt-in estimate |
| Hydration | Active | Water guidance | Plain-water log, approved adaptive goal, reminders |
| Nutrition | Active | Meal builder / Indian food explorer | Catalogue, meal log, macros, source-confidence flags |
| Achievements | Active | Flexible streak / milestones | Streak shields, safe capped challenges |
| Anatomy Atlas | Active | No V26 equivalent | Separate 3D GLB viewer, muscular/skeletal/layered systems |
| Social / friends | Local-first | No equivalent | Friend code/consent contracts; no configured backend |
| Feedback | Local-first | No equivalent | Local status until a consented service exists |
| Recycle Bin / security | Active | Backup settings | 30-day recovery, PIN/biometric lock, backup/restore |
| Profile / measurements | Now surfaced in V4 | Setup profile and body history | Canonical Room profile and shared history |
| Central progress | Now surfaced in V4 | Separate histories and graphs | Analytics and measurement charts derive from Room records |
| Structured strength plans | Not yet a dedicated module | Some recommended routines | Next feature phase; do not overload running/step records |

## Shared data model already present

- `user_profile`: single local canonical profile (height, weight, goal, routine, training level, diet, equipment, stride, demo flag).
- `body_measurements`: dated weight, waist, chest, shoulders, biceps, thighs and calves.
- `user_goals`: approved / pending target history.
- `record_corrections`: audited edits separate from sensor evidence.
- Module tables hold steps, activity, runs/routes, sleep, hydration, nutrition, achievements, friends and feedback.
- `AnalyticsEngine` reads module records and the canonical profile; absent records remain null, not fabricated zeroes.
- Persistent fitness data stays in Room; localStorage is for UI preferences and transient state.

## Acceptance checks and integration risks

1. Profile weight feeds calorie estimates; height and weight support a limited BMI-style screening estimate. All modules must read one canonical Room profile.
2. Measurements retain date, UTC timestamps, source, confidence and `is_demo`; demo and real history are not mixed.
3. Graphs query saved history only; no sample points or interpolated measurements.
4. Soft-deleted measurements use Recycle Bin/backup handling.
5. Immersive Atlas hides/restores Android system bars, exits on back, retains the native bridge boundary and uses bundled models offline.
6. Do not merge V26 HTML directly into the active page. Port features via shared contracts and migration so state is not duplicated.
7. Estimates remain labelled; educational content is not a medical diagnosis.


## Strength & Mobility module added in the next feature pass

- Original offline exercise catalogue with equipment-aware templates (bodyweight, basic kit, gym-level where available).
- Plans cover full-body foundation, lower body, core/mobility, upper body and gym full-body patterns.
- Session UI records completed sets, reps and optional external load, elapsed duration and rest timer.
- Completed session data is stored in the existing `workout_completions` Room table as a `STRENGTH_SESSION` record with a structured JSON payload in its notes field. This preserves the existing Room schema and backup table coverage.
- Strength sessions are not treated as habit-streak completion records: the current streak engine only counts `COMPLETED` and `GRACE_SHIELD` kinds. Users must separately mark a habit day where the current habit rules require it.
- Workout history labels set/repetition counts and optional external load volume; no exercise calorie burn is invented.
- Body-measurement soft deletions are now displayed in the existing Recycle Bin listing as recoverable history.


## Legacy workflow consolidation
- The active Home screen no longer navigates to a separate V25 workbook window; Quick Actions route to Profile & Progress and Strength & Mobility within V4.
- Legacy preferences (focus area, workout duration, grain, food budget, diet, equipment and optional medical-safety flag) are surfaced in the canonical Room profile.
- Home now displays a deterministic local meal suggestion from those preferences. It makes no nutrient claims and labels budget as approximate; real food logging remains in Nutrition.
- The legacy HTML and original baseline remain archived and unchanged for previous-user state migration.


## Dashboard and immersive lifecycle polish
- Five Home groups (steps, fuel, recovery, quick actions, and profile-driven guidance) can be moved up/down while Arrange mode is active. The chosen order is stored as a local UI preference only; health data remains in Room.
- Reorder button taps stop propagation so they do not accidentally open the tappable card beneath.
- If Android restores system bars after the app loses focus, `MainActivity` checks the active web screen and re-applies immersive mode only when the Anatomy Atlas is still in fullscreen.
