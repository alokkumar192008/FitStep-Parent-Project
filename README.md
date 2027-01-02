# FitStep Parent Project — FitStep City

> Build the city for the company FitStep is becoming, not the size of the app today.

FitStep Parent Project is the governance, knowledge, navigation, coordination, and project-memory control centre for the FitStep product family. The Android application source remains in its own repository. This repository links to it by exact refs and build provenance; it does not silently duplicate or replace application source.

## Start here

1. Read [AGENTS.md](AGENTS.md) before any AI-assisted or automated work.
2. Open the [Master Index](PROJECT_MAP/MASTER_INDEX.md) and [City Map](PROJECT_MAP/CITY_MAP.md).
3. Read the [Project Constitution](GOVERNANCE/PROJECT_CONSTITUTION.md).
4. Follow [Project Entry and History Inspection](GOVERNANCE/PROJECT_ENTRY_AND_HISTORY_INSPECTION.md).
5. Register the task, contributor, and branch before implementation.
6. Inspect the [current state](ROADMAP/CURRENT_STATUS.md), [source-of-truth map](PROJECT_MAP/SOURCE_OF_TRUTH.md), and [city health report](REPORTS/CITY_HEALTH.md).

## Non-negotiable laws

- The full city vision is mandatory. Phased delivery is an implementation strategy, never permission to delete a required capability.
- No contributor starts by editing. They first read the laws, map, task history, relevant source requirements, current branches, commits, builds, decisions, and handovers.
- Every contribution identifies its declared agent/person, accountable human principal, task, repository, branch, base, scope, evidence, and handover.
- Original source documents are preserved. Consolidations point back to immutable originals.
- Protected product areas, including Anatomy Atlas and Nutrition, are not silently changed or removed.
- Every meaningful change maintains the relevant maps, registries, changelog, and health data.
- Governance, release security, signing, protected features, and constitution changes require human review.
- The city reports drift and proposes repairs; it never silently deletes, rewrites, or relocates source material.

## Repository boundaries

| Repository | Responsibility | Current pointer |
|---|---|---|
| Parent Project (this repository) | Governance, maps, original-document library, registries, coordination, quality and release records | This repository |
| Android application | FitStep Android source, tests, app-specific workflows and APK production | [FitStep-Android-v4](https://github.com/alokkumar192008/FitStep-Android-v4) |

The Android repository is private. Do not copy its source tree into this repository. Its requirements and history are being inventoried before any document migration.

## Current activation state

The governance foundation is integrated on Parent main through the owner-approved FIT-001 PR #2. The Constitution is adopted and in force. Parent main is protected by the active DOOM — Protect Main ruleset (ID 31064892), which requires PR review and City validation. The Android repository is separate and its branch-protection state is tracked independently; do not infer it from Parent settings.

See [current status](ROADMAP/CURRENT_STATUS.md) and [known source-repository findings](DEVELOPMENT/BASELINE/APP_REPOSITORY_DISCOVERY.md).
