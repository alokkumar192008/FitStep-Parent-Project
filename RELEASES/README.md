# Release and artifact office

Do not commit APK/AAB binaries into the Git repository. APKs/AABs and generated archives belong in GitHub Actions artifacts or GitHub Releases. Store their workflow URL, artifact ID, expiry, archive digest, package digest, size and exact source commit in REGISTRY/BUILDS.yml.

A release record links to a version record and its milestone evidence. Candidate builds are not automatically public/stable releases. The product's custom X.Y success rule is defined in GOVERNANCE/VERSIONING_RULES.md.

The current Android v1.0 preview artifact is recorded as a candidate. Re-check artifact expiry before download: Actions artifact 18390230361 is scheduled to expire on 2027-01-31.
