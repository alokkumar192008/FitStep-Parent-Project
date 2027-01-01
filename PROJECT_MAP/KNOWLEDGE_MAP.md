# Knowledge map

| Knowledge type | Canonical source | Derivatives |
|---|---|---|
| Original product specification | LIBRARY/ORIGINAL_DOCUMENTS/ after audited intake | Normalized requirement pages, feature acceptance criteria |
| Active interpretation | LIBRARY/REQUIREMENTS/ | Feature and architecture maps |
| Research | LIBRARY/RESEARCH/ | ADR background and roadmap |
| Design guidance | LIBRARY/DESIGN_GUIDES/ | UI/system implementation notes |
| Decisions | DEVELOPMENT/ADRs/ | Architecture map and changelog |
| Current implementation | Android repository at exact commit | Implementation records |
| Work history | Git commits, PRs, ACTIVITY/, task/branch registry | Handover summaries |
| Build evidence | GitHub Actions/Releases + REGISTRY/BUILDS.yml | Version/milestone records |
| Contributor identity | REGISTRY/AGENTS.yml plus GitHub actor/signature evidence | Task, branch and build references |

An AI should follow references recursively for the assigned task. If evidence points to a missing or private file, record the blocker and the exact access needed.


## FIT-002 knowledge graph — source to product history

```text
FTDOC-046  Original master handoff PDF (primary historical requirements)
    |
    +--> FTDOC-008  Derived master-spec implementation audit
    |       |
    |       +--> FTDOC-007 / FTDOC-039  Architecture and feature inventory
    |       |       |
    |       |       +--> Android source paths and tests (exact mapping pending FIT-003)
    |       |
    |       +--> FIT-FEAT-ATLAS  Anatomy Atlas (protected)
    |       +--> FIT-FEAT-NUTRITION Nutrition (protected)
    |
    +--> FTDOC-021 / FTDOC-022  Integration and Nutrition import references
    |
    +--> FTDOC-009  Fitness app research (evidence only; not approved scope)

Branch histories:
  work/expand-v4-source
       +-- agent-team/bootstrap (merged to work; historical overlap)
       +-- agent-team/hybrid-control-plane (open PR #2; distinct agent docs)
       +-- chore/clean-repository-versioning (open PR #3; distinct version/progress docs)
       +-- feature/fitstep-preview-ui-fix (feature branch; distinct attribution record)

User Library:
  source ZIPs + APKs + screenshots + audit report + research report
  -> EXTERNAL_ASSETS.md
  -> future hash/build/commit provenance reconciliation (FIT-003)
```

## Evidence layers

| Layer | Canonical evidence | Interpretation rule |
|---|---|---|
| Original requirement | FTDOC-046 | Preserve original wording; owner-approved amendments only |
| Derived audit | FTDOC-008 | Helpful interpretation, never silently supersedes original |
| Product/architecture | FTDOC-007 and FTDOC-039 | Historical inventory snapshots; branch differences unresolved |
| Research | FTDOC-009 | Evidence, not a feature commitment |
| Product-specific references | FTDOC-021, FTDOC-022, FTDOC-016, FTDOC-045 | Validate against shipped source and attribution before changes |
| Implementation | Exact Android commit and source files | FIT-003 maps paths and behavior |
| Verification | Exact tests/workflows/build artifacts | FIT-003 maps test and build provenance |

The graph is intentionally explicit about its current gap: requirement-to-feature sources are indexed, but clause-level requirement IDs, exact source-code paths, data ownership, test paths and build evidence are not fully reconciled yet. Those must be added by FIT-003 before any protected feature changes.

## FIT-002 checksum and protected-model links

- `FTDOC-048` muscular.glb and `FTDOC-049` skeletal.glb are the verified model assets for `FIT-FEAT-ATLAS`. They remain private-source pointers; they are never copied into the public Parent Project.
- The 24 ChatGPT Library files are indexed in [EXTERNAL_ASSETS.md](../LIBRARY/EXTERNAL_ASSETS.md) with exact SHA-256 values in [EXTERNAL_ASSET_CHECKSUMS.csv](../LIBRARY/EXTERNAL_ASSET_CHECKSUMS.csv).
- Four byte-identical pairs were verified by full-file SHA-256. All copies remain preserved; no deduplication or deletion was performed.
- The v1.0 APK's materialized SHA-256 matches its previously recorded checksum. The custom milestone status remains candidate until the next-major acceptance rule is satisfied.
