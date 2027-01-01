# FitStep Changelog

## [2.2.1-ci-fixed] - 2026-12-27 (GitHub Actions Gradle / KSP & Static Compile Fix)
### Fixed — Build & Toolchain Resolution
- Replaced unresolvable `com.google.devtools.ksp:2.3.21-2.0.2` + AndroidIDE `agp 9.3.1` / `gradle 9.6.1` / `buildscript` Kotlin classpath with mutually verified Maven Central / Google Maven / Plugin Portal releases:
  - Gradle Wrapper: `8.11.1`
  - Android Gradle Plugin: `8.7.3`
  - Kotlin (`org.jetbrains.kotlin.android`): `2.0.21`
  - KSP (`com.google.devtools.ksp`): `2.0.21-1.0.28`
  - Room (`androidx.room`): `2.6.1`
  - `compileSdk = 35`, `targetSdk = 35`, `minSdk = 23`
  - Coroutines `1.9.0`, `core-ktx 1.15.0`, `lifecycle 2.8.7`, `work 2.10.0`, `webkit 1.12.1`, `constraintlayout 2.2.0`
- Preserved Unix executable permissions (`0755`) on `FitStep/gradlew` inside the packaged ZIP.

### Fixed — Pre-Build Static Audit (5 Real Compile / API / Clock Bugs)
- Fixed unescaped JSON double quotes in `LegacyV26Migrator.kt` (L176) and `HydrationGoalAndBridgeSecurityTest.kt` (L32, L36).
- Made `PhoneInactivitySleepEstimator.proposeOvernightEstimate()` and `SleepNapsAndInactivityTest.kt` clock-deterministic via optional `nowUtc` parameter.
- Replaced API-26 `java.util.Base64` in `BackupManager.kt` and API-24 `Math.floorDiv` in `StepCalculator.kt` with API-23+ & JVM-safe pure-Kotlin implementations.
- Updated `Migration1To2AndSocialTest.kt` to Room 2.6.1's clean 2-arg `MigrationTestHelper` constructor.

## [2.2.0-unified] - 2026-12-27
- Unified AI 1 canonical Room v3 (`MIGRATION_2_3`) architecture with reused AI 2 Second Wave logic.
