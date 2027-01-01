# City health report

**Snapshot date:** 2027-01-02  
**Status:** Live Parent Project CI baseline; governance approval and platform protection remain owner-controlled.

## Current measured metrics

| Metric | Current result | What it actually proves |
|---|---:|---|
| Registered Parent branches | 3/3 | All live Parent refs are present in the branch registry |
| Registry/schema integrity | 6/6 | All six structured registries validate against their schemas |
| Markdown local links | 134/134 | All scanned local Markdown links resolve |
| City audit unit tests | 14/14 | All current governance/Library audit unit tests pass |
| Library source snapshots | 45/45 | CI recomputed source Git blob SHA-1 and SHA-256 from the stored snapshot bytes |
| Private binary pointers | 4/4 | CI validated digest format/presence; raw private bytes are not in this public repository and are not re-hashed by CI |
| External Library digest records | 24/24 | CI validated digest format, status claims and duplicate groups; original ChatGPT Library bytes are not available to CI |
| External exact duplicate groups | 4 | Four duplicate groups have consistent recorded SHA-256 values; no copy was deleted |
| Build digest format coverage | 1/1 | Source SHA-1 and artifact/APK SHA-256 fields have valid formats; this is not a re-hash of the external APK/archive bytes |

## Interpretation rules

- Report numerator and denominator. Do not display 100% when the denominator is zero; use N/A.
- A successful CI check does not mean the human governance review or GitHub branch protection is active.
- Snapshot hashes are recomputed from bytes stored in the Parent repository. Private-pointer and external Library hashes were calculated from their original bytes during FIT-002; CI only validates their ledger fields because it cannot access those bytes.
- A branch with unknown owner/task remains unclassified, not implicitly registered because its name exists.
- Reviews and stale counts use UTC timestamps from GitHub where available.

## Current known risks and owner controls

1. Parent repository is public. The owner must decide whether the 45 historical source snapshots are appropriate for public disclosure.
2. No repository license has been selected. Do not describe this repository as open source until the owner makes and records that legal decision.
3. Main and task branches are currently unprotected; the rulesets API returned an empty list. Owner activation is tracked by FIT-004.
4. GitHub secret-scanning and push-protection settings could not be verified with the current integration permissions.
5. Android progress ledgers and PR history require the FIT-003 reconciliation.
6. Physical-device acceptance is not evidenced for the v1.0 preview.
7. AI names are self-declared; GitHub actor/signature evidence must remain separate.
