# Requirement-to-feature traceability — FIT-002

This is a source navigation map, not yet a clause-level acceptance matrix. The source PDF is retained in the private Android repository. The full text snapshot of its derived implementation audit is FTDOC-008; it is not the original requirement.

| Requirement area | Original source | Supporting documents | Feature IDs | Architecture/code/test mapping |
|---|---|---|---|---|
| Whole-app product scope | FTDOC-046 (private original PDF) | FTDOC-008, FTDOC-007, FTDOC-039 | Project-wide | Pending FIT-003 exact commit/path/test mapping |
| Anatomy Atlas | FTDOC-046 | FTDOC-008, FTDOC-007, FTDOC-016, FTDOC-045 | FIT-FEAT-ATLAS | Protected; viewer/model/navigation/data/test paths pending FIT-003 |
| Nutrition | FTDOC-046 | FTDOC-008, FTDOC-022, FTDOC-021 | FIT-FEAT-NUTRITION | Protected; data/import/storage/test paths pending FIT-003 |
| Fitness feature research | Not a requirement by itself | FTDOC-009 | Research input only | Requires owner decision before scope adoption |
| Historical integration | Original integration sources not fully reconciled | FTDOC-018–024 | Cross-cutting | Verify exact source commits and surviving modules in FIT-003 |
| Multi-agent work | Not product requirements | FTDOC-001–006, FTDOC-011–014, FTDOC-025–032, FTDOC-043–044 | Development governance | Historical only; Parent Project laws control after approval |

## Required completion columns for FIT-003

For every actual requirement, create a stable requirement ID and record: verbatim source document/page/heading; original status; owner-approved interpretation; feature ID; architecture component; exact Android repository commit and file path; data/schema dependencies; test path and result; build/release evidence; known gap; and approval status.

Do not fill code or test links from memory, filenames or stale progress notes. Verify them against the relevant branch commit. Anatomy Atlas and Nutrition stay protected until the complete map is reviewed.

## FIT-002 model/asset traceability additions

| Requirement area | Source asset | Protected feature | Current code/test mapping |
|---|---|---|---|
| Anatomy Atlas model content | FTDOC-048 muscular.glb | FIT-FEAT-ATLAS | Exact model identity and provenance verified; renderer/loader/code/test mapping remains for FIT-003 |
| Anatomy Atlas model content | FTDOC-049 skeletal.glb | FIT-FEAT-ATLAS | Exact model identity and provenance verified; renderer/loader/code/test mapping remains for FIT-003 |

The 24 ChatGPT Library files are checksum-indexed separately in `EXTERNAL_ASSET_CHECKSUMS.csv`; their SHA-256 does not make them product requirements or authorize deletion of exact duplicates.
