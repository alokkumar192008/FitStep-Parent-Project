# FitStep repository guide

Read this file and `docs/PROJECT_PROGRESS.md` before substantial changes.

## Where the real project lives

- **Android app:** `android/` — open this folder in Android Studio. It is the active Kotlin/Gradle project.
- **Anatomy Atlas source:** `anatomy-source/fitstep-anatomy/` — source bundled into the APK by CI.
- **Current docs:** `docs/`.
- **Historical material:** `archive/` — preserved references, not the active project.
- **AI-agent roles:** `.agents/` and `docs/agent-team/`.

HTML files under `android/app/src/main/assets/` are embedded screens and migration assets used by the Android app's WebView. They are not standalone installable apps. Do not move or rename them without checking the Kotlin asset loader and tests. The V26 baseline in `archive/` is preserved for reference/migration.

## Product safety

- Preserve Anatomy Atlas behavior, models, viewer, offline assets and anatomy data unless the user explicitly asks for changes there.
- Preserve nutrition records, catalogue data, calculations and provenance unless the user explicitly asks for changes there.
- Persistent fitness records belong in Room repositories/DAOs. Do not create duplicate profile stores or fabricated measurements.
- Follow the controlling master specification linked from the root README.
- Distinguish measured values from estimates, and local-only functionality from server-backed functionality.

## Branch and recovery rules

- Read the progress ledger, branch, HEAD, recent commits and relevant Actions before editing.
- Use `work/expand-v4-source` as the development base. Create a task branch from it and open a pull request back to it.
- Keep `main` unchanged unless the user specifically requests a release/merge. Do not force-push or overwrite another contributor's work.
- Preserve existing files and history. For reorganizations, prefer moves/renames; do not discard source data.
- Record test commands and outcomes. Emulator tests do not replace physical-device checks.

## Version policy

Follow `docs/VERSIONING.md`: X increases for new features; Y increases for fixes to existing functionality; always include both numbers; APK name is exactly `FitStep_vX.Y.apk`. Android `versionCode` remains monotonically increasing and independent of X.Y.

## Build and verification

Open `android/` in Android Studio or run the Gradle wrapper there. See `android/README.md` for commands and the Atlas asset preparation step. The automated preview build packages the Atlas source, runs JVM tests, assembles APKs, verifies package contents and uploads `FitStep_vX.Y.apk`.

Never claim a build, emulator test, device test, signing operation or upload succeeded until its result is visible in GitHub Actions or the corresponding tool output.
