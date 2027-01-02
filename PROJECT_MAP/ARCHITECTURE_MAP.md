# Architecture map

**Snapshot:** 2027-01-02  
**Parent main baseline:** 5747b7cc9dc8b0bd3f0672a96164dad208cd9841  
**Android development baseline inspected:** work/expand-v4-source at a05353a6baeae36bbe9ba0ffd66a1bebd2dcc627  
**Android main:** 9544e555544b7562b557a9b0a875df9bf01b1e6d (unchanged).

## 1. System architecture

FitStep consists of a governance/control plane and separate product repositories. The Parent Project is not a second copy of the Android application. It owns canonical laws, policies, navigation, original-source catalogue, cross-project registries, decisions, task/branch lineage, build/release records, health reporting and continuity.

The Android repository owns Kotlin/Gradle source, embedded UI assets, Room database, app tests, original private specifications and APK workflows. Every cross-repository record must state repository, exact ref/SHA, path and evidence. Private app source and binaries must not be copied into the public Parent repository.

## 2. FitStep City control plane (Parent Project)

| City district | Canonical paths | Responsibilities |
|---|---|---|
| City Hall / Governance | GOVERNANCE/ | Constitution, authority order, policies, contributor and AI procedures, task lifecycle, review, security, amendments |
| Transport Authority / Maps | PROJECT_MAP/ | City, repository, architecture, feature, directory, knowledge and source-of-truth navigation |
| Central Library | LIBRARY/ | Original sources, immutable snapshots, requirements, research, provenance, conflicts, external asset digests |
| Registry Office | REGISTRY/ | Agent, task, branch, build, version and feature records plus JSON schemas |
| Research & Engineering | DEVELOPMENT/ | ADRs, baseline research, testing gates, implementation records, handovers |
| Factory / Release Office | RELEASES/ | Release policy, version and artifact pointers; actual APK pipeline remains in Android repository |
| Records Office | ACTIVITY/ | Timeline, changelog, decisions and project event records |
| Planning Office | ROADMAP/ | Current status, planned work and completed milestones |
| City Inspector | REPORTS/ and scripts/ | Reproducible registry, schema, link, branch, Library and health validation |
| Security Office | SECURITY/ and CODEOWNERS | Security policy, secret handling, review routing and owner-level control evidence |

Parent automation:
- .github/workflows/city-validation.yml runs on PRs, main and contributor pushes, manual dispatch and a weekly schedule.
- scripts/city_audit.py validates registry schemas, unique IDs, build digests, cross-references, branch names, local Markdown links and live Parent branch reconciliation.
- scripts/library_audit.py validates Library manifest and digest records.
- tests/ holds deterministic governance and Library audit tests.
- CI emits JSON health reports and a 30-day evidence artifact. It reports drift; it does not silently edit source or governance records.

## 3. Android product architecture

**Source of truth:** private repository alokkumar192008/FitStep-Android-v4.  
**Android Studio/Gradle root:** android/.  
**Application module:** android/app/.  
**Maintained Anatomy Atlas source:** anatomy-source/fitstep-anatomy/.  
**Archived originals/baselines:** archive/.

| Layer | Current boundary | Canonical paths |
|---|---|---|
| Native application shell | Application composition, Android lifecycle and WebView host | android/app/src/main/java/com/fitstep/app/FitStepApplication.kt; MainActivity.kt |
| Embedded presentation | HTML/CSS/JS screens packaged as APK assets; not a separate installable web app | android/app/src/main/assets/ |
| Native bridge | AndroidX WebMessageListener with trusted origin and main-frame policy | modules/core/bridge/BridgeWebMessageRegistrar.kt; BridgeOriginPolicy.kt (exact repository package path recorded in private architecture inventory) |
| Persistence | Room database, entities, DAOs and explicit migrations; repository access via FitStepApplication | modules/core/database/FitStepDatabase.kt; FitStepMigrations.kt |
| Feature modules | Activity/steps, running/GPS, sleep, hydration, nutrition, anatomy, analytics, achievements, social, feedback and strength catalogue | android/app/src/main/java/com/fitstep/app/modules/ |
| Platform integrations | Sensors, foreground services, WorkManager, notifications, permissions, biometrics, boot recovery | modules/*/service/ and modules/core/security/, core/sensors/ |
| Offline Atlas | Separate virtual host, local viewer bundle, Draco decoder and GLB models | anatomy-source/fitstep-anatomy/ plus app packaging workflow |
| Backup and migration | Explicit backup tables, encrypted backup snapshots and legacy V26 import | modules/core/backup/; modules/core/migration/LegacyV26Migrator.kt |
| Quality | JVM unit tests, Android instrumentation, repository layout and preview APK pipeline | android/app/src/test/, android/app/src/androidTest/, .github/workflows/ |

The exact current module/data-flow/feature test mapping and permission/bridge boundaries are maintained in the Android repository's docs/ARCHITECTURE_FEATURE_INVENTORY.md. Its baseline is pinned to the inspected development SHA, not to Parent main.

## 4. Android build and release pipeline

- Gradle wrapper: android/gradle/wrapper/gradle-wrapper.properties (8.11.1).
- JDK 17 and Android SDK 35 are used by the preview workflow.
- Root and app build logic live in android/build.gradle.kts and android/app/build.gradle.kts.
- .github/workflows/better-apk.yml packages local Atlas dependencies, runs JVM tests, assembles debug/preview APKs, verifies package/assets and uploads versioned APK/source/test artifacts.
- .github/workflows/android-instrumentation.yml runs API 35 emulator checks.
- .github/workflows/agent-team-quality.yml validates the portable contributor/AI control-plane documentation.
- FIT-008 adds CycloneDX generation to the preview workflow. The intended SBOM scope is app-module previewRuntimeClasspath; it does not inventory all build tools, native SDKs or separate Node/Atlas bundling dependencies. Exact-head CI is required before calling this integrated.
- v1.0 remains a preview/debug-compatible candidate, not a production-signed release or accepted successful milestone.

## 5. Governance and product boundaries

- Parent main is protected by active ruleset DOOM — Protect Main (ID 31064892). Android branch API currently reports no protected branches.
- The Parent Project remains public; Android remains private.
- Android main remains untouched; development occurs on work/expand-v4-source via task branches and PRs.
- Anatomy Atlas and Nutrition are protected source/data/features. Room schema/migrations, backup/restore, user data and app security are also guarded.
- Database encryption at rest, production signing, device matrix, physical TalkBack/accessibility, Nutrition rights/value verification, online backend contracts and release approval are still open.

## 6. Provider-neutral execution and continuity

The City uses GitHub issues, registered branches, PRs, checkpoints, registries and CI as the durable operating system. Humans, local tooling, connected assistants and authorized hosted agents may perform bounded assignments. Antigravity Remote Agents and /swarm are optional, not required. A provider-specific board or private chat must never become the sole source of truth. True cross-provider participation is recorded only when a different provider actually participates.

## Further detail

- City districts and entry path: CITY_MAP.md and MASTER_INDEX.md.
- Repository boundaries and exact refs: REPOSITORY_MAP.md.
- Product capabilities and protected boundaries: FEATURE_MAP.md.
- Exact Android source paths/data/test mapping: Android docs/ARCHITECTURE_FEATURE_INVENTORY.md.
- Current branch/PR/security state: REPORTS/CITY_HEALTH.md.
- Current project stage and dependencies: ROADMAP/CURRENT_STATUS.md and ROADMAP/PLANNED.md.
