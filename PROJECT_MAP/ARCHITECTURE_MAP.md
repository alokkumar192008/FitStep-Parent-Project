# Architecture map

## Control plane

This repository is the project control plane: governance, navigation, registries, requirement provenance, contributor coordination, cross-repository build/release records and health reporting.

## Product plane

FitStep-Android-v4 is the Android application source of truth. Its Android app, source assets, app-specific Gradle/CI/test setup, Atlas resources and app progress ledger remain in that repository.

## Cross-plane links

- Product requirements are indexed in the Parent Project Library and cite their original source path/ref.
- Product implementation and tests remain in the application repository.
- Product branches and candidate/release builds are recorded centrally with repository, branch, exact SHA and GitHub workflow/artifact links.
- Architecture changes spanning both repositories require an ADR and coordinated PRs. The Parent Project PR does not substitute for an Android source PR.

## Inventory status

Detailed Android module, dependency, data-flow, API, offline, storage and security maps are pending the source-repository architecture audit. Do not infer these details from folder names or old summaries. The progress ledger is a valuable evidence source but has observed stale/conflicting snapshots; see the discovery report.
