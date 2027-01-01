# Repository map and system boundaries

## Repositories

| System | Repository | Visibility | Role |
|---|---|---|---|
| FitStep Parent Project | alokkumar192008/FitStep-Parent-Project | Public | Governance/control plane; this repository |
| FitStep Android app | alokkumar192008/FitStep-Android-v4 | Private | Android source, app tests, source assets and APK workflows |

## Boundary law

The Parent Project owns governance, master maps, structured cross-project registries, original-document catalogues, coordination and release records. The Android repository owns Android source code, app-specific tests and build workflows. The Parent Project links to exact source commits and workflow/artifact records; it does not become a second source-code home.

Cross-repository tasks must state which repository owns each file and which commit is authoritative. Do not create a cross-repository PR or copy application source unless a reviewed ADR authorizes it.

## Current refs

- Parent Project default branch: main; initial base SHA e70c5023f8c1171fa00225345dfdcc994db0c28b.
- Android application default branch: main; observed SHA 9544e555544b7562b557a9b0a875df9bf01b1e6d.
- Android v1.0 candidate PR: #3, branch chore/clean-repository-versioning, observed HEAD aa8c210a90d8ebfaf5b83f32f5772951807a15de, targeting work/expand-v4-source rather than main. Its verified APK build is on ancestor commit b27d290454b34adf6b5ee144be3c4b805626603c.
