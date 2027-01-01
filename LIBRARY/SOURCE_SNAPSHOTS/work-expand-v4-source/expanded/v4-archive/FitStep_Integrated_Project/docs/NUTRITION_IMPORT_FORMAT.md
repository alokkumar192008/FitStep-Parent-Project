# FitStep Nutrition Attribution & `fsnut.import.v1` Import Format

FitStep supports **AI 2's canonical `fsnut.import.v1` JSON format** (`nutrition.importFsnutV1`) alongside its native catalog importer:
```json
{
  "format": "fsnut.import.v1",
  "dataset": {
    "name": "IFCT 2017 Verified Subset",
    "licence": "Confirm ICMR-NIN reuse terms",
    "attribution": "Longvah et al., Indian Food Composition Tables, ICMR-NIN Hyderabad, 2017",
    "verified_by": "Reviewer Name",
    "verified_on": "2026-12-27"
  },
  "foods": [
    {
      "id": "a001_rice",
      "name": "Rice, raw milled",
      "unit": "100g",
      "serving_g": 100,
      "category": "Grains",
      "region": "All India",
      "status": "verified",
      "nutrients": { "kcal": 356, "protein": 7.9, "carbs": 78.2, "fat": 0.5, "fibre": 2.8, "iron": 0.65, "calcium": 7.49, "vitB12": 0 }
    }
  ]
}
```
Validation rules: `dataset.name`, `dataset.licence`, and `dataset.attribution` are mandatory. Any item with `status: "verified"` is REJECTED unless `dataset.verified_by` and `dataset.verified_on` are both provided. Unknown/missing nutrients remain `null` (stored as `-1.0` sentinel in Room, never summed as zero).
