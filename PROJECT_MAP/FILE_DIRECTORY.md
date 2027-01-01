# File directory contract

This is the canonical directory map. Additions require a purpose and correct district; durable new areas must be linked from PROJECT_MAP/MASTER_INDEX.md.

| Path | Purpose | Owner |
|---|---|---|
| AGENTS.md | Universal agent entry instructions | Governance |
| GOVERNANCE/ | Laws and operating procedures | Project owner |
| PROJECT_MAP/ | Citywide navigation and source-of-truth maps | City map maintainers |
| LIBRARY/ | Original documents and indexed knowledge | Library custodian |
| REGISTRY/ | Structured accountability/project records | Registry maintainers |
| DEVELOPMENT/ | Architecture, baselines, testing, implementation and handovers | Technical lead |
| ACTIVITY/ | Chronology and change record | Every contributor for own changes |
| ROADMAP/ | Current/planned/completed work | Project lead |
| REPORTS/ | City health and audit evidence | City inspector |
| RELEASES/ | Links and release metadata; no committed APK binaries | Release manager |
| SECURITY/ | Threat, dependency and supply-chain controls | Security owner |
| LEGAL/ | License and legal decisions | Human owner |
| TEMPLATES/ | Reusable structured forms | Governance |
| scripts/ | Deterministic audit/maintenance tools | Tooling owners |
| tests/ | Tests for repository automation | Tooling owners |
| .github/ | CI, review routing and contributor templates | Repository owner |

Never use one directory for unrelated artifacts. Never create a second README as a workaround for an unclear canonical location; update the map.

## FIT-002 additions

| Path | Purpose | Owner |
|---|---|---|
| LIBRARY/MANIFEST.csv | Machine-readable source inventory, blob identity, checksum and alias metadata | Library custodian |
| LIBRARY/DOCUMENT_REGISTER.md | Human-readable indexed register for FTDOC IDs | Library custodian |
| LIBRARY/SOURCE_BRANCH_AUDIT.md | Branch, PR, and document-bearing source audit | Repository historian |
| LIBRARY/SOURCE_SNAPSHOTS/ | Exact source Markdown versions partitioned by source branch | Library custodian |
| LIBRARY/BINARY_SOURCE_ARCHIVE/ | Binary source pointers, sizes and checksums; not app build storage | Library custodian |
| LIBRARY/CONFLICT_REGISTER.md | Differences, duplicates, authority uncertainty and unresolved decisions | Library custodian |
| LIBRARY/EXTERNAL_ASSETS.md | ChatGPT Library artifact inventory, including build/source ZIPs | Artifact custodian |
| scripts/library_audit.py | SHA-1/SHA-256 and byte-count checks for Library snapshots | Tooling owner |
| tests/test_library_audit.py | Tests for Library integrity logic | Tooling owner |
| DEVELOPMENT/HANDOVERS/FIT-002.md | Task completion evidence and next-agent route | FIT-002 owner

## FIT-002 Library additions

| Path | Purpose |
|---|---|
| `LIBRARY/EXTERNAL_ASSET_CHECKSUMS.csv` | 24 ChatGPT Library items with original name, timestamp, MIME, exact byte size, SHA-256, asset class and exact-duplicate group |
| `LIBRARY/BINARY_SOURCE_ARCHIVE/README.md` | FTDOC-046–049 private binary source pointers, including the two Atlas models |
| `LIBRARY/MANIFEST.csv` | 49 document/source records: 45 exact Markdown snapshots and four private binary pointers |
