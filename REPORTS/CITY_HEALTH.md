# City health report

**Snapshot date:** 2027-01-02  
**Status:** FIT-003 review PR #6 is open/non-draft/mergeable. Current reviewed head passed Parent City validation run #53199085279.

## Current live branch inventory

| Metric | Current result | What it proves |
|---|---:|---|
| Registered Parent branches | 4/4 | Live Parent refs observed: main, FIT-001, FIT-002 and FIT-003; all are present in REGISTRY/BRANCHES.yml |
| Android branches | 7 | All live Android refs are inventoried in REPORTS/ANDROID_REPOSITORY_AUDIT.md; includes one isolated spec-extraction helper |
| Android protected branches | 0/7 | GitHub reports protected=false for each observed Android branch |
| Parent protected branches | 0/4 | GitHub reports protected=false for each observed Parent branch |

## FIT-003 current-head validation

[Parent City validation run #53199085279](https://github.com/alokkumar192008/FitStep-Parent-Project/actions/runs/53199085279) passed on PR #6 head `f667574f6b37e587c2bf2b94c95cb2fb920b5404`.

| Metric | Result | Interpretation |
|---|---:|---|
| Registry/schema integrity | 6/6 | All six structured registry files validated against schemas |
| Markdown local links | 143/143 | All local Markdown links in the checked branch resolved |
| City audit unit tests | 14/14 | All governance/Library audit tests passed |
| Library manifest records | 49 | 45 exact Markdown snapshots + four private binary source pointers |
| Source snapshots | 45/45 | CI recomputed SHA-256 from stored snapshot bytes (and checked source Git blob identity) |
| Private binary pointers | 4 | Pointer digests/format are validated; private raw bytes are not in public Git |
| External Library asset digest records | 24/24 | CI validates ledger entries and duplicate grouping; original external bytes are not in public Git |
| Live Parent branch reconciliation | 4/4 | All live refs registered; no stale or unregistered branches |
| External exact duplicate groups | 4 | Exact duplicates remain retained; no copies deleted |

## Android v1.0 build integrity

- Candidate source commit: `aa8c210a90d8ebfaf5b83f32f5772951807a15de`.
- Merged development head: `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`; Android main remains unchanged.
- Merge-head Build run #53197573626 passed and generated artifact #18425545939.
- APK: 15,716,860 bytes; SHA-256 `512b4f56e8a9067a706b5f660b2c13bfccc468b4f1cf2d8e956d6588f5324c76`.
- Merge-head API35 run #53197573659 passed 15/15 emulator instrumentation tests.
- v1.0 remains a preview candidate, not a production-signed release or successful feature milestone.

## Interpretation rules

- Report numerator and denominator. Do not display 100% when the denominator is zero; use N/A.
- A successful CI check does not mean the human governance review or GitHub branch protection is active.
- Snapshot hashes are recomputed from bytes stored in Parent. Private-pointer and external Library hashes were calculated from original bytes during FIT-002; Parent CI validates ledger fields because it cannot access those private/external bytes.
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
