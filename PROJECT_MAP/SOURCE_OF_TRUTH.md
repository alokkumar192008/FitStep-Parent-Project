# Source-of-truth hierarchy

| Subject | Primary authority | Supporting evidence |
|---|---|---|
| Project laws | Approved Constitution and governance amendments | Git history, CODEOWNERS, required reviews/checks |
| Product requirements | Preserved original source document and approved amendments | Requirement index, ADRs, acceptance criteria |
| Current app source | FitStep-Android-v4 exact Git commit | Branch/PR and test/build evidence |
| Current parent control plane | This repository's approved default-branch commit | PRs, CI and release history |
| Branch existence/head | GitHub live refs | BRANCHES.yml metadata and reconciliation report |
| Branch purpose/owner/task | BRANCHES.yml + TASKS.yml | GitHub issue/PR |
| Build result | GitHub Actions workflow run | BUILDS.yml and artifact digests |
| Release/milestone status | VERSIONS.yml after owner approval | Release record, PR, tests, checksums |
| Contributor identity | Human principal plus GitHub actor/signature evidence | AGENTS.yml declaration |
| Historical work | Git commits, PRs, workflow logs and immutable originals | Timeline/progress/handover summaries |

If a registry disagrees with live GitHub metadata, trust neither blindly. Record the mismatch, inspect the exact event and reconcile through a reviewed change.

## FIT-002: document identity and provenance

The original master handoff PDF remains the primary historical requirements source at the private Android repository's exact `main` commit. Its verified Git blob SHA-1 is `f22bc02b6e8494181d6a12f55e73d8afbb39e7f5`; verified byte size is 7,252,636; verified SHA-256 is `c280c2f69a8df940cc6e2c0635012e157cf7c9f68f354d66cb6dc05886ca851c`. Its derived implementation audit is not a replacement for the original.

The original `FitStep_v4.zip` source archive remains in the private Android repository and is not copied into this public Parent Project. Its source Git blob SHA-1 is `d019ecfea3ed06449fe431b75f292249e39d7cd2`; byte size is 7,998,522; SHA-256 is `28b03efbb27053249380632c7e044479c2e796ed6b6fb4e601222365fa1fe32a`. The same bytes appear under the cleanup branch's `archive/original/FitStep_v4_original.zip`.

Forty-five unique Markdown source blobs are snapshotted under `LIBRARY/SOURCE_SNAPSHOTS/` with imported Git blob SHA-1 equal to the source blob SHA-1. The manifest records all 118 branch/path occurrences as aliases. These snapshots are historical evidence; their presence does not automatically make their content current policy.

The Android source repository is private, whereas this Parent Project is public. The source application ZIP and raw source PDF are therefore referenced by immutable source identity rather than copied as directly downloadable private binaries. No Android APK is committed to this repository.
