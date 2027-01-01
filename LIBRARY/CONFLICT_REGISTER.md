# FitStep Library — conflict, duplicate and authority register

This register records differences without deciding them implicitly. A later owner-approved decision must cite the affected document IDs and preserve the prior versions.

## Confirmed distinct versions

1. **Project progress ledger:** FTDOC-010 (`work/expand-v4-source`, blob `6c739ae3afe3e3e54ceea5deb93ec50fcf808d9c`, 21,967 bytes) differs from FTDOC-040 (`chore/clean-repository-versioning`, blob `44f2cebfb98b086249f9d9086c36f6c1b605c9a8`, 25,501 bytes). Both are preserved; neither is silently declared current.
2. **Architecture/feature inventory:** FTDOC-007 (work branch, blob `6814cbd22ac345381f677006db76736be69746c8`, 8,618 bytes) differs from FTDOC-039 (cleanup branch, blob `ed262067880bd8f39d18a6b08650b5436c9349c8`, 8,840 bytes). Review their semantic differences in FIT-003.
3. **Root agent instructions:** FTDOC-006 (work branch), FTDOC-025 (hybrid branch) and FTDOC-033 (cleanup branch) are distinct blobs. These historical agent instructions must not be conflated with the approved Parent Project constitution.
4. **Agent-team collaboration docs:** the hybrid branch has additional architecture/command protocol/provider handoff/run notes (FTDOC-027–032). The work branch and cleanup branch carry distinct ACTIVE/DECISIONS/README variants (FTDOC-011–014, FTDOC-026, FTDOC-029–031, FTDOC-043–044).
5. **Anatomy attribution:** FTDOC-016 (`work/expand-v4-source`, blob `82f7c40b507aca41bd8bf4832a6d6aeaa396eb11`) differs from FTDOC-045 (`feature/fitstep-preview-ui-fix`, blob `c3e385ad21f331ee4ec221d9d0c5ceff16ad79dd`). Legal/licence review is required before replacing one with the other.
6. **Versioning:** FTDOC-042 is the cleanup branch's `docs/VERSIONING.md`. Compare it with Parent Project's custom `vX.Y` milestone law; neither historical doc silently overrides owner-approved Parent rules.

## Exact duplicates / moved paths

The manifest groups identical blob SHA-1s and records all 118 branch/path occurrences. Some historical Markdown files moved into `archive/` or `anatomy-source/`; where SHA-1 is identical they are duplicate path aliases, not content conflicts. The original source tree remains untouched.

## Authority distinctions

- FTDOC-046: original master handoff specification, primary historical requirements source.
- FTDOC-008: derived implementation audit; helpful interpretation, not primary authority.
- FTDOC-009: fitness-app research; evidence input, not approved scope.
- FTDOC-021/022: integration and nutrition technical references; do not infer all current code behavior from them.
- FTDOC-047: application source archive; provenance pointer only, not a requirement document.
- FTDOC-016/045: attribution evidence; hold for owner/legal review.

## Unresolved questions for FIT-003

- Which progress and architecture snapshots should be treated as current, and what commit/PR event makes them current?
- Did the cleanup branch move/rename documents without semantic changes, or also update requirements?
- What is the approved versioning interpretation when a major feature number is never followed by the next major number?
- Which attribution file corresponds to the exact model/source assets currently shipped?
- Which original requirement clauses map to each implementation path and test, especially Anatomy Atlas, Nutrition and offline behavior?

No conflict is closed by this task. Record an owner-approved resolution as a decision/ADR and keep superseded snapshots readable.
