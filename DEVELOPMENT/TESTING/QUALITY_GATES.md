# Quality gates

## Repository/control-plane gates

- All registry YAML parses and validates against its JSON Schema.
- Registry IDs are unique and cross-references resolve.
- A pull-request branch exists in BRANCHES.yml and maps to a known task and agent/person.
- GitHub live branch refs reconcile with registered refs; unknown branches are reported and block the PR check until registered or explicitly dispositioned.
- Local Markdown links resolve.
- Unit tests for audit tooling pass.

## Product/app gates

App-specific build/test requirements remain in FitStep-Android-v4 and the controlling requirements. The Parent Project records run IDs and exact source SHAs; it does not duplicate app workflows.

## Human judgment gates

Reviewers decide whether documentation was appropriately updated, whether tests cover the acceptance criteria, whether original requirements are respected, and whether protected features remain unchanged. A PR checkbox is evidence of an assertion, not an automated proof.

## Device acceptance

Emulator and physical-device evidence are distinct. Record exact model, Android version, build SHA/APK checksum, tester, date, test steps and outcomes. Never infer real-device success from CI.
