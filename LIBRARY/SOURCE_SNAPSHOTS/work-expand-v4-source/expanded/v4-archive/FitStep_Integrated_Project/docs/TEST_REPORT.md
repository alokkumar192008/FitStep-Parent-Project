# FitStep Test & Verification Report (v2.2.1-ci-fixed)

**Sandbox Environment:** Linux Python 3.10.16 container with OpenJDK 17.0.21.1 JRE only (`javac`, Android SDK, and internet access unavailable).

| Check / Command | Status | Exact Result / Evidence |
| :--- | :--- | :--- |
| Maven Central KSP coordinate verification | VERIFIED | Confirmed `com.google.devtools.ksp:com.google.devtools.ksp.gradle.plugin:2.0.21-1.0.28` published on Central (Nov 16, 2024). |
| Full static audit of all 64 `.kt` files | PASSED | 0 Room `@Query` table/column errors across 24 entities; 0 unescaped JSON literals; 0 API-24/26 calls violating `minSdk = 23`. |
| Android XML & Room Schema JSONs (`1.json`..`3.json`) | PASSED | 9 XML files + 3 schema JSONs parsed cleanly. |
| Baseline & 3D Atlas GLB SHA-256 check | PASSED | `skeletal.glb`, `muscular.glb`, and all baseline files byte-identical. |
| `./gradlew --version` | FAILED (OFFLINE SANDBOX) | `rc=1`: `java.net.UnknownHostException: services.gradle.org`. |
| `./gradlew testDebugUnitTest assembleDebug --no-daemon` | FAILED (OFFLINE SANDBOX) | `rc=1`: `java.net.UnknownHostException: services.gradle.org`; also no `javac`/Android SDK in sandbox. |
| GitHub Actions CI & OPPO A9 2020 Hardware QA | NOT RUN | Ready to execute with `v4` ZIP on online JDK 17 runner & target phone. |
