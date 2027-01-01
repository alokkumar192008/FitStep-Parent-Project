# Product requirements and protected-feature preservation

Original requirements are primary historical evidence. Do not rewrite an original PDF, source document, plan, diagram, or prompt to make it match the implementation. Keep an immutable original and create a separate normalized/canonical interpretation with source page, section, file and checksum references.

Before changing a feature:
1. Find the controlling requirements and all amendments.
2. Read the feature map, architecture, prior implementation and acceptance tests.
3. Identify data migrations, offline behavior, accessibility, privacy, backup/restore and backward compatibility impacts.
4. State what stays unchanged and how regression tests will prove it.
5. Obtain explicit approval for protected areas or any requirement change.
6. Record the decision in an ADR and update the feature registry after review.

Anatomy Atlas and Nutrition are protected. This does not freeze all future development; it means no silent removal, scope reduction, content replacement or behavior change. Verified nutrient data, model variants and other claims must remain evidence-based.
