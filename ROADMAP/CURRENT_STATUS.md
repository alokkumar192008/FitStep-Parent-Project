# Current project status

**Date:** 2027-01-02  
**Parent Project:** Governance proposal remains on draft review branches; not merged to main.  
**Android app:** Separate private source repository.

## Verified repository state

- Parent main: e70c5023f8c1171fa00225345dfdcc994db0c28b (unchanged).
- FIT-001 branch: ai/chatgpt/FIT-001-city-foundation at 4c32e5563ea592d3e181656eb5ae7d78ac9817e0; PR #2 is draft/open/unmerged.
- FIT-002 branch: ai/chatgpt/FIT-002-library-preservation is stacked on FIT-001; its latest reviewed changes are on PR #4, draft/open/unmerged.
- Latest FIT-001 CI run: #53194101134 — passed.
- Latest FIT-002 CI run at this status snapshot: #53194565368 — passed.
- Both PRs have no human review approval yet. Do not merge governance proposals automatically.
- Parent rulesets list is empty and all three Parent branches report protected=false; FIT-004 remains owner-controlled.

## FIT-001 — governance foundation

- Constitution, operating manuals, separate branch procedures, maps, registries, schemas, templates and audit automation are present on the review branch.
- FIT-002's complete preservation task, issue #3 and branch #4 are registered; FIT-003, FIT-004 and FIT-005 remain in the central roadmap.
- The v1.0 candidate APK SHA-256 was corrected against the original 15,716,858-byte Library APK. Build-registry validation now rejects malformed source and artifact digest fields.
- No license has been selected. The repository is public, so visibility and disclosure need owner decisions before merge.

## FIT-002 — Library preservation

- 49 manifest records: 45 exact Markdown snapshots and four private binary source pointers.
- 45/45 stored Markdown snapshots pass byte-size, source Git blob SHA-1 and SHA-256 recomputation in CI.
- Four private binary pointers have source SHA-1, exact byte size and SHA-256 calculated from the original private bytes; CI validates pointer digest format/presence only.
- All 24 ChatGPT Library assets were materialized and SHA-256 hashed from original bytes during the task. Four exact duplicate pairs are recorded; no files were deleted. CI validates ledger digest format/status/duplicate groups, not the external file bytes.
- Requirement traceability is a navigation map, not yet clause-level requirement-to-code/test/build proof. That work belongs to FIT-003.
- No Android branch, PR, app code, UI, data, Atlas model or Nutrition feature was changed.

## Not verified / not activated

- No physical-device acceptance on OPPO A9 / Android 11 is evidenced for the v1.0 preview.
- v1.0 remains a candidate under the custom X.Y milestone rule; it is not a successful milestone.
- GitHub branch protection, required code-owner reviews, secret scanning and push protection are not confirmed active.
- Multi-agent execution has not yet passed a formal fire drill.

## Next technical task

FIT-003: reconcile all Android branches, PRs, commits, Actions and historical progress records; inspect the original master specification FTDOC-046 directly; map each requirement to exact app source paths, data contracts, tests and build evidence. Preserve Anatomy Atlas and Nutrition.
