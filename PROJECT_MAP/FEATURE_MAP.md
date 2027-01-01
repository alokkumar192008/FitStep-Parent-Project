# Feature map and protection status

This map identifies protected areas known from the project owner's instructions and links their exact current source/test locations. Paths are relative to the private Android repository `alokkumar192008/FitStep-Android-v4`, source head `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`.

| Feature ID | Area | Protection | Inventory status | Source of truth |
|---|---|---|---|---|
| FIT-FEAT-ATLAS | Anatomy Atlas | Protected: no silent removal, replacement or behavior regression | In progress; source/model/test locations mapped | Android repository and FTDOC-046 |
| FIT-FEAT-NUTRITION | Nutrition | Protected: preserve existing nutrition data and functionality | In progress; source/data/test locations mapped | Android repository and FTDOC-046 |

## Rules

Before changing any feature, inspect its original requirements, implementation, data ownership, dependencies, UI, tests, known issues and prior decisions. The paths below are navigation records, not permission to modify protected areas.

## FIT-003 — Anatomy Atlas exact inventory

Maintained Atlas source:
- `anatomy-source/fitstep-anatomy/ATTRIBUTION.md`
- `anatomy-source/fitstep-anatomy/index.html`
- `anatomy-source/fitstep-anatomy/viewer.js`
- `anatomy-source/fitstep-anatomy/models/muscular.glb`
- `anatomy-source/fitstep-anatomy/models/skeletal.glb`

Android integration/configuration:
- `android/app/src/main/java/com/fitstep/app/modules/anatomy/contracts/AnatomyAtlasConfig.kt`
- The config identifies the app-intercepted offline URL `https://fitstep-atlas.local/assets/fitstep-anatomy/index.html`; it is not a public internet server.
- The build workflow bundles the maintained viewer and both GLB model files into the APK. The v1.0 preview artifact was inspected and contains the viewer and both model assets.

Regression tests:
- `android/app/src/test/java/com/fitstep/app/AnatomyAtlasFullscreenLayoutTest.kt`
- `android/app/src/test/java/com/fitstep/app/AnatomyAtlasOfflinePackagingTest.kt`

Preservation evidence:
- FIT-002 records the two protected model pointers as FTDOC-048 (muscular.glb) and FTDOC-049 (skeletal.glb), with exact private-source SHA-1/size/SHA-256.
- The v1.0 reorganisation moved all five Atlas source files; all five original source blob IDs were identical at the new paths. Both model bytes remain unchanged.
- Current configuration records one standard adult base model only. There is no male/female model selector; do not imply one exists or invent a variant.
- Physical OPPO A9 / Android 11 acceptance remains unperformed for the current v1.0 candidate.

## FIT-003 — Nutrition exact inventory

Kotlin data and domain files:
- `android/app/src/main/java/com/fitstep/app/modules/nutrition/data/IndianFoodCatalogSeed.kt`
- `android/app/src/main/java/com/fitstep/app/modules/nutrition/data/NutritionDao.kt`
- `android/app/src/main/java/com/fitstep/app/modules/nutrition/data/NutritionEntities.kt`
- `android/app/src/main/java/com/fitstep/app/modules/nutrition/data/NutritionRepository.kt`
- `android/app/src/main/java/com/fitstep/app/modules/nutrition/domain/NutritionEngine.kt`
- `android/app/src/main/java/com/fitstep/app/modules/nutrition/domain/ProfileMealSuggestion.kt`

Regression tests:
- `android/app/src/test/java/com/fitstep/app/NutritionCatalogStructureTest.kt`
- `android/app/src/test/java/com/fitstep/app/ProfileMealSuggestionTest.kt`

Preservation and data quality:
- The v1.0 reorganisation moved all six Nutrition source files; all six original source blob IDs were identical at the new paths. No Nutrition content, data, tests or UI were changed in FIT-003.
- The current seed catalogue values are marked unverified estimates. Do not present them as laboratory-verified nutrients.
- FTDOC-008 records the IFCT 2017 copyright/licensing limitation; do not electronically reproduce that dataset in the app without written permission/licensing.
- Keep feature inventory status `in_progress` until original requirements, full data lineage, tests and acceptance gaps are reviewed.

## FIT-002 source links and protection

- Anatomy Atlas requirement context: original master handoff (FTDOC-046), derived master specification implementation audit (FTDOC-008), architecture/feature inventory (FTDOC-007), and distinct source-attribution records (FTDOC-016 and FTDOC-045).
- Nutrition requirement context: FTDOC-046, FTDOC-008, nutrition import format (FTDOC-022), and integration register (FTDOC-021).
- FTDOC-008 is a derived interpretation, not the controlling source. Where it conflicts with FTDOC-046, preserve the discrepancy and escalate for owner decision.
