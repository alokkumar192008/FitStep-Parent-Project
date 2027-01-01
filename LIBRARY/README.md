# Central Library

The Library is the durable knowledge district for FitStep City. It preserves provenance, source history, authority and relationships. An audit summary never replaces an original.

## Entry points

- [Machine-readable manifest](MANIFEST.csv)
- [Human-readable document register](DOCUMENT_REGISTER.md)
- [Source branch and PR audit](SOURCE_BRANCH_AUDIT.md)
- [Conflict and authority register](CONFLICT_REGISTER.md)
- [External ChatGPT Library assets](EXTERNAL_ASSETS.md)
- [Binary source identity/pointer register](BINARY_SOURCE_ARCHIVE/README.md)
- [Knowledge map](../PROJECT_MAP/KNOWLEDGE_MAP.md)
- [Requirements preservation law](../GOVERNANCE/REQUIREMENTS_PRESERVATION_POLICY.md)

## FIT-002 intake result

- 45 distinct Markdown Git blobs were copied into `SOURCE_SNAPSHOTS/`.
- Those represent 118 original path/branch occurrences across five document-bearing Android branches.
- Each imported Markdown blob SHA-1 matches its source blob SHA-1 exactly, and its SHA-256 is populated in the manifest and verified by CI.
- Four private binary source records are indexed with exact source path, commit, source Git blob SHA-1, byte size and SHA-256: the original master handoff PDF (FTDOC-046), FitStep v4 application archive (FTDOC-047), muscular Atlas model (FTDOC-048), and skeletal Atlas model (FTDOC-049).
- The private PDF and application ZIP are **not copied into this public repository**. They remain intact in the private Android repository. This prevents the control-plane repository from accidentally making private application/source assets public.
- All 24 pre-existing ChatGPT Library objects (APKs, source ZIPs, reports, research and screenshots) are byte-count checked and SHA-256 indexed in `EXTERNAL_ASSET_CHECKSUMS.csv`. Four exact duplicate pairs are grouped by checksum; no copy was deleted. Build/commit provenance reconciliation remains in FIT-003.

## Visibility warning

The Parent Project repository is public as observed during this task. Every source snapshot committed here is publicly readable. Before merging, the owner should review the imported Markdown snapshots for any information that should remain private. The private application ZIP and raw original PDF were deliberately not published.

## Custody rules

1. Never overwrite or delete an original. A correction creates a new version with a supersession link.
2. Preserve source repository, ref, commit, original path, blob SHA-1, byte size and SHA-256.
3. Store one snapshot per unique byte-identical Git blob; record every branch/path alias.
4. Separate original requirements, derived audits, research, decisions, architecture, build outputs and historical progress.
5. New files enter through the intake procedure and receive a stable FTDOC ID.
6. Whenever a source branch changes, append a new manifest record; do not rewrite the previous snapshot.
7. Feature-to-code/test relationships are incomplete until FIT-003 verifies them against exact Android commits.

- [External asset SHA-256 ledger](EXTERNAL_ASSET_CHECKSUMS.csv) — 24 preserved ChatGPT Library files, checksums and exact-duplicate groups.
