# City health report

**Snapshot date:** 2027-01-02  
**Status:** FIT-003 report/registry changes are on the review branch; final Parent CI must confirm the post-audit metrics.

## Current live branch inventory

| Metric | Current result | What it proves |
|---|---:|---|
| Registered Parent branches | 4/4 | Live Parent refs observed: main, FIT-001, FIT-002 and FIT-003; all are present in REGISTRY/BRANCHES.yml |
| Android branches | 7 | Live GitHub refs are inventoried in REPORTS/ANDROID_REPOSITORY_AUDIT.md; one is an isolated spec-extraction helper |
| Android protected branches | 0/7 | GitHub reports protected=false for each observed Android branch |
| Parent protected branches | 0/4 | GitHub reports protected=false for each observed Parent branch |

## Latest verified Parent CI baseline before FIT-003 additions

| Metric | Previous baseline | Interpretation |
|---|---:|---|
| Registry/schema integrity | 6/6 | The six structured registry files validated against their schemas |
| Markdown local links | 134/134 | All links in the then-current Parent docs resolved; new FIT-003 documents require a fresh scan |
| City audit unit tests | 14/14 | All governance/Library audit tests passed; a fresh run is required for current head |
| Library source snapshots | 45/45 | CI recomputed source Git blob SHA-1 and SHA-256 from stored snapshot bytes |
| Private binary pointers | 4/4 | CI validated digest format/presence; raw private bytes are not in the public repository |
| External Library digest records | 24/24 | CI validated digest format, status claims and duplicate groups; original external bytes are not available to CI |
| External exact duplicate groups | 4 | Recorded exact duplicate groups remain retained; no copy was deleted |
| Build digest format coverage | 1/1 | The prior baseline validated the then-current build source/artifact digest formats |

The report and handover added for FIT-003 are now part of the review branch. Do not reuse the pre-FIT-003 link/test denominators as if they were measured on this current head; refresh from the new FIT-003 CI run before merging.

## Current Android build integrity

- Candidate v1.0 source commit: `aa8c210a90d8ebfaf5b83f32f5772951807a15de`.
- Candidate merged to development: `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`; Android main unchanged.
- Merge-head Build run #53197573626 passed and generated artifact #18425545939.
- APK: 15,716,860 bytes; SHA-256 `512b4f56e8a9067a706b5f660b2c13bfccc468b4f1cf2d8e956d6588f5324c76`.
- Merge-head API35 run #53197573659 passed 15/15 emulator instrumentation tests on exact commit 48c6661. This evidence is separate from PR-head CI.
- v1.0 is a preview candidate, not a production-signed release or successful feature milestone.

## Interpretation rules

- Report numerator and denominator. Do not display 100% when the denominator is zero; use N/A.
- A successful CI check does not mean the human governance review or GitHub branch protection is active.
- Snapshot hashes are recomputed from bytes stored in Parent. Private-pointer and external Library hashes were calculated from original bytes during FIT-002; Parent CI only validates ledger fields because it cannot access those bytes.
- A branch with unknown owner/task remains unclassified, not implicitly registered because its name exists.
- Reviews and stale counts use UTC timestamps from GitHub where available.

## Current known risks and owner controls

1. Parent repo is public. The owner still owns the public-disclosure decision for its 45 historical source snapshots.
2. No repository license has been selected. Do not describe this repository as open source until the owner decides and records it.
3. Parent and Android branches are currently unprotected; FIT-004 tracks owner-controlled ruleset activation.
4. GitHub secret-scanning and push-protection settings could not be verified with the current integration permissions.
5. Android physical-device acceptance is not evidenced for the v1.0 candidate.
6. Nutrition values are unverified; IFCT source use is blocked on licensing/permission.
7. Anatomy Atlas has one packaged standard adult base model; no alternative variants are evidenced.
8. Formal accessibility, Room database encryption at rest, production signing, supported-device matrix and full release QA remain open.
9. AI names are self-declared; GitHub actor/signature evidence must remain separate.
