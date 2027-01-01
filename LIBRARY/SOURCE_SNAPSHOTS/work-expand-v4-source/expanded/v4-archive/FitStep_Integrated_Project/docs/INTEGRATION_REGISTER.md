# FitStep Module Integration Register (v2.1.0-extended)

| Module | Package | Version | Public Interfaces / Bridge Actions | Status |
| :--- | :--- | :--- | :--- | :--- |
| 0. Shared Foundation & AI 2 Host | `com.fitstep.app.core.*` | 2.1.0 | `FitStepDatabase` (v2), `FitStepMigrations.MIGRATION_1_2`, `FitStepJsBridge` (57 actions), `Ai2IntegrationRegistry`, `BackupManager`, `LegacyV26Migrator` | Implemented; compile NOT RUN |
| A. Running, GPS & Stamina | `modules.running.*` | 2.1.0 | `RunningRepository`, `RunningEngine` (moving vs elapsed pace, stamina load), `RunningForegroundService` (GPS + step detector) | Implemented; JUnit written, NOT RUN |
| B. Activity & Steps | `modules.activity.*` | 2.1.0 | `ActivityRepository` (type/intensity sessions, stride calibration, audited corrections), `StepCalculator`, `StepTrackingForegroundService` | Implemented; JUnit written, NOT RUN |
| C. Sleep & Recovery | `modules.sleep.*` | 2.1.0 | `SleepRepository` (overnight + separate naps), `SleepAnalyticsEngine`, `PhoneInactivitySleepEstimator` | Implemented; JUnit written, NOT RUN |
| D. Hydration | `modules.hydration.*` | 2.1.0 | `HydrationRepository` (undo, goal edit, adaptive PENDING), `HydrationEngine`, `HydrationReminderWorker` | Implemented; JUnit written, NOT RUN |
| E. Nutrition & Food Explorer | `modules.nutrition.*` | 2.1.0 | `NutritionRepository` (search, detail, JSON import), `IndianFoodCatalogSeed` (41 items, 6 categories), `NutritionEngine` | Implemented; JUnit written, NOT RUN |
| F. Friends & Social | `modules.social.*` | 2.1.0 | `SocialLocalRepository` (username, private codes, manual approval, block/report, explicit GPS consent; offline honest stub) | Implemented; JUnit + AndroidTest written, NOT RUN |
| G. Achievements & Challenges | `modules.achievements.*` | 2.1.0 | `AchievementEngine` (PRs, flexible streaks, <=+10% adaptive weekly challenges, demo isolation) | Implemented; JUnit written, NOT RUN |
| H. Analytics & Insights | `modules.analytics.*` | 2.1.0 | `AnalyticsEngine` (null-safe missing data, 7d/Mon–Sun/30d, prior-window delta, CSV export) | Implemented; compile NOT RUN |
| Anatomy Atlas & Feedback | `modules.anatomy.*`, `modules.feedback.*` | 2.1.0 | Read-only HTTPS `AnatomyAtlasConfig` + preserved GLB bundle; local-first `FeedbackRepository` | Implemented; GLBs verified |
