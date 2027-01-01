# FitStep Android application

This folder is the **active Android Studio / Gradle project**. Open this folder (the one containing `settings.gradle.kts`) in Android Studio.

## What is inside

- `app/src/main/java/` — Kotlin Android application and feature modules.
- `app/src/main/assets/` — embedded WebView screens, scripts/styles and migration assets. These are resources inside the Android app, not a separate app.
- `app/src/main/res/` — Android resources.
- `app/src/test/` — JVM regression tests.
- `app/src/androidTest/` — emulator/device instrumentation tests.
- `app/schemas/` — versioned Room database schemas.
- `gradle/`, `gradlew` — Gradle wrapper and dependency versions.

The Anatomy Atlas source is at `../anatomy-source/fitstep-anatomy/`. CI bundles it into the APK. For a local build with the Atlas, run this from the repository root first:

```bash
mkdir -p android/app/src/main/assets/fitstep-anatomy
cp -a anatomy-source/fitstep-anatomy/. android/app/src/main/assets/fitstep-anatomy/
```

## Requirements

- JDK 17
- Android SDK Platform 35
- Android SDK Build Tools 35.0.0

## Build commands

From this `android/` folder:

```bash
./gradlew testDebugUnitTest
./gradlew assembleDebug assemblePreview
./gradlew connectedDebugAndroidTest
```

The preview APK is created at `app/build/outputs/apk/preview/app-preview.apk`. GitHub Actions names it `FitStep_vX.Y.apk` using the version in `app/build.gradle.kts`.

The preview is not a production-signed release build. See [the version policy](../docs/VERSIONING.md).
