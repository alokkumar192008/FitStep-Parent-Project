# FitStep 3D Anatomy Atlas — Setup & Attribution

## Folder Layout (Acode / Termux / Android Chrome)

Keep the files in this exact folder structure so `viewer.js` can load both models cleanly:

```text
fitstep-anatomy/
├─ index.html
├─ viewer.js
├─ ATTRIBUTION.md
└─ models/
   ├─ muscular.glb
   └─ skeletal.glb
```

> **Note:** Your original `FitStep_v25.html` prototype was not modified and can stay untouched alongside or outside this folder.

### Running locally on Android (Termux)

```bash
cd /path/to/fitstep-anatomy
python -m http.server 8000
```

Then open `http://localhost:8000` in Chrome on Android. (Opening `index.html` via `file://` will not load ES modules or `.glb` files due to browser security rules.)

---

## Summary of Fixes Applied

1. **Canonical Alignment & Layered Mode (`skeletal.glb` + `muscular.glb`)**
   - Aligned both models into a single shared canonical coordinate frame (metres, `+Y` up, facing `+Z`, feet grounded at `y = 0`, height `1.75 m`, centred on `X = 0`).
   - Eliminated the ~400× unit mismatch between the BodyParts3D skeleton (`4.11` units centred at `Y = 0`) and Z-Anatomy musculature (`1671 mm` grounded near `Y = 0`) that previously caused microscopic bones, giant floating muscle masses, and empty viewports when switching systems.

2. **Reliable System Switching & Zero Blank Transitions (`viewer.js`)**
   - Removed the shared `_norm` transform that applied the first loaded model's scale to the second model.
   - Added canonical bounds detection with independent per-system normalization fallback for any future third-party GLBs.
   - Kept the outgoing system visible while a new system downloads/parses and guarded rapid taps with a switch token so Muscular ↔ Skeletal ↔ Layered transitions never flash an empty canvas.

3. **Mobile Portrait Framing & Material Polish (`viewer.js` + GLBs)**
   - Updated camera framing to use realistic anatomical-pose width (`0.72 m`) instead of a T-pose arm span (`1.84 m`), making the figure nearly 2× larger and clearer on portrait Android screens.
   - Quantized `skeletal.glb` with `KHR_mesh_quantization` and deduplicated 242 materials down to 2 warm cortical-bone materials (`4.98 MB → 3.39 MB`).
   - Upgraded `muscular.glb` from 1 flat pinkish material to 5 anatomically grouped crimson/terracotta/deep-stabilizer/distal materials so individual muscles separate visually.

4. **Real Anatomical Names & Dictionary Matching (`muscular.glb`, `skeletal.glb`, `index.html`)**
   - Renamed all 462 muscles from raw `STR-MUS-xxxx` IDs to their real anatomical names with left/right sides (from `extras.concept` + `extras.side`), and formatted all 242 bone names cleanly.
   - Expanded `index.html` to 35 educational entries covering 100% of skeletal bones and ~90%+ of muscles, while displaying the exact selected anatomical structure name in the bottom sheet.

5. **Honest Male / Female Variant Handling (`index.html` + `viewer.js`)**
   - Removed the misleading Male/Female toggle since only a single standard adult base model is currently used, replacing it with an honest `Standard adult anatomy (single base model)` indicator and an in-app **Sources** sheet.
   - Preserved `viewer.setVariant()` and optional `*_male.glb` / `*_female.glb` lookup in `viewer.js` for future expansion.

---

## Model Sources & Licenses

- **Skeletal System (`models/skeletal.glb`)**
  - **Source:** BodyParts3D 3.0 — © The Database Center for Life Science (DBCLS)
  - **License:** Creative Commons Attribution-ShareAlike 2.1 Japan (CC BY-SA 2.1 JP)
  - **Modifications:** Aligned to canonical metre scale (`1.75 m` height), quantized vertex attributes (`KHR_mesh_quantization`), deduplicated cortical bone materials, and formatted anatomical node names.

- **Muscular System (`models/muscular.glb`)**
  - **Source:** Z-Anatomy musculature (derived from BodyParts3D, © DBCLS)
  - **License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)
  - **Modifications:** Aligned via root transform to match the canonical skeletal coordinate frame, renamed all 462 nodes/meshes from `STR-MUS-xxxx` to human-readable anatomical names, and applied 5 regional anatomical PBR muscle materials while preserving `EXT_meshopt_compression`.

- **3D Engine (`viewer.js`)**
  - Uses Three.js r169 (MIT License), installed at build time and bundled into the app. The running Atlas does not fetch JavaScript libraries from a CDN.

When sharing or redistributing this viewer and its models, retain this `ATTRIBUTION.md` file and preserve the CC BY-SA share-alike license notices.
