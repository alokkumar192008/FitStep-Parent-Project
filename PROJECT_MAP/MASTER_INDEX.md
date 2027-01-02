# FitStep City — master index

This is the principal directory of the project. Every durable system resource should be reachable from this map.

## City Hall — laws and governance

- [Constitution](../GOVERNANCE/PROJECT_CONSTITUTION.md)
- [Policy precedence](../GOVERNANCE/POLICY_PRECEDENCE.md)
- [AI operating manual](../GOVERNANCE/AI_AGENT_OPERATING_MANUAL.md)
- [Human contributor manual](../GOVERNANCE/HUMAN_CONTRIBUTOR_MANUAL.md)
- [Entry and history inspection](../GOVERNANCE/PROJECT_ENTRY_AND_HISTORY_INSPECTION.md)
- [Repository inspection](../GOVERNANCE/REPOSITORY_INSPECTION_RULES.md)
- [Branch creation](../GOVERNANCE/BRANCH_CREATION_RULES.md) · [working in an existing branch](../GOVERNANCE/BRANCH_WORKING_RULES.md) · [sub-branches](../GOVERNANCE/SUBBRANCH_AND_DEPENDENCY_RULES.md)
- [Documentation and map maintenance](../GOVERNANCE/DOCUMENTATION_AND_MAP_MAINTENANCE.md)
- [Task lifecycle](../GOVERNANCE/TASK_LIFECYCLE.md)
- [Versioning](../GOVERNANCE/VERSIONING_RULES.md) · [build/release](../GOVERNANCE/BUILD_AND_RELEASE_POLICY.md)
- [Review and merge](../GOVERNANCE/REVIEW_AND_MERGE_POLICY.md) · [handover/recovery](../GOVERNANCE/HANDOVER_AND_RECOVERY_RULES.md)
- [Governance amendments](../GOVERNANCE/GOVERNANCE_AMENDMENT_PROCESS.md)
- [Requirements preservation](../GOVERNANCE/REQUIREMENTS_PRESERVATION_POLICY.md) · [security/provenance](../GOVERNANCE/SECURITY_AND_PROVENANCE_POLICY.md)
- [Archive/document intake](../GOVERNANCE/ARCHIVE_AND_DOCUMENT_INTAKE.md) · [multi-agent coordination](../GOVERNANCE/INTEGRATION_AND_MULTIAI_POLICY.md)

## Transport and maps

- [City map](CITY_MAP.md)
- [Repository map](REPOSITORY_MAP.md)
- [Architecture map](ARCHITECTURE_MAP.md)
- [Feature map](FEATURE_MAP.md)
- [File directory](FILE_DIRECTORY.md)
- [Knowledge map](KNOWLEDGE_MAP.md)
- [Source of truth](SOURCE_OF_TRUTH.md)
- [Glossary](GLOSSARY.md)

## Central Library

- [Library intake rules and manifest](../LIBRARY/README.md)
- [Original documents](../LIBRARY/ORIGINAL_DOCUMENTS/README.md)
- [Requirements](../LIBRARY/REQUIREMENTS/README.md)
- [Research](../LIBRARY/RESEARCH/README.md)
- [Design guides](../LIBRARY/DESIGN_GUIDES/README.md)
- [Decisions](../LIBRARY/DECISIONS/README.md)
- [Document register](../LIBRARY/DOCUMENT_REGISTER.md) · [manifest](../LIBRARY/MANIFEST.csv) · [source branch audit](../LIBRARY/SOURCE_BRANCH_AUDIT.md)
- [Conflict register](../LIBRARY/CONFLICT_REGISTER.md) · [knowledge map](KNOWLEDGE_MAP.md) · [external assets](../LIBRARY/EXTERNAL_ASSETS.md) · [requirement traceability](../LIBRARY/REQUIREMENT_TRACEABILITY.md)
- [Binary source provenance](../LIBRARY/BINARY_SOURCE_ARCHIVE/README.md) · [FIT-002 handover](../DEVELOPMENT/HANDOVERS/FIT-002.md)

## Registries and forms

- [Registry guide](../REGISTRY/README.md)
- [Agents](../REGISTRY/AGENTS.yml) · [branches](../REGISTRY/BRANCHES.yml) · [tasks](../REGISTRY/TASKS.yml)
- [builds](../REGISTRY/BUILDS.yml) · [versions](../REGISTRY/VERSIONS.yml) · [features](../REGISTRY/FEATURES.yml)
- [Schemas](../REGISTRY/schemas/)
- [Templates](../TEMPLATES/)

