# Feature map and protection status

This map identifies protected areas known from the project owner's instructions. It is not yet a complete feature catalogue.

| Feature ID | Area | Protection | Inventory status | Source of truth |
|---|---|---|---|---|
| FIT-FEAT-ATLAS | Anatomy Atlas | Protected: no silent removal, replacement or behavior regression | Detailed requirement/source/test inventory pending | Android repository and original specification documents |
| FIT-FEAT-NUTRITION | Nutrition | Protected: preserve existing nutrition data and functionality | Detailed source/requirements inventory pending | Android repository and original specification documents |

## Rules

Before changing any feature, inspect its original requirements, implementation, data ownership, dependencies, UI, tests, known issues and prior decisions. Update this map with exact source links and acceptance criteria after the audit.

New features receive a stable feature ID, owner, status, requirement links, code paths, dependencies, test coverage and release/version lineage. Deprecated features remain indexed with a retirement decision and migration path; they are not erased from history.

## FIT-002 source links and protection

- Anatomy Atlas requirement context: original master handoff (FTDOC-046), master specification implementation audit (FTDOC-008), architecture/feature inventory (FTDOC-007), and source-attribution records (FTDOC-016 and FTDOC-045). The two attribution variants remain separate because their blob SHAs differ.
- Nutrition requirement context: original master handoff (FTDOC-046), master specification implementation audit (FTDOC-008), nutrition import format (FTDOC-022), and integration register (FTDOC-021).
- These are requirement and history pointers, not permission to change implementation. Anatomy Atlas and Nutrition remain protected. Code paths, data contracts, tests, dependencies and acceptance criteria must be mapped against the exact Android commit in FIT-003 before either feature is edited.
- The master spec audit is a derived interpretation; where it conflicts with the original handoff PDF, record the discrepancy for owner review and do not silently replace the source requirement.

## FIT-002 model asset inventory

The protected Anatomy Atlas source assets are indexed separately from Markdown requirements and architecture documentation:

| Feature | Asset ID | Source asset | Status |
|---|---|---|---|
| FIT-FEAT-ATLAS | FTDOC-048 | muscular.glb | Protected private-source pointer; exact SHA-1/size/SHA-256 verified |
| FIT-FEAT-ATLAS | FTDOC-049 | skeletal.glb | Protected private-source pointer; exact SHA-1/size/SHA-256 verified |

No model contents or Anatomy Atlas implementation files were changed. Detailed viewer/model/code/test linkage remains an FIT-003 activity.
