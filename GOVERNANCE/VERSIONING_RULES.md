# FitStep product versioning law

This is FitStep's custom X.Y convention. It is not Semantic Versioning.

## Meaning

- X is the feature-generation number. A new user-visible feature increments X and resets Y to 0.
- Y is a fix/refinement iteration within the same feature generation. Bug fixes, stability improvements, polish and refinements that do not introduce a new feature increment Y.
- Example: v1.0 → v1.1 → v1.2 for fixes/refinements; a new feature generation becomes v2.0.
- Android versionCode remains a separate monotonically increasing platform build number. It must never be derived by lexicographic comparison of the display version.

SemVer's major/minor/patch meanings differ: SemVer major is breaking change, minor is backward-compatible feature, patch is backward-compatible fix. FitStep X combines feature-generation behavior across SemVer major/minor; FitStep Y behaves like patch. Never silently convert this scheme to SemVer.

## Candidate and success rule

A build/version is a candidate until evidence is recorded. Under the owner's requested rule, the latest candidate in series vX.N is formally marked a successful milestone when v(X+1).0 is created and the milestone record is reviewed and frozen. Earlier candidates in that series remain prototypes. Merely naming a build v(X+1).0 is insufficient: it must have an exact source commit, successful required build/tests, artifact and SHA-256, release notes, acceptance evidence and human approval.

The successful milestone is immutable historical evidence. Never rewrite its SHA, artifact or test result.

## Edge cases and explicit exception path

- If the next feature generation never arrives, the default rule leaves the series unpromoted. The owner may explicitly promote a candidate to successful by a dated, human-approved ADR. This is an exception, not an automatic shortcut.
- Once v(X+1).0 exists, the preceding successful series is frozen as a milestone. A critical fix should normally land in the current series. A legacy maintenance patch may be issued only if the owner has declared a support window and records it as a maintenance descendant of the frozen milestone; it does not replace or rewrite the historical milestone.
- If no legacy support window exists, do not publish vX.(N+1) after promotion. Fix forward in the current series.
- A rollback does not reuse a version number. Create a new candidate with a documented rollback/restore relationship.
- Parallel branches may produce candidates, but only one canonical build may claim a given release version. Conflicting claims are blocked pending human resolution.
- A failed build does not become a release. A skipped or unbuilt number is documented; version numbers are not reused.
- A candidate is not a user-facing stable release merely because an APK exists. The Versions registry records product milestone state separately from app-store/public availability.

## Required milestone evidence

Product/version, predecessor and successor, exact source repository/ref/SHA, exact build ID, artifact URL, artifact SHA-256 and APK SHA-256 where applicable, toolchain, tests, acceptance evidence, release notes, approval principal and date, status, and supersession/maintenance relationships.

## Current FitStep checkpoint

The v1.0 preview build is recorded as a candidate. The v2.0 feature-generation milestone has not been evidenced in this Parent Project. Therefore v1.0 is not marked successful under the default rule.
