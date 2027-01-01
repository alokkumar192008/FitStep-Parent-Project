# Requirement-to-feature traceability — FIT-002 and FIT-003

This is a cross-project navigation and audit map. FTDOC-046 in the private Android repository is the original controlling 15-page handoff PDF. FTDOC-008 is a derived implementation audit, not a substitute for the original requirement.

| Requirement area | Original source | Supporting documents | Feature IDs | Current code/test/build mapping |
|---|---|---|---|---|
| Whole-app product scope | FTDOC-046 | FTDOC-008, FTDOC-007, FTDOC-039 | Project-wide | Page-group findings and remaining release gates in [Android audit report](../REPORTS/ANDROID_REPOSITORY_AUDIT.md); clause-level signed-off traceability remains incomplete |
| Architecture and module workflow | FTDOC-046 pages 2–6 | FTDOC-008, FTDOC-007 | Project-wide | Kotlin shell, WebView UI, Room, module repositories, shared Analytics and backup paths are described in the private Android architecture inventory; complete public contracts and migration coverage remain |
| Activity / steps / running / sleep / hydration | FTDOC-046 pages 4, 6–7, 10–11 | FTDOC-008 and current app progress ledger | Activity modules | Source/DAO/domain layers and 45-test JVM suite exist; device, OEM, GPS, background, reboot and process-death acceptance remain |
| Nutrition | FTDOC-046 pages 4, 7, 11, 14 | FTDOC-008, FTDOC-022, FTDOC-021 | FIT-FEAT-NUTRITION | Six exact Kotlin data/domain source paths and two test suites are recorded in FEATURE_MAP.md and REGISTRY/FEATURES.yml. Data values remain unverified; IFCT use needs written licensing/permission. Protected; not modified |
| Anatomy Atlas | FTDOC-046 pages 3–4, 8–11, 14 | FTDOC-008, FTDOC-007, FTDOC-016, FTDOC-045, FTDOC-048, FTDOC-049 | FIT-FEAT-ATLAS | Five maintained source paths, two models, Atlas config and two regression tests are recorded in FEATURE_MAP.md and REGISTRY/FEATURES.yml. Source blobs preserved byte-identically through v1.0 move. One base model; physical acceptance remains. Protected; not modified |
| Design system / accessibility | FTDOC-046 pages 8–10, 14 | FTDOC-008, FTDOC-007 | Project-wide UI | Design tokens, adaptive layout, Home arrangement, and module themes exist; formal contrast, screen-reader, touch-target, reduced-motion and localisation audits remain |
| Privacy, security and backup | FTDOC-046 pages 6–7, 10–11, 14 | FTDOC-008, architecture inventory and progress ledger | Cross-cutting | Origin-restricted bridge, local Room, PIN/biometric lock and encrypted automatic backups are present; DB encryption at rest, complete threat model, full recovery matrix and physical acceptance remain |
| Social/backend | FTDOC-046 pages 4–5, 7, 10, 14 | FTDOC-008 | Social/online modules | Local privacy/consent interfaces exist; online accounts, sync and leaderboards are deferred pending backend/security/consent. No fake online behavior |
| Release and definition of done | FTDOC-046 pages 10–15 | FTDOC-008, BUILD/VERSION registries | Release | v1.0 PR-head and merge-head build evidence recorded; no production signing, device acceptance or successful milestone approval |

## Original source provenance

- FTDOC-046 filename: `FitStep_Master_AI_Handoff_Specification (1).pdf`
- Repository/ref: private `alokkumar192008/FitStep-Android-v4`, `main` at `9544e555544b7562b557a9b0a875df9bf01b1e6d`
- Page count: 15
- Original size: 7,252,636 bytes
- Git blob SHA-1: `f22bc02b6e8494181d6a12f55e73d8afbb39e7f5`
- SHA-256: `c280c2f69a8df940cc6e2c0635012e157cf7c9f68f354d66cb6dc05886ca851c`
- Visual page inspection and text extraction evidence: Android Actions run #53197500817, artifact #18424747546 (temporary artifact; expiry 2027-01-08 20:48:22Z).
- The original private PDF bytes were not copied into the public Parent repository.

## Page-group traceability summary

| PDF pages | Requirement groups | Evidence / current gate |
|---|---|---|
| 1–2 | Product-wide requirements, preservation, agent workflow and contract-first delivery | FTDOC-046 is authoritative; module contracts, per-module acceptance and real-device gate incomplete |
| 3–5 | Kotlin/WebView/Room architecture, V26 preservation, module architecture, Atlas and complete feature scope | Current architecture inventory and source files; Atlas hosting design differs from old hosted concept and is now offline-bundled |
| 6–7 | Shared data contract, dates, provenance, no-fabrication, GPS, step, sleep, hydration, goals and privacy | Current data/domain source and tests; full migration/recovery/device matrix incomplete |
| 8–9 | Visual identity, layout, responsive UI, navigation, accessibility and optional dashboard rearrangement | Tokens/themes/layout and Home arrangement controls exist; formal accessibility and actual device verification outstanding |
| 10–11 | Android platform/security, local-first design, backup, staged roadmap and definition of done | CI and emulator evidence exist; physical device, DB encryption at rest, release QA and complete DoD remain |
| 12–13 | Reusable AI assignment, file ownership, contracts, deliverables and folder template | Governance and module layout exist; not all module docs/contracts are fully closed |
| 14–15 | Design/technical decisions, approvals and final preservation/verification principles | Several decisions implemented; licensing, backend, accessibility, device and release approvals remain open |

## FIT-002 model/asset traceability

| Requirement area | Source asset | Protected feature | Current code/test mapping |
|---|---|---|---|
| Anatomy Atlas model content | FTDOC-048 muscular.glb | FIT-FEAT-ATLAS | Exact source identity/provenance and packaged presence verified; viewer/config/test paths listed in FEATURE_MAP.md |
| Anatomy Atlas model content | FTDOC-049 skeletal.glb | FIT-FEAT-ATLAS | Exact source identity/provenance and packaged presence verified; viewer/config/test paths listed in FEATURE_MAP.md |

The 24 ChatGPT Library files are checksum-indexed separately in `EXTERNAL_ASSET_CHECKSUMS.csv`; their SHA-256 does not make them product requirements or authorize deletion of exact duplicates.

## Completion standard

For each actual requirement, a fully signed-off matrix must record: verbatim source document/page/heading; owner-approved interpretation; feature ID; architecture component; exact Android commit and path; data/schema dependency; test path and result; build/release evidence; known gap; and approval status. FIT-003 maps page groups and protected feature paths but does not claim this entire project-wide matrix is signed off.
