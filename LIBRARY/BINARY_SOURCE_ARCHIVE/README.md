# Private binary source records

The source Android repository is private, while FitStep Parent Project is public. FIT-002 deliberately does not publish these binary source files into the Parent Project.

| ID | Original file | Private source ref | Git blob SHA-1 | Bytes | SHA-256 | Status |
|---|---|---|---|---:|---|---|
| FTDOC-046 | FitStep_Master_AI_Handoff_Specification (1).pdf | `main` @ `9544e555544b7562b557a9b0a875df9bf01b1e6d` | `f22bc02b6e8494181d6a12f55e73d8afbb39e7f5` | 7,252,636 | `c280c2f69a8df940cc6e2c0635012e157cf7c9f68f354d66cb6dc05886ca851c` | Original retained in private Android repo; byte count and both hashes verified |
| FTDOC-047 | FitStep_v4.zip | `main` @ `9544e555544b7562b557a9b0a875df9bf01b1e6d` | `d019ecfea3ed06449fe431b75f292249e39d7cd2` | 7,998,522 | `28b03efbb27053249380632c7e044479c2e796ed6b6fb4e601222365fa1fe32a` | Original retained in private Android repo; duplicate path on cleanup branch has same blob SHA |

Exact source links (require authenticated access):

- [Original handoff PDF](https://github.com/alokkumar192008/FitStep-Android-v4/blob/main/FitStep_Master_AI_Handoff_Specification%20(1).pdf)
- [FitStep v4 source archive](https://github.com/alokkumar192008/FitStep-Android-v4/blob/main/FitStep_v4.zip)

## Verification method

The base64 content returned by the GitHub file endpoint is line-wrapped. Verification removed only base64 whitespace, decoded the data, checked exact byte length, computed the Git object identity using `SHA1("blob " + byte_length + NUL + bytes)`, and computed SHA-256 over the original bytes. Both computed Git blob IDs match the source tree IDs exactly.

## Why the binaries are not duplicated here

The source archive contains private application source. Publishing it from the private Android repository into the public Parent Project would expose the app source. The PDF may also contain internal product requirements. Their private originals remain untouched; their full provenance is recorded here. If the owner later makes the Parent Project private or approves publication, import can be done as raw files or a dedicated private artifact store with the same checksums.


## Additional protected Anatomy Atlas model assets

| ID | Asset | Private source branch/path | Git blob SHA-1 | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| FTDOC-048 | muscular.glb | `work/expand-v4-source:expanded/v4-archive/FitStep_Integrated_Project/FitStep_3D_Anatomy_Atlas_Fixed/fitstep-anatomy/models/muscular.glb` | `2097c33f82101c4fd4630458d397e9c74bb548cd` | 7,578,288 | `86b6d78902d07ffbb2700d33afb78c3f61496a85f8acbf903d75c94b7fa7dfd5` |
| FTDOC-049 | skeletal.glb | `work/expand-v4-source:expanded/v4-archive/FitStep_Integrated_Project/FitStep_3D_Anatomy_Atlas_Fixed/fitstep-anatomy/models/skeletal.glb` | `350116fb99196e3d3c52afbaa6d1155278239f0d` | 3,550,172 | `bcc3a8cc4f449e9210b39d70a7a528e39d3a482e6394870bb0e913417f6fd0c3` |

The cleanup branch renamed/moved these model assets to `anatomy-source/fitstep-anatomy/models/`; exact Git blob identities show the content was preserved. They are source assets for the protected Anatomy Atlas and are not copied into the public Parent Project.

