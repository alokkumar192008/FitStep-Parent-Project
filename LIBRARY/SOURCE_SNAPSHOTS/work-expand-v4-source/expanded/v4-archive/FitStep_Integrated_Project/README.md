# FitStep — Integrated Modular Android Project (v2.0.0-integrated)

Offline-first, privacy-by-default Android fitness, nutrition, sleep, hydration, running, and 3D anatomy application built in accordance with FitStep Master Architecture, Product & Design Handoff Specification v1.0 (Decisions 1–100).

## Directory Structure
- `FitStep/` — Native Kotlin Android shell + Room/SQLite database + modular domain packages + WebView presentation layer.
- `FitStep_3D_Anatomy_Atlas_Fixed/` — Unmodified standalone 3D Anatomy Atlas web bundle (`index.html`, `viewer.js`, `ATTRIBUTION.md`, `models/skeletal.glb`, `models/muscular.glb`).
- `baseline/` — Unmodified byte-identical original project snapshot and `BASELINE_SHA256.txt` for safe rollback.
- `docs/` — Living engineering documentation (`PROJECT_STATUS.md`, `ARCHITECTURE.md`, `INTEGRATION_REGISTER.md`, `CHANGELOG.md`, `TEST_REPORT.md`).

## Build & Verification Commands (JDK 17 + Android SDK 36 required)
```bash
cd FitStep
./gradlew testDebugUnitTest
./gradlew assembleDebug
./gradlew connectedDebugAndroidTest
```
