# ADR-0001: Keep the Parent Project and Android source in separate repositories

- Status: Proposed
- Date: 2027-01-01
- Task: FIT-001
- Decision authority: Human project owner

## Context
The user created a distinct FitStep-Parent-Project repository while the FitStep Android source already lives in FitStep-Android-v4. Duplicating Android source in the control plane would create competing sources of truth and difficult synchronization.

## Proposed decision
Keep the Parent Project as the central control plane for governance, original-document cataloguing, registries, maps, multi-agent coordination and cross-repository build/release provenance. Keep Android implementation, tests and APK workflows in FitStep-Android-v4. Link using exact repository, ref, commit, PR, workflow and artifact identifiers.

## Alternatives
- Monorepo: one repository containing governance and app source.
- Full source mirroring: duplicate Android code in the Parent Project.
- Separate repositories without central registry.

## Consequences
One authoritative owner exists for each file. Cross-repository changes need coordinated task and PR records. The Parent Project must preserve exact source SHAs and avoid stale snapshots. Original documents can be indexed centrally after non-destructive intake.

## Approval
Requires human owner approval before status becomes accepted.
