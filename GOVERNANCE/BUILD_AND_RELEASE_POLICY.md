# Build, artifact and release policy

Every build receives a unique Build ID and records repository, exact branch/ref, source commit SHA, task, producer/declared agent, accountable principal, workflow run ID and URL, timestamp, toolchain/runner, build variant, test results, artifact name/URL/ID, artifact archive digest, APK or package digest, size, and disposition (experiment, candidate, accepted, released, failed).

Do not commit APKs, AABs, generated archives, caches or other large binary artifacts to source history. Keep source documents in the Library; use Git LFS for binary source documents only when justified by size and repository policy. Store build outputs in GitHub Actions artifacts or GitHub Releases, and keep hash/provenance metadata in BUILDS.yml.

A successful workflow is evidence about that exact commit and workflow. It does not automatically establish device acceptance, production signing, release approval, or the custom successful-milestone condition. Physical-device testing must name the device/OS and tester; emulator results are distinct.

Release signing keys are never placed in this repository, issues, prompts or ordinary registries. Key access and signing changes require human review and the security procedure.
