# Security office

Security work is governed by GOVERNANCE/SECURITY_AND_PROVENANCE_POLICY.md. Never place credentials or signing keys in the repository.

Owner activation checklist:
- Enable secret scanning and push protection.
- Enable Dependabot alerts and security updates.
- Review GitHub Actions permissions and pin/upgrade third-party actions using an approved policy.
- Configure branch rulesets and mandatory human review.
- Define signing-key custody, rotation, recovery and release signing.
- Generate a CycloneDX JSON SBOM from the Android Gradle build; record it with each release artifact.
- Review private-repository access, AI provider data handling and least-privilege tokens.

The presence of this file or Dependabot configuration does not prove these GitHub settings are enabled.
