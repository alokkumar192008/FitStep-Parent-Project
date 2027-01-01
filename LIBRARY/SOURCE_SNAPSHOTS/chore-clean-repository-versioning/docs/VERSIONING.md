# FitStep versioning

FitStep uses a two-part product version: **X.Y**.

- **X = feature version.** When a release adds product features or a meaningful new module, increase X and reset Y to 0. Example: 1.0 → 2.0.
- **Y = fix version.** When a release only repairs or polishes existing functionality, increase Y. Example: 1.0 → 1.1 → 1.2.
- Always write both numbers: use 1.0, never 1.
- For a mixed feature-and-fix release, use the new feature version and reset Y to 0.
- APK filename must be exactly `FitStep_vX.Y.apk`, for example `FitStep_v1.0.apk`.

Android `versionCode` is separate and must keep increasing for every build intended to update an installed app. Resetting the human-facing version must not reset `versionCode`; the first 1.0 build uses versionCode 10 because the previous preview used versionCode 9.

## Current baseline

- Product version: **1.0**
- Android versionCode: **10**
- First APK filename: **FitStep_v1.0.apk**
- Build type: preview/debug-compatible; not a production-signed store release.

The current version is in `android/app/build.gradle.kts`. CI reads it when naming the APK so the version and filename remain aligned.
