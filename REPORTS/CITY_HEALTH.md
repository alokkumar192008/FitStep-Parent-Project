# City health report

**Snapshot date:** 2027-01-01  
**Status:** Initial baseline; automated reconciliation runs in CI.

## Required metrics

| Metric | Definition | Initial status |
|---|---|---|
| Registered branch coverage | Live refs present in the branch registry ÷ total live refs in each governed repository | Parent repo baseline: main and FIT-001 branch registered; CI must recompute |
| Build checksum coverage | Builds with source SHA and artifact/package checksum ÷ all recorded builds | Android v1.0 preview: source SHA, artifact archive SHA and APK SHA recorded |
| Markdown link pass rate | Valid local Markdown links ÷ all local links checked | CI computes |
| Registry integrity | Valid schemas and resolved cross-references ÷ all registry records | CI computes |
| Mean time to first review | Time from PR opened to first human review, over reporting window | Not yet measured |
| Stale-document count | Active docs not re-verified for N official releases or beyond the configured age threshold | No official Parent Project releases yet; N baseline not applicable |
| Open orphan tasks | Tasks without a live owner/next action | Must be zero or explicitly escalated |
| Unclassified active branches | Live branches without owner, task and purpose | Parent repo CI detects; Android audit pending |
| Unverified claims | Builds/releases/features with assertions but no linked evidence | Track as findings |

## Interpretation rules

- Report numerator and denominator. Do not display 100% when the denominator is zero; use N/A.
- A branch with unknown owner/task remains unclassified, not implicitly registered because its name exists.
- A successful CI check does not mean the human governance review or GitHub branch protection is active.
- Stale-document thresholds are configured only after each doc class has a verification cadence. Suggested starting thresholds: verify product requirements on every feature release; architecture maps on every architecture-changing PR; general process docs at least once per six months.
- Reviews and stale counts use UTC timestamps from GitHub where available.

## Current known risks

1. Main branch protection/rulesets require owner activation.
2. Android progress ledger contains stale snapshots that conflict with live branch/PR metadata.
3. Original PDFs/specifications have not yet been inventoried into the Library.
4. AI labels are self-declared; GitHub actor/signature must be retained as separate evidence.
5. Physical-device acceptance is not evidenced for the v1.0 preview.
