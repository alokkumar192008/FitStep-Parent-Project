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
