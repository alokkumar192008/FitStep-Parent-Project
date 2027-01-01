# External FitStep artifacts — ChatGPT Library inventory

**Inventory captured 2027-01-01: 24 objects.** These objects remain in the user's ChatGPT File Library and are indexed here by name, size and timestamp. They are not GitHub source-tree files. No APK or private source ZIP is copied into the public Parent Project.

## Source and project ZIPs

| Artifact | Size (bytes) | Added | Classification |
|---|---:|---|---|
| FitStep-2.3.1-KVM-enabled-Profile-Strength-Atlas-Preview.zip | 22,862,283 | 2026-12-27 | Source/preview snapshot |
| FitStep-Parent-Project-bootstrap.zip | 81,203 | 2027-01-01 | Parent governance bootstrap archive |
| FitStep-Profile-Strength-Atlas-Preview.zip | 22,873,401 | 2026-12-28 | Source/preview snapshot |
| FitStep_2_3_1_Atlas_Fullscreen_Flex_Fix_Source.zip | 8,244,230 | 2026-12-28 | Source snapshot for fullscreen fix |
| FitStep_2_3_1_Offline_Atlas_Source.zip | 8,243,657 | 2026-12-28 | Source snapshot for offline Atlas |
| FitStep_2_3_1_Source(1).zip | 8,240,938 | 2026-12-28 | Duplicate-named source upload; hash before deduplication |
| FitStep_2_3_1_Source.zip | 8,240,938 | 2026-12-27 | Source upload |
| FitStep_v1.0_Source.zip | 23,944,356 | 2027-01-01 | v1.0 source bundle; reconcile to exact commit |

## APK and build artifacts

| Artifact | Size (bytes) | Added | Classification |
|---|---:|---|---|
| FitStep_Atlas_Preview_2.2.3.apk | 15,669,991 | 2026-12-27 | Historical APK |
| FitStep_Atlas_Preview_2.2.3(1).apk | 15,669,991 | 2026-12-27 | Duplicate-named APK; hash before deduplication |
| FitStep_2_3_1_Profile_Strength_Atlas_Preview.apk | 15,714,784 | 2026-12-27 | Historical APK |
| FitStep_2_3_1_Profile_Strength_Atlas_Preview(1).apk | 15,714,784 | 2026-12-28 | Duplicate-named APK; hash before deduplication |
| FitStep_2_3_1_Atlas_Fullscreen_Fix.apk | 15,714,895 | 2026-12-28 | Historical fullscreen APK |
| FitStep_2_3_1_Atlas_Offline_Diagnostics.apk | 15,716,679 | 2026-12-28 | Diagnostics APK |
| FitStep_2_3_1_Atlas_Fullscreen_Flex_Fix.apk | 15,716,849 | 2026-12-28 | Historical fullscreen APK |
| FitStep_v1.0.apk | 15,716,858 | 2027-01-01 | v1.0 candidate; previously recorded SHA-256 747649243bd32f69ecbb4de34a5fef14df86c09385267121c555ff267db28d76 |

## Reports, research and screenshots

| Artifact | Size (bytes) | Added | Classification |
|---|---:|---|---|
| FitStep_V4_Master_Spec_Audit_Report.pdf | 36,179 | 2026-12-27 | Derived audit, not original specification |
| FitStep Parent Project: Governance & Knowledge Architecture | 75,416 | 2027-01-01 | Governance research report |
| 1000126904.webp | 34,710 | 2026-12-27 | UI screenshot |
| 1000126940.webp | 30,896 | 2026-12-27 | UI screenshot |
| 1000126946.webp | 64,682 | 2026-12-27 | UI screenshot |
| Screenshot_2026-12-27-23-38-09-24_1b6211f71329986ee9d64d9ab487cb90.webp | 30,896 | 2026-12-27 | UI screenshot |
| Screenshot_2026-12-27-23-38-45-74_fc704e6b13c4fb26bf5e411f75da84f2.webp | 25,768 | 2026-12-27 | UI screenshot |
| Screenshot_2026-12-28-09-05-38-85_1b6211f71329986ee9d64d9ab487cb90.webp | 8,462 | 2026-12-28 | UI screenshot |

## Handling policy

- APKs are build outputs, not source-of-truth. Store them in Actions artifacts/releases or the external artifact library with checksums and build provenance.
- SHA-256 has now been calculated from all 24 original ChatGPT Library files. Four exact duplicate pairs are identified in the checksum ledger; no original or duplicate has been deleted.
- The custom milestone rule remains controlling: a vX.Y series is not successful until the next major feature number X+1.0 is produced and accepted; v1.0 remains a candidate until then.
- FIT-003 must reconcile the already-hashed ZIP/APK artifacts to exact Android commits and GitHub Actions build runs. Do not delete any Library copy until the owner approves a retention decision.


## FIT-002 byte-integrity verification — 2027-01-02

[Downloadable-by-repository checksum ledger](EXTERNAL_ASSET_CHECKSUMS.csv) contains SHA-256 for every one of the 24 materialized original Library objects (total 228,672,846 bytes). The files were materialized from their existing Library file IDs with no warnings; the exact byte length of every materialized file matches the Library metadata.

Four exact duplicate pairs were verified by full-file SHA-256:

| Duplicate group | First Library name | Second Library name | Shared SHA-256 |
|---|---|---|---|
| IMG-001 | `1000126940.webp` | `Screenshot_2026-12-27-23-38-09-24_1b6211f71329986ee9d64d9ab487cb90.webp` | `31e8c35b9700af61ffa50aded68120d83192dd6ffe83ed150c6601eae62113c0` |
| APK-231-PREVIEW | `FitStep_2_3_1_Profile_Strength_Atlas_Preview(1).apk` | `FitStep_2_3_1_Profile_Strength_Atlas_Preview.apk` | `38a22d77be05443ac6a55be0174506530c5370d9cdaee8a4ffb4a42dde91f308` |
| ZIP-231-SOURCE | `FitStep_2_3_1_Source(1).zip` | `FitStep_2_3_1_Source.zip` | `691cd0474b7ddfbe358f316050f0f49ac295c87b62d25c238e7944983e5f5295` |
| APK-223-PREVIEW | `FitStep_Atlas_Preview_2.2.3(1).apk` | `FitStep_Atlas_Preview_2.2.3.apk` | `23325116bd5f28dc696bc4ae71ffb1af0964c4ea690d2c39c9aca8e480ed9ff2` |

The v1.0 APK's observed SHA-256 is `747649243bd32f69ecbb4de34a5fef14df86c09385267121c555ff267db28d76`, matching the previously recorded v1.0 candidate checksum. Its candidate status is unchanged; the project's special major-to-major success rule still applies.

The checksum ledger identifies duplicates only. It does not authorize deletion, overwriting or consolidation.


## Verification boundary

The 24 original files were materialized from the user's ChatGPT Library and SHA-256 was calculated over each exact original byte stream during FIT-002. GitHub Actions does not have access to those external Library bytes. The automated Library audit validates each ledger digest's 64-character hexadecimal format, recorded materialization/verification status, byte-size field, asset IDs and duplicate-group consistency; it does **not** recompute the 24 external file hashes. The per-file SHA-256 values are the task's recorded results from the original materialized files. By contrast, CI reads and recomputes SHA-256 and Git blob SHA-1 for the 45 Markdown snapshots stored in this repository.