## Development, factory and history

- [Development district](../DEVELOPMENT/README.md)
- [App repository discovery](../DEVELOPMENT/BASELINE/APP_REPOSITORY_DISCOVERY.md)
- [Testing quality gates](../DEVELOPMENT/TESTING/QUALITY_GATES.md)
- [ADRs](../DEVELOPMENT/ADRs/README.md)
- [Implementation records](../DEVELOPMENT/IMPLEMENTATION_RECORDS/TEMPLATE.md)
- [Handovers](../DEVELOPMENT/HANDOVERS/README.md) · [FIT-003 audit handover](../DEVELOPMENT/HANDOVERS/FIT-003.md) · [FIT-005 lead coordination handover](../DEVELOPMENT/HANDOVERS/FIT-005.md) · [FIT-005 final evidence review](../DEVELOPMENT/HANDOVERS/FIT-005-CLOSEOUT-2027-01-02.md) · [FIT-005 accepted ChatGPT Manager worker handover](../DEVELOPMENT/HANDOVERS/FIT-005-2027-01-02-ai-chatgpt-manager-001.md) · [FIT-005 same-provider exception](../DEVELOPMENT/HANDOVERS/FIT-005-same-provider-exception-2027-01-02.md) · [FIT-005 rejected Copilot handover](../DEVELOPMENT/HANDOVERS/FIT-005-2027-01-01-ai-copilot-001.md) · [FIT-007 CI closeout](../DEVELOPMENT/HANDOVERS/FIT-007.md) · [FIT-007 CI handover](../DEVELOPMENT/HANDOVERS/FIT-007.md)
- [Activity timeline](../ACTIVITY/PROJECT_TIMELINE.md) · [changelog](../ACTIVITY/CHANGELOG.md)
- [Current status](../ROADMAP/CURRENT_STATUS.md) · [planned work](../ROADMAP/PLANNED.md) · [completed work](../ROADMAP/COMPLETED.md)
- [City health](../REPORTS/CITY_HEALTH.md) · [Android repository/spec/build audit](../REPORTS/ANDROID_REPOSITORY_AUDIT.md)
- [Release and artifact policy](../RELEASES/README.md)
- [Security](../SECURITY/README.md) · [license decision](../LEGAL/LICENSE_DECISION.md)

## FIT-002 extension — asset checksum ledger

The central Library includes the [24-file external asset SHA-256 ledger](../LIBRARY/EXTERNAL_ASSET_CHECKSUMS.csv), four exact duplicate-pair groups, and verified private-source pointers for the muscular and skeletal Anatomy Atlas models (FTDOC-048/049). The manifest contains 49 records: 45 distinct Markdown snapshots and four private binary pointers. No app code, model bytes, APK or private source archive was copied into this public repository.

## FIT-003 extension — Android audit

- [Android repository audit](../REPORTS/ANDROID_REPOSITORY_AUDIT.md) — all branches/PRs, original FTDOC-046 provenance and page-group findings, protected feature source/test paths, v1.0 build provenance, merge evidence and outstanding acceptance gates.
- [FIT-003 handover](../DEVELOPMENT/HANDOVERS/FIT-003.md) — exact resumption state and next verification route.

## FIT-008 — current City reconciliation

- [FIT-008 issue #27](https://github.com/alokkumar192008/FitStep-Parent-Project/issues/27) coordinates the current status, registry, branch, health, architecture and CI reconciliation.
- [Android current architecture and feature inventory](https://github.com/alokkumar192008/FitStep-Android-v4/blob/work/expand-v4-source/docs/ARCHITECTURE_FEATURE_INVENTORY.md) is maintained in the private Android repository and pinned to the inspected source baseline.
- Provider-neutral AI/human onboarding is documented in the Android repository at docs/agent-team/README.md; GitHub remains the durable control plane. Antigravity and /swarm are optional.

## Operating command

“Read the FitStep rules, inspect the project, and start the assigned work in GitHub.”

The agent must follow AGENTS.md and the entry procedure before editing. This command is not a permission to skip human approval or protected-branch controls.
