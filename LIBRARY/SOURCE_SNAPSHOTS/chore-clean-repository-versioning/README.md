# FitStep

**FitStep is an Android application.** The real app is built from the Kotlin/Gradle project in `android/`. You do not need to open an HTML file to build or install FitStep.

## Start here

1. Open the repository in GitHub.
2. Open `android/` in Android Studio.
3. Read [the Android build guide](android/README.md).
4. Read [the documentation index](docs/README.md).

FitStep uses a native Kotlin shell, Room database and Android services. Some screens are rendered inside Android WebView using HTML, CSS and JavaScript stored as app assets. Those files are embedded parts of the APK, not separate installable apps. The older V26 page is retained for compatibility/migration and is not the main app.

## Repository map

| Folder | Purpose |
|---|---|
| `android/` | Active Android Studio project: Kotlin code, Room database, tests, resources and embedded UI assets. |
| `anatomy-source/` | 3D Anatomy Atlas source assets bundled into the Android APK. |
| `docs/` | Current requirements audit, architecture, progress, version rules and research. |
| `archive/` | Preserved original ZIP, V26 baseline and superseded project notes. Reference material only. |
| `.github/workflows/` | Automated builds, emulator tests and repository checks. |
| `.agents/` | Reusable AI-agent role descriptions. |

## Version and APK naming

Product version is `X.Y`: X increases for new features; Y increases for fixes to existing functionality. Always include both numbers. APKs are named `FitStep_vX.Y.apk`, for example `FitStep_v1.0.apk`. See [docs/VERSIONING.md](docs/VERSIONING.md).

## Important documents

- [Project documentation](docs/README.md)
- [Versioning rules](docs/VERSIONING.md)
- [Project progress and verification](docs/PROJECT_PROGRESS.md)
- [Architecture and feature inventory](docs/ARCHITECTURE_FEATURE_INVENTORY.md)
- [Master specification audit](docs/MASTER_SPEC_IMPLEMENTATION_AUDIT.md)
- [Popular fitness app research](docs/POPULAR_FITNESS_APP_FEATURE_RESEARCH.md)
- [Controlling specification PDF on main](https://github.com/alokkumar192008/FitStep-Android-v4/blob/main/FitStep_Master_AI_Handoff_Specification%20%281%29.pdf)

## Preservation

The original source and baseline material is retained under `archive/`. The active app lives separately under `android/`.
