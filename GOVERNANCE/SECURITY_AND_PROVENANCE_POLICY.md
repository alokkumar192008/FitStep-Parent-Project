# Security and provenance policy

- Never commit API keys, passwords, access tokens, signing keys, personal secrets or private user data.
- Use GitHub Actions secrets or an approved secret manager; least privilege and rotation are mandatory.
- Enable repository secret scanning and push protection where available; these are GitHub settings and must be checked by the owner.
- Use Dependabot for supported dependency and GitHub Actions updates. Review updates instead of blindly auto-merging.
- Record declared AI identity, responsible principal, GitHub actor/integration, commit author/committer, signature verification, workflow identity and review separately.
- A self-declared agent name is not cryptographic identity. Do not describe an unsigned or API-mediated commit as signed.
- Use verified GPG/SSH signing for release/security-sensitive commits once key ownership and recovery are established. Signing keys remain outside this repository.
- Produce an SBOM for application release artifacts. Preferred target format is CycloneDX JSON, with SPDX accepted when required by consumers. The exact Gradle plugin/version and generation task must be audited in the Android repository before enforcement.
- Keep dependency versions, provenance, artifact hashes and release attestations traceable.
