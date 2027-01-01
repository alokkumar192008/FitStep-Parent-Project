# Documentation, city-map and file-layout maintenance

The approved directory layout is a navigable contract, not a suggestion. Every new file must have a canonical district, a clear purpose and a map/index entry when it is durable project knowledge.

Before creating a file, search for an existing canonical record. Do not create alternate copies with suffixes such as final, final2, latest, or new. Use history/versions rather than competing names.

When changing a path:
1. Check all inbound links and references.
2. Obtain the required review if the path is authoritative or archival.
3. Move/rename without changing file content unless a separate approved change exists.
4. Update the manifest, maps, README links, registries and workflows.
5. Verify that originals and Git history remain traceable.
6. Record the old and new paths in the changelog.

When changing behavior, update the feature map and tests. When changing architecture, update the architecture map and create/update an ADR. When adding a dependency, update dependency/SBOM records. When producing a build, update its build record. Every task closes with updated status and a handover.

CI can validate YAML, schemas, Markdown syntax, links and required template fields. Humans/reviewers decide whether a particular code change genuinely requires a new document; a checkbox is evidence for review, not an automated truth claim.
