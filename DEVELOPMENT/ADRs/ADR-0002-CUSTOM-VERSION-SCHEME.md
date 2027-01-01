# ADR-0002: Preserve FitStep custom X.Y product versioning

- Status: Proposed
- Date: 2027-01-01
- Task: FIT-001

## Context
The owner defined X as new feature generation and Y as fixes/refinements, with a successful milestone triggered by the creation of the next feature generation's .0 version.

## Proposed decision
Retain the custom FitStep X.Y convention. Explicitly document its difference from SemVer, keep Android versionCode independent, distinguish candidate from milestone/release, freeze evidence on promotion, and define a human-approved exception/maintenance policy.

## Alternatives
Adopt SemVer; use calendar versioning; treat every APK tag as stable.

## Consequences
Registries and release workflows must enforce unique candidate/release claims and preserve exact source/build provenance. An APK build alone cannot mark a successful milestone.

## Approval
Requires human owner approval before status becomes accepted.
