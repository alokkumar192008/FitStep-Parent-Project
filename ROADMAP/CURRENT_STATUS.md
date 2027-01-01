# Current project status

**Snapshot:** 2027-01-02  
**Parent main:** `e70c5023f8c1171fa00225345dfdcc994db0c28b` — unchanged.  
**Android main:** `9544e555544b7562b557a9b0a875df9bf01b1e6d` — unchanged.  
**Android development:** `work/expand-v4-source` at `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`.

## Parent Project review branches

- FIT-001 `ai/chatgpt/FIT-001-city-foundation`, head `82ef0f0a51b09c18d97e4f43b69113c6b59097e6`, PR #2 draft/open/unmerged.
- FIT-002 `ai/chatgpt/FIT-002-library-preservation`, head `340326430d735a9335c39c82ee1815e97f69cfa4`, PR #4 draft/open/unmerged.
- FIT-003 `ai/chatgpt/FIT-003-android-audit`, task issue #5, registered as BR-PARENT-FIT-003; this branch carries the current Android history/spec/build audit and its handover.
- Parent main remains unchanged. All four observed Parent refs (main + 3 task branches) report unprotected. FIT-004 remains owner-controlled.
- PR #2 and PR #4 have no recorded human approval. Do not merge either governance proposal before the owner review requirement is fulfilled.

## FIT-003 — Android source/requirements audit

- Issue #5 and Parent audit branch registered.
- Android PR #3 (`chore/clean-repository-versioning`) was merged by explicit owner authorization into `work/expand-v4-source` at `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`; Android main was not touched.
- Android PR #1 was previously merged into development. Android PR #2 remains draft/open, awaiting independent verifier review.
- Seven Android refs were observed, including the temporary read-only PDF extraction helper; all report `protected=false`. The standalone Preview UI fix branch remains unclassified and preserved.
- Original FTDOC-046 is a private 15-page PDF, SHA-256 `c280c2f69a8df940cc6e2c0635012e157cf7c9f68f354d66cb6dc05886ca851c`. All pages were extracted and visually inspected. Its original bytes were not copied into the public Parent repository.
- The v1.0 reorganisation preserved the 5/5 Atlas and 6/6 Nutrition source blob IDs. No Atlas/Nutrition code, models, tests or data were modified.
- v1.0 remains a preview candidate, not a successful milestone or production release. Its artifact and source provenance are recorded in REGISTRY/BUILDS.yml.

## v1.0 CI evidence

PR-head `aa8c210a90d8ebfaf5b83f32f5772951807a15de`:
- APK/JVM build run #53110408458 passed with 45 tests, 0 failures, 0 ignored.
- API 35 emulator run #53110408532 passed.
- Repository layout run #53110408484 passed.

Merged development head `48c6661b27bd5fc381f0ddf998dd9bcd9bb9da42`:
- Build run #53197573626 passed. New artifact ID 18425545939; APK SHA-256 `512b4f56e8a9067a706b5f660b2c13bfccc468b4f1cf2d8e956d6588f5324c76`; 15,716,860 bytes.
- API 35 instrumentation run #53197573659 was still in progress at this snapshot. Do not mark the merge verification fully green until it completes successfully.

## FIT-002 — Central Library

- 49 manifest records: 45 exact Markdown snapshots and four private binary source pointers.
- 45/45 stored Markdown snapshots pass byte-size, source Git blob SHA-1 and SHA-256 recomputation in the latest FIT-002 CI baseline.
- Four private binary pointers have source SHA-1, exact byte size and SHA-256 recorded from original private bytes; CI validates pointer digest format/presence only.
- All 24 ChatGPT Library assets were materialized and SHA-256 hashed during FIT-002. Four exact duplicate groups are recorded; no copies were deleted.
- Requirement traceability now links to the FIT-003 page-group audit and its explicitly incomplete clause-to-code/test gates.

## Not verified / not activated

- No fresh physical-device acceptance for the v1.0 candidate on OPPO A9 / Android 11 is evidenced.
- v1.0 remains a candidate under the user's custom X.Y milestone rule; it is not a successful milestone until v2.0 exists and is accepted.
- GitHub branch protection/rulesets, required code-owner reviews, secret scanning and push protection are not confirmed active. The connected integration cannot access required administration endpoints.
- Nutrition data licensing/verification, additional Atlas variants, accessibility acceptance, Room DB encryption at rest, production signing and full release QA remain open.
- Multi-agent execution has not yet passed a formal fire drill.
- GitHub cannot reveal unpushed/uncommitted workstation changes; no claim is made that local-only work was recovered.

## Next verification route

1. Complete and record Android merge-head API 35 run #53197573659.
2. Run the Parent City validation and unit tests on the completed FIT-003 review branch.
3. Update the audit/handover with final results and open the stacked FIT-003 PR to FIT-002.
4. Keep FIT-001/FIT-002 governance proposals unmerged until owner review is recorded; proceed to FIT-004 only with required administration permissions.
