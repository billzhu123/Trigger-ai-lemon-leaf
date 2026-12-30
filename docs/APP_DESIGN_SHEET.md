# App Design Sheet — Lemon Leaf Health Assistant


## Architecture Overview

```text
[1. Input]        User gives a lemon leaf photo path (.jpg/.jpeg/.png) + optional
                  "Watered or rained in the last 3 days? (yes/no/skip)"
     │
     ▼
[2. Checks]       validate_image_input(): file exists, allowed extension (.jpg/.jpeg/.png),
                  non-empty file <= 10 MB, readable image dimensions >= 64×64 px
     │
     ▼
[3. Model]        Team's own model predicts (label, confidence) across 9 lemon leaf classes:
                  Healthy Leaf, Deficiency Leaf, Dry Leaf, Anthracnose, Bacterial Blight,
                  Citrus Canker, Curl Virus, Sooty Mould, Spider Mites
     │
     ▼
[4. Rules]        apply_care_rules():
                  - Reject out-of-range confidence (not in [0, 1])
                  - If confidence < 0.60 -> "not_sure" (ask for clearer retake)
                  - If Dry Leaf AND recently_watered == True -> warn about drainage/root rot
                  - If Dry Leaf AND not recently watered -> check soil 2 inches deep first
                  - If disease/pest -> advise confirming on nearby leaves before spraying
     │
     ▼
[5. Response]     Clear, honest grower message showing predicted class, confidence,
                  care category, and safe next inspection step
```

---

## Box 1: Users and Screen
* **Who uses it:** Backyard lemon/citrus tree owners, community garden volunteers, and students checking tree leaves weekly on a laptop or phone.
* **Screen / Front-end:**
  * Interactive command-line tool (`python3 app/app.py`) prompting for a leaf photo path and optional recent-watering question, then printing the validated result.
  * Simple Streamlit or Gradio web page with:
    1. Image upload box (`Upload 1 clear lemon leaf photo`)
    2. Checkbox (`Watered or rained in last 3 days?`)
    3. `Check Leaf` button
    4. Result card showing predicted condition, confidence %, care category, and next-step advice.

---

## Box 2: Inputs
| Input | Type | Allowed Values / Constraints | Required? |
| :--- | :--- | :--- | :--- |
| `image_path` | Image file path | `.jpg`, `.jpeg`, or `.png`; readable non-empty file ≤ 10 MB; width & height ≥ `64×64` px (one centered leaf in bright, even light) | Yes |
| `recently_watered` | Optional boolean | `yes` (`True`), `no` (`False`), or blank (`None`) — watered or rained in last 3 days | No |

---

## Box 3: Rules Around the AI
1. Reject wrong file extensions (`.txt`, `.pdf`, `.gif`), missing/empty files, files > 10 MB, or images smaller than `64×64` px. Invalid inputs never reach the model.
2. If model confidence `< 0.60`, do not guess or suggest a treatment — return `"Not sure"` and ask for a clearer photo.
3. A single photo cannot distinguish underwatering from root rot/overwatering. If `Dry Leaf` is predicted and `recently_watered=True`, warn the user to check drainage/roots instead of watering more; otherwise advise testing soil 2 inches deep.
4. For any of the 6 disease/pest classes (`Anthracnose`, `Bacterial Blight`, `Citrus Canker`, `Curl Virus`, `Sooty Mould`, `Spider Mites`), instruct the user to check nearby leaves and consult a local gardening extension guide before applying sprays.

---

## Box 4: Responses
| Scenario / Outcome | Exact Message Returned |
| :--- | :--- |
| Unsupported file type | `"Please upload a .jpg, .jpeg, or .png photo of a single leaf."` |
| Missing / unreadable / empty file | `"We could not open that image file. Please check the file and try again."` |
| File > 10 MB | `"This image file is larger than 10 MB. Please upload a smaller photo."` |
| Image < `64×64` px | `"This image is too small to inspect clearly. Please upload a sharper photo (at least 64x64 pixels)."` |
| Low confidence (`< 0.60`) | `"Not sure about this leaf photo. Please retake the picture in bright, even light with one leaf centered."` |
| `Healthy Leaf` (`≥ 0.60`) | `"This leaf looks healthy. Keep up your regular watering and inspection routine."` |
| `Deficiency Leaf` (`≥ 0.60`) | `"Possible nutrient deficiency detected (Deficiency Leaf). Check yellowing patterns across several leaves and consider a balanced fruit-tree fertilizer or soil test."` |
| `Dry Leaf` (`recently_watered` is `False`/`None`) | `"Possible water or heat stress (dry leaf). Check soil moisture 2 inches below the surface before watering deeply."` |
| `Dry Leaf` (`recently_watered` is `True`) | `"Dry leaf signs detected, but you noted recent watering or rain. Check soil drainage and roots before adding more water."` |
| Disease / pest class (`≥ 0.60`) | `"Possible <label> detected. Inspect nearby leaves to confirm symptoms and consult a local gardening extension guide before applying treatment."` |

---

## Box 5: Tests
All checks, rules, and responses are verified automatically via `python3 tests/test_app_rules.py`:
1. `leaf_notes.txt` → rejected (`Please upload a .jpg, .jpeg, or .png...`).
2. `does_not_exist.jpg` → rejected (`We could not open that image file...`).
3. `32×32` image → rejected (`This image is too small to inspect clearly...`).
4. `> 10 MB` image → rejected (`This image file is larger than 10 MB...`).
5. `Citrus Canker` at confidence `0.45` → `"Not sure about this leaf photo..."`.
6. `Healthy Leaf` at `0.92` → healthy guidance message.
7. `Deficiency Leaf` at `0.84` → nutrition/soil-test guidance message.
8. `Dry Leaf` at `0.80` (`recently_watered=False`) → soil moisture 2-inch check message.
9. `Dry Leaf` at `0.80` (`recently_watered=True`) → drainage/root check warning.
10. `Citrus Canker` at `0.88` → cautious confirm-before-treating message.
11. End-to-end baseline (`MajorityClassBaselineModel("Healthy Leaf", 0.155)`) → triggers `"Not sure"` because 0.155 < 0.60!
12. Stratified 60/20/20 split (`random_state=42`), validation Accuracy / Macro-F1 / Non-Healthy Recall.
