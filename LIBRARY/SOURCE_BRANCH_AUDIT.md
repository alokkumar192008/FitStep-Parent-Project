# Android repository — branch and document audit

**Observed:** 2027-01-01  
**Repository:** `alokkumar192008/FitStep-Android-v4` (private)  
**Default branch:** `main`  
**Scope:** metadata, refs, PR states and document-bearing Git trees only. No source branch was edited.

## Live branch heads

| Branch | Head commit | Document content summary | Protected |
|---|---|---|---|
| `main` | `9544e555544b7562b557a9b0a875df9bf01b1e6d` | PDF + source ZIP; no project Markdown documents | false |
| `work/expand-v4-source` | `d3a7f5fea2669b5a8a76584dd92195f0170a3b23` | Primary expanded project, source history and most project documentation | false |
| `agent-team/bootstrap` | `8b7afe6d203a1fc2812e6f2e058966056f241ef9` | Bootstrap agent work; document content overlaps work/expand-v4-source | false |
| `agent-team/hybrid-control-plane` | `027d9284365f62b85965a2287a1d59e9b355cacc` | Hybrid provider-neutral agent system and updated collaboration documents | false |
| `chore/clean-repository-versioning` | `aa8c210a90d8ebfaf5b83f32f5772951807a15de` | Repository cleanup, v1.0 naming/versioning and moved historical documents | false |
| `feature/fitstep-preview-ui-fix` | `7645b43aecc4e4a427ea2c5c2aeb5aa80f41472c` | Feature/UI-fix branch with distinct attribution file and archive snapshots | false |

## Pull requests

| PR | Title | State | Head → base | Result |
|---:|---|---|---|---|
| #1 | Add mobile-first multi-agent coordination system | Closed, merged | `agent-team/bootstrap` → `work/expand-v4-source` | Merged to development branch, not main |
| #2 | Build hybrid provider-neutral multi-agent control plane | Open, draft | `agent-team/hybrid-control-plane` → `work/expand-v4-source` | Awaiting review |
| #3 | Organize FitStep repository and introduce v1.0 naming | Open, non-draft | `chore/clean-repository-versioning` → `work/expand-v4-source` | Awaiting review |

No listed Android PR is merged into Android `main`. The source repository's branches were all reported unprotected by the live branch listing.

## Document coverage

- Markdown path/branch occurrences: **118**
- Distinct Markdown blob contents: **45**
- Duplicate content is snapshotted once and all identical branch/path occurrences are recorded in `MANIFEST.csv` as aliases.
- Documents moved into `archive/` or `anatomy-source/` are treated as aliases only when the blob SHA-1 is exactly identical.
- Different blob SHA-1 values are retained separately even when filenames match.
- The main-branch original specification PDF is FTDOC-046; the application source archive is FTDOC-047.

## Source-of-truth caution

Git branch heads and PR state are authoritative for live repository status. The progress ledgers and `ACTIVE.md` documents are historical snapshots and can be stale. They are retained, not edited in the Android repository. Do not pick a winning branch document based only on recency or path.

## Next inspection

FIT-003 should compare PR diffs/reviews/commit ancestry; inspect the feature/UI fix history and agent-team handoffs; reconcile historical progress snapshots to GitHub commit and Actions evidence; map the exact requirement clauses to Android source paths, tests, builds and known issues. Never merge, rebase or delete Android branches during that audit.
