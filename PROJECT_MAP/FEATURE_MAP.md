# Feature map and protection status

**Android source of truth:** private repository alokkumar192008/FitStep-Android-v4.  
**Source baseline inspected:** work/expand-v4-source at a05353a6baeae36bbe9ba0ffd66a1bebd2dcc627 (2027-01-02).  
**Android main:** 9544e555544b7562b557a9b0a875df9bf01b1e6d.  
Paths below are relative to the Android repository unless otherwise stated.

This map is a navigation and traceability index, not proof of complete product acceptance. The more detailed module/data-flow/test inventory is in the private Android repository at docs/ARCHITECTURE_FEATURE_INVENTORY.md. Feature requirements remain controlled by the original FTDOC-046 and the preserved Library source records.

The machine-readable REGISTRY/FEATURES.yml currently indexes 17 feature areas against the inspected Android development source. All are intentionally marked inventory_status: in_progress until requirement-level acceptance is evidenced; an empty test_paths list means no dedicated named regression test was located, not that the feature has passed. The feature registry is a source-navigation aid and must not be used as a release acceptance claim.

## Feature areas

| Area | Main source paths | Regression-test anchors | Status / acceptance |
|---|---|---|---|
| Home / navigation / accessibility | android/app/src/main/assets/index.html; android/app/src/main/assets/design/tokens.css; android/app/src/main/java/com/fitstep/app/MainActivity.kt | HomeAccessibilityBaselineTest | Scoped Home accessibility baseline merged; no whole-app WCAG or physical TalkBack certification |
| Profile / measurements / goals | android/app/src/main/java/com/fitstep/app/modules/profile/; android/app/src/main/java/com/fitstep/app/core/database/ | Profile and shared database tests | Room-backed; confirm requirements and test coverage before further changes |
| Activity / step counter | android/app/src/main/java/com/fitstep/app/modules/activity/ | StepAndCalorieDeduplicationTest; DateTimeConventionsTest | Sensor continuity, OEM background behavior and device acceptance remain open |
| Running / GPS | android/app/src/main/java/com/fitstep/app/modules/running/ | RunningGpsFilterAndGapTest; StaminaAndPaceTest | GPS gaps/filter logic tested; permissions/process death/battery/device acceptance remain open |
| Sleep | android/app/src/main/java/com/fitstep/app/modules/sleep/ | SleepNapsAndInactivityTest | Inactivity estimator is an estimate; false-positive/battery acceptance remains open |
| Hydration | android/app/src/main/java/com/fitstep/app/modules/hydration/ | HydrationGoalAndBridgeSecurityTest | Reminder timing/notification permissions require device validation |
| Nutrition | android/app/src/main/java/com/fitstep/app/modules/nutrition/ | NutritionCatalogStructureTest; ProfileMealSuggestionTest | **Protected**. Seeded values are unverified estimates; data rights and source attribution require owner/legal decision |
| Anatomy Atlas | anatomy-source/fitstep-anatomy/; android/app/src/main/java/com/fitstep/app/modules/anatomy/ | AnatomyAtlasFullscreenLayoutTest; AnatomyAtlasOfflinePackagingTest | **Protected**. Five maintained source files and two models were preserved through the v1.0 move; physical render acceptance remains open |
| Analytics | android/app/src/main/java/com/fitstep/app/modules/analytics/ | AnalyticsAggregateTotalsTest | Derive from canonical repositories/DAOs; avoid duplicate persistent totals |
| Achievements / challenges | android/app/src/main/java/com/fitstep/app/modules/achievements/ | Domain and repository tests | Existing code mapped; full original requirement acceptance remains in progress |
| Social | android/app/src/main/java/com/fitstep/app/modules/social/ | SocialPrivacyAndChallengesTest | Local-first/local-only until backend, consent, privacy and owner decisions |
| Feedback | android/app/src/main/java/com/fitstep/app/modules/feedback/ | Bridge/security and repository tests | Local-first/local-only; online service not asserted |
| Strength catalogue | android/app/src/main/java/com/fitstep/app/modules/strength/domain/StrengthWorkoutCatalog.kt | StrengthWorkoutCatalogTest | Catalogue exists; full dedicated strength-plan feature remains a product gap |
| Backup / restore | android/app/src/main/java/com/fitstep/app/core/backup/ | Backup/restore instrumentation and integrity tests | Explicit table allowlist and encrypted backup snapshots; live Room database encryption at rest is open |
| Legacy migration | android/app/src/main/java/com/fitstep/app/core/migration/LegacyV26Migrator.kt | Migration instrumentation and preservation tests | Preserve IDs, timestamps, provenance and demo flags; recovery/device matrix still required |
| App security / lock | android/app/src/main/java/com/fitstep/app/core/security/; Android manifest | App-lock and bridge security tests | PIN/biometric lock and bridge policy are mapped; threat-model and Room encryption work require separate approval |
| Notifications / boot recovery | android/app/src/main/java/com/fitstep/app/ and modules/*/service/ | Service/notification instrumentation | Physical reboot, permission, process restart and OEM background behavior remain open |

## Protected feature rules

### Anatomy Atlas

Maintained source:
- anatomy-source/fitstep-anatomy/ATTRIBUTION.md
- anatomy-source/fitstep-anatomy/index.html
- anatomy-source/fitstep-anatomy/viewer.js
- anatomy-source/fitstep-anatomy/models/muscular.glb
- anatomy-source/fitstep-anatomy/models/skeletal.glb

Android config: android/app/src/main/java/com/fitstep/app/modules/anatomy/contracts/AnatomyAtlasConfig.kt. Regression tests: AnatomyAtlasFullscreenLayoutTest and AnatomyAtlasOfflinePackagingTest.

FIT-003 records exact original model blob IDs/SHA-256 and confirms all five Atlas source blobs were preserved through the v1.0 layout move. There is one standard adult base model; no sex-specific variant selector is evidenced. Do not change models/viewer/dictionaries/fullscreen/offline packaging without exact requirement review and explicit authorization.

### Nutrition

Core paths:
- android/app/src/main/java/com/fitstep/app/modules/nutrition/data/IndianFoodCatalogSeed.kt
- NutritionDao.kt, NutritionEntities.kt, NutritionRepository.kt
- android/app/src/main/java/com/fitstep/app/modules/nutrition/domain/NutritionEngine.kt
- ProfileMealSuggestion.kt

Regression tests: NutritionCatalogStructureTest and ProfileMealSuggestionTest.

FIT-003 confirms six Nutrition source files were preserved through the v1.0 layout move. Seed values are explicitly unverified estimates. Do not reproduce IFCT 2017 data without written rights/licensing; no Nutrition source/data/calculation changes are authorized in FIT-008.

## Shared architecture boundaries

- Room database: FitStepDatabase.kt; schema version 3; explicit migrations 1→2 and 2→3. New entities require coordinated backup/restore treatment and tests.
- Secure native bridge: AndroidX WebMessageListener; exact origin/main-frame allowlist in BridgeOriginPolicy.kt and BridgeWebMessageRegistrar.kt. Atlas runs on a separate origin, not trusted for native commands.
- Application composition: FitStepApplication.kt; Activity/WebView host: MainActivity.kt.
- Original requirements: Library FTDOC-046 controls; FTDOC-008 is a derived interpretation and cannot silently override it.
- Build and app data remain private in FitStep-Android-v4; Parent Project stores source pointers, not copied private app code or binaries.

## Open product-level acceptance

Physical OPPO A9 / Android 11 validation, broader device/OS matrix, whole-app accessibility/TalkBack, production signing, database encryption at rest, Nutrition verification/licensing, online backend contracts and full release QA remain open. Emulator CI and source maps are not substitutes for these acceptance gates.
