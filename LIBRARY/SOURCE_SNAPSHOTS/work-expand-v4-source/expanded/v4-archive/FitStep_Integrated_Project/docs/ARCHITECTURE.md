# FitStep System Architecture (v2.1.0-extended)

- **Native Shell:** `MainActivity`, `FitStepApplication`, `StepTrackingForegroundService` (`health`), `RunningForegroundService` (`location` + `TYPE_STEP_DETECTOR`), `HydrationReminderWorker` (`WorkManager`), `BootRecoveryReceiver`, `FitStepNotificationManager`, `AppLockManager`.
- **Canonical Persistence:** Single Room database `FitStepDatabase` (Version 2, 23 entities, 14 DAOs) with explicit non-destructive `MIGRATION_1_2` and exported schema definitions (`1.json`, `2.json`). `localStorage` holds only lightweight UI theme state (`fitstep_ui_theme`) and legacy migration checksum.
- **Controlled Bridge:** `FitStepJsBridge` v1 validates 57 allowlisted actions plus dynamically registered `Ai2BridgeActionHandler` modules via `Ai2IntegrationRegistry` (512 KB cap, zero SQL/filesystem exposure).
- **Anatomy Atlas:** Isolated read-only HTTPS boundary (`rad-trifle-faf497.netlify.app/fitstep-anatomy/`) with unmodified external GLB bundle (`FitStep_3D_Anatomy_Atlas_Fixed/`).
