# Registries

These YAML files store project metadata that GitHub does not know: purpose, task, responsible principal, declared agent, target version, feature scope, approval and lifecycle. GitHub remains authoritative for live refs, commit metadata, PR state, workflow conclusions and artifact availability. CI reconciles the two.

Do not hand-copy GitHub-owned fields when they can be fetched. Preserve exact base/source SHAs where they establish historical provenance. Every YAML file is checked against a JSON Schema under schemas/. Keep IDs stable and never reuse them.

The registries are not a substitute for issues/PRs. Each record links to its GitHub object. A mismatch is a city-health finding and must be fixed by a reviewed change.
