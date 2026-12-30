# Fasal Doctor — Crop Disease Check

**Built by Eizaz Sajid** — BS Artificial Intelligence, The Islamia University of Bahawalpur.
Live app: https://fasal-doctor-ermxyy7va8uuv7jdjnupcm.streamlit.app/ | Code: https://github.com/eizazsajid/fasal-doctor

## What is this?
A farmer takes a photo of a crop leaf. This app tells the disease
(or that the leaf is healthy) and gives simple advice in plain language.

The app speaks 7 languages: English, Urdu, Korean, Italian, German,
Chinese (Simplified) and Arabic. Pick a language at the top of the page.

It works for 12 crops and 52 leaf types:

| Crop | What it can find |
|---|---|
| Tomato | Bacterial spot, Early blight, Late blight, Leaf mold, Septoria leaf spot, Healthy |
| Potato | Early blight, Late blight, Healthy |
| Corn (Maize) | Common rust, Northern leaf blight, Healthy |
| Pepper (Bell) | Bacterial spot, Healthy |
| Wheat | Septoria, Yellow rust, Powdery mildew, Leaf rust (brown rust), Healthy |
| Rice | Bacterial leaf blight, Brown spot, Leaf blast, Healthy |
| Cotton | Leaf curl virus, Healthy |
| Orange (Citrus) | Citrus greening (Huanglongbing) |
| Mango | Anthracnose, Bacterial canker, Cutting weevil, Die back, Gall midge, Powdery mildew, Sooty mould, Healthy |
| Banana | Sigatoka leaf spot, Xanthomonas wilt, Healthy |
| Guava | Anthracnose, Canker, Dot, Rust, Healthy |
| Sugarcane | Banded chlorosis, Brown spot, Brown rust, Grassy shoot, Pokkah boeng, Sett rot, Smut, Viral disease, Yellow leaf, Healthy |

## Medicine dosage (dawa ki khurak)

For every disease the app now also shows a spray dose — but ONLY where an
official Pakistan dose was found: the PARC Pesticide Handbook 2018, the
AARI Faisalabad disease chart and papers, the Mango Research Institute
Multan, or a Pakistan product label. Generic chemical names only, never a
brand. Every dose comes with a safety line
(gloves and mask, no spraying in strong wind or before rain, keep children
and animals away, and follow the pack label if it says a different dose).

- **12 diseases have an official dose** (e.g. tomato/potato late blight,
  wheat rusts, rice blast and brown spot; plus mango anthracnose and mango
  powdery mildew from Pakistan-registered labels, added 26 Nov 2026).
- **7 diseases have no official Pakistan dose found** — the app says to ask
  the local agriculture office instead of guessing.
- **11 diseases have no cure / no spray needed** (cotton leaf curl virus,
  citrus greening, banana wilt, sugarcane viruses, grassy shoot, banded
  chlorosis, mango die back, sugarcane smut/sett rot/pokkah boeng) — the app
  says so and gives management advice instead of a spray (e.g. hot-water
  sett treatment at 52°C for 18 minutes).
- **18 diseases still have no dose checked yet** (7 from the first pass +
  7 mango/banana/sugarcane: bacterial canker, cutting weevil, gall midge,
  sooty mould, banana sigatoka, sugarcane brown spot and brown rust, plus
  the 4 new guava diseases below) — the app says so honestly.
- **Guava (new, 26 Nov 2026): no official Pakistan dose found for any of
  the 4 guava diseases** — the AARI Faisalabad disease chart has no guava
  row, and the Punjab (UAF) anthracnose paper is a lab test only, not a
  field dose. The only guava-specific label dose found anywhere is an
  Indian CIB&RC mancozeb label — not a Pakistan source, so it is NOT used.
  The app says so honestly for all 4 guava diseases in all 7 languages.
- **Held out on purpose:** mango die back chemical dose (carbendazim, 2005
  trial only — carbendazim is under residue pressure in Punjab since 2025)
  and the sugarcane sett-dip trio (mancozeb/carboxin/benomyl, AARI 2010 —
  benomyl's current registration is uncertain) are NOT shown as doses;
  the app shows the verified management and tells the farmer to ask the
  agriculture office for the current registered product.
- A dose is never invented. A wrong dose harms a farmer's crop.

## How good is it? (honest numbers)
- **Test accuracy: 88.4%** — tested on 4,088 leaf photos the model had
  never seen before (test split, 52 classes; 3,612 correct). Version 3
  was 89.0% on 47 classes, so accuracy stayed the same while the app
  learned 5 new guava leaf types.
- Best: **mango (96–100% correct) and orange greening (99%)** — but read
  the warning below: the mango number is probably too good to be true.
  Rice brown spot (97%), corn (97–100%), potato (89–97%) stay strong.
- **Guava is the new weakest area.** Guava healthy is found 98% of the
  time and guava rust 96% — but rust is over-called (precision 64%: other
  guava diseases often get called rust). Guava dot is found 68% of the
  time, **guava anthracnose only 41% and guava canker only 44%** — the
  guava diseases look alike and get mixed up with each other (and with
  healthy leaves). The guava disease classes had only 111–157 training
  photos each, far fewer than the other crops. More guava photos would
  help more than anything else.
- Weakest overall is still **wheat** — healthy leaves are found only 24%
  of the time, Yellow rust 50%, Powdery mildew 59%. Wheat photos are
  field photos (whole plants, not single clean leaves) and the wheat
  classes look alike. **Sugarcane smut (44% found)** and tomato Early
  blight (60% found) are also weak.
- Cotton leaf curl: 85% found (precision 99% — when it says leaf curl,
  it is almost always right; it sometimes misses it and says healthy).
  Banana healthy improved to 84% found (was 64% in v3).
- **Warning — mango accuracy is probably inflated.** The mango dataset
  (MangoLeafBD) has only about 1,800 distinct leaves; the other 2,200
  photos are zoomed/rotated copies of the same leaves, and there are no
  leaf IDs, so near-identical copies can sit in both the training and the
  test split. The real accuracy on a brand-new mango photo will be lower
  than 96–100%. The same warning does not apply to rice and cotton, whose
  splits were grouped by original photo.
- The app shows a confidence number with every answer. If confidence is
  low, do not trust it alone — ask your local agriculture office.

## How to run it on your own computer
1. Install Python 3.12.
2. Open a terminal in this folder and run:
   ```
   python3 -m venv venv
   ./venv/bin/pip install -r requirements.txt
   ```
   (On this machine the app is already installed in `venv/`.)
3. Start the app:
   ```
   ./run.sh
   ```
4. Open your browser at **http://127.0.0.1:7860**
5. Upload a clear photo of ONE leaf and read the result.

To run the Streamlit version instead:
```
./venv/bin/streamlit run streamlit_app.py
```
Then open **http://localhost:8501**.

## Files in this project
| File / folder | What it is |
|---|---|
| `app.py` | The web app (Gradio). Upload photo → disease + advice. |
| `streamlit_app.py` | The Streamlit version (the one that is live). |
| `train.py` | The v1 training script (MobileNetV2 transfer learning). |
| `train_v3.py` | The v3 training script (same recipe, 47 classes). |
| `train_v4.py` | The v4 training script (same recipe, 52 classes). |
| `prepare_v4_data.py` | Prepares the guava photos (train/val/test splits). |
| `prepare_v3_data.py` | Prepares the mango + banana + sugarcane photos (train/val/test splits). |
| `download_orange.py` | Downloads the orange photos from PlantVillage. |
| `patch_v3_advice.py` | Adds the 22 new classes + dosage lines to advice.py (all 7 languages). |
| `test_v3_predict.py` | Spot-checks the v3 model on one test photo per new class. |
| `data/` | 24,658 leaf photos: train 16,440 / val 4,130 / test 4,088. |
| `model/fasal_doctor_model_v4.keras` | The trained v4 model (about 22 MB). |
| `model/fasal_doctor_model_v3.keras` | The trained v3 model (about 22 MB, kept as backup). |
| `model/fasal_doctor_model.keras` | The trained v2 model (about 22 MB, kept as backup). |
| `model/fasal_doctor_model_v1.keras` | The v1 model (12 classes, kept as backup). |
| `model/class_names_v4.json` | The 52 class names the v4 model knows. |
| `model/class_names_v3.json` | The 47 class names the v3 model knows. |
| `model/class_names.json` | The 25 class names the v2 model knows. |
| `results/test_report_v4.txt` | Full v4 test results (accuracy per disease). |
| `results/test_report_v3.txt` | Full v3 test results (accuracy per disease). |
| `results/test_report_v2.txt` | Full v2 test results (accuracy per disease). |
| `results/test_report.txt` | Full v1 test results. |
| `requirements.txt` | Python packages needed (Gradio version). |
| `requirements_streamlit.txt` | Python packages needed (Streamlit version). |
| `run.sh` | One command to start the app. |
| `LICENSE` | MIT licence — Copyright (c) 2026 Eizaz Sajid. |

## Datasets (sources and licences)
| Crop | Source | Licence |
|---|---|---|
| Tomato, potato, corn, pepper | PlantVillage — https://github.com/spMohanty/PlantVillage-Dataset (Mohanty et al.) | Public dataset; cite Mohanty et al. |
| Wheat | Zenodo record 7307816, "Wheat Disease Dataset - Small" (John Innes Centre) | CC-BY-4.0 |
| Rice (diseases) | Zenodo record 15817084, "Rice Leaf Disease" | CC-BY-4.0 |
| Rice (healthy) | Hugging Face — Project-AgML/rice_leaf_disease_classification (Healthy_Rice_Leaf class) | Public dataset on Hugging Face |
| Cotton | GitHub — GoelBiju/Cotton-Disease-Identification (raw/ originals) | Public repo; no licence file in the repo |
| Orange (citrus greening) | PlantVillage — https://github.com/spMohanty/PlantVillage-Dataset (Mohanty et al.) | Public dataset; cite Mohanty et al. |
| Mango | Mendeley Data — MangoLeafBD (hxsnvwty3r); downloaded via its Hugging Face mirror (AfiqN/mango-leaf-disease) | **CC BY-NC 3.0 — non-commercial only** (see warning below) |
| Banana | Mendeley Data — BananaLSD (9tb7k297ff); downloaded via its Hugging Face mirror (Project-AgML/banana_leaf_disease_classification) | CC-BY-4.0 |
| Sugarcane | Mendeley Data (9twjtv92vk); downloaded via its Hugging Face mirror (Project-AgML/sugarcane_leaf_disease_classification) | CC-BY-4.0 |
| Guava | Mendeley Data — Guava Fruits and leaves Dataset (fspx44mwfp) | CC-BY-4.0 |

Notes on honest splits:
- The Zenodo rice set has 1,914 files but only 349 unique photos — the
  rest are augmented copies, and the zip's own train/val/test folders leak
  the same photo across splits. So the rice split is **group-aware**: all
  copies of one original photo go into a single split.
- The cotton leaf-curl class has only 125 unique originals plus 807
  augmented copies (`aug_lc_<N>_*.png`, where N is the original number).
  Its split is also **group-aware by original number**.
- The repo's pre-made cotton data/ split was NOT used, because its
  hygiene could not be verified.
- **Mango licence warning:** MangoLeafBD is CC BY-NC 3.0 — non-commercial.
  As long as the app stays free (no ads, no paid features), this is fine.
  If the app ever earns money, the mango classes must be retrained on a
  commercially licensed dataset first.
- **Guava download warning:** the downloaded guava zip's SHA-256 did NOT
  match the checksum published on the Mendeley page, so EVERY guava image
  was opened and fully decoded with PIL before training — 2,063 originals
  checked, 1 truncated file found and dropped. Only the ORIGINAL photos
  were used, never the zip's Augmented copies (near-duplicates would leak
  across splits). The guava split is group-aware by original photo.
- The mango split is **not** group-aware: MangoLeafBD has only about 1,800
  distinct leaves and no leaf IDs, so near-identical copies can sit in
  both the training and test splits (see the accuracy warning above).
  Banana and sugarcane used the mirrors' pre-made splits, re-split by the
  same rule as v2.

## How the model was trained (v4 — same recipe as v3)
- Model: MobileNetV2 (already trained on ImageNet) + a new small head.
- Image size 128×128, batch 32.
- Step 1: train only the new head, 10 epochs, lr 1e-3. Best check:
  **88.1% correct on validation photos** (epoch 9).
- Step 2: train the last 30 layers too, 5 epochs, lr 1e-5. It did not
  beat step 1 (best 87.7%), so the final model is the step-1 best
  checkpoint (same as v2).
- Final test (photos never used in training): **88.4% correct**
  (3,612 / 4,088). v3 was 89.0% on 47 classes; v4 is essentially the same
  while covering 52 classes, including the harder guava photos.

## How the model was trained (v3 — same recipe as v2)
- Model: MobileNetV2 (already trained on ImageNet) + a new small head.
- Image size 128×128, batch 32.
- Step 1: train only the new head, 10 epochs, lr 1e-3. Best check:
  **88.4% correct on validation photos**.
- Step 2: train the last 30 layers too, 5 epochs, lr 1e-5. Best validation
  **89.2%** (last epoch); the final model is the best checkpoint
  (restored weights). Unlike v2, fine-tuning helped this time.
- Final test (photos never used in training): **89.0% correct**
  (3,427 / 3,852). v2 was 89.3% on 25 classes; v3 is essentially the same
  while covering 47 classes, including the harder sugarcane and wheat
  field photos.

## How the model was trained (v2)
- Model: MobileNetV2 (already trained on ImageNet) + a new small head.
- Image size 128×128, batch 32.
- Step 1: train only the new head, 10 epochs, lr 1e-3. Best check:
  **89.3% correct on validation photos**.
- Step 2: train the last 30 layers too, 5 epochs, lr 1e-5. It did not
  beat step 1, so the final model is the step-1 model (same as v1).
- Final test (photos never used in training): **89.3% correct**
  (1,910 / 2,140). v1 was 90.3% on 12 classes; v2 is slightly lower
  because it covers 25 classes, including the harder wheat field photos.

## Put it live on the internet (deployment checklist)
The app is **already live** on free Streamlit Community Cloud:
https://fasal-doctor-ermxyy7va8uuv7jdjnupcm.streamlit.app/
The live app is deployed from the GitHub repo
https://github.com/eizazsajid/fasal-doctor (private since 26 Nov 2026 —
Streamlit Cloud was given access to private repos, so the app still works).
**Note (26 Nov 2026): the live app still runs the v3 model.** The v4 model,
advice and class names are staged in `../fasal-doctor-deploy/` and were
verified locally (Streamlit boots, HTTP 200, spot-check 3/5 on guava test
photos); they go live on the next push to GitHub — nothing was pushed yet.

To deploy it yourself: the files that go to GitHub/Streamlit are in
`../fasal-doctor-deploy/` — `streamlit_app.py`, `advice.py`,
`requirements.txt`, `fasal_doctor_model.keras`, `class_names.json`,
`README.md` and `LICENSE`. Streamlit needs Python 3.13 (not 3.14),
because tensorflow-cpu has no wheel for 3.14 — set it in the app's
Settings on Streamlit Cloud.

### What you do NOT need
- No payment, no credit card for the free options above.
- No domain name yet (the Streamlit link works on its own).
- Do NOT pay any agent or website to deploy this for you.
- Hugging Face Gradio Spaces now need a paid PRO plan ($9/month), so
  Streamlit Cloud (free) is used instead.

## Important notes
- This app gives a **first guess from a photo only**. It is not a doctor
  for plants. Always confirm with your local agriculture office before
  spraying any chemical.
- It only knows tomato, potato, corn, pepper, wheat, rice, cotton,
  orange, mango, banana, sugarcane and guava leaves. Other crops will
  give a wrong answer.
- The photo must show one clear leaf, in daylight, filling most of the
  picture.
- The app detects **disease, not nutrient deficiency** — that is a
  future version.


## Live demo

**Try Fasal Doctor live:** https://fasal-doctor-ermxyy7va8uuv7jdjnupcm.streamlit.app/

No sign-up is needed: pick a language, upload or take a photo of one clear leaf, and the app returns the most likely disease (or "healthy"), a confidence percentage, the top-3 guesses and plain-language advice. The free Streamlit host puts the app to sleep when it is unused, so the first visit after a quiet spell can take a minute to wake up — that delay is the host starting the app and loading the model, not a broken link.

## Screenshots

> Screenshot images are not committed to this repository yet, so this section is a placeholder with the exact shots to add — no broken image links. Until they are added, the [live demo](https://fasal-doctor-ermxyy7va8uuv7jdjnupcm.streamlit.app/) is the visual reference.

| Screenshot to add | What it should show | Suggested file |
|---|---|---|
| Home / upload screen | Language picker, crop photo upload and camera option | `docs/screenshots/home.png` |
| Result screen | Leaf photo with the predicted disease, confidence percentage and top-3 guesses | `docs/screenshots/result.png` |
| Advice screen | Plain-language advice and spray dosage in the selected language | `docs/screenshots/advice.png` |
| Mobile view | The same result flow on a phone-sized screen, as a farmer would see it | `docs/screenshots/mobile.png` |

To finish this section: save the four images under `docs/screenshots/` with the file names above, then replace this table with image embeds such as `![Home screen](docs/screenshots/home.png)`.

## Project architecture

Fasal Doctor is a single Streamlit app with the model, labels and advice kept as separate files, so each part can be updated without touching the others:

```text
Farmer's phone / browser
        |
        |  leaf photo (upload or camera)
        v
streamlit_app.py  (Streamlit UI, hosted on Streamlit Community Cloud)
        |-- resizes the photo to 128x128 and scales pixels to 0-1
        |-- fasal_doctor_model.keras  (MobileNetV2, ImageNet-pretrained,
        |                              fine-tuned; 52 crop/disease classes)
        |-- class_names.json          (maps each model output to a
        |                              crop + disease label)
        |-- shows top-3 guesses with confidence; warns when the top
        |   guess is under 50% confident
        |-- advice.py                 (per-disease advice, spray dosage
        |                              and translations in 7 languages)
        |-- optional feedback         (saved to Supabase when configured;
                                       the app runs normally without it)
        v
Disease name + confidence + simple advice, in the chosen language
```

| File | Role |
|---|---|
| `streamlit_app.py` | The whole app: language picker, photo upload/camera, image pre-processing, prediction, confidence display and result layout |
| `fasal_doctor_model.keras` | Trained MobileNetV2 model (transfer learning from ImageNet, then fine-tuned) covering 12 crops and 52 leaf classes |
| `class_names.json` | Ordered class labels that turn the model's numeric output into readable crop and disease names |
| `advice.py` | Advice text, medicine dosage and translations, kept apart from the UI so wording can be fixed without retraining or redeploying the model |
| `requirements.txt` | Pinned dependencies (Streamlit, TensorFlow CPU, Pillow, NumPy) for Streamlit Community Cloud |

Design choices worth noting:

- **Inference runs in the app itself** — there is no separate API server to host or pay for; Streamlit Cloud loads the `.keras` model once (cached) and predicts in-process.
- **Uncertainty is shown, not hidden** — the result includes a confidence percentage and the top-3 guesses, with an explicit warning below 50% confidence, because a wrong-but-confident disease name could lead to the wrong spray.
- **Advice is data, not code paths** — disease guidance and dosages live in `advice.py`, sourced from official references (see "Medicine dosage" above), and are only shown where an official dose was found.
- **Feedback is optional and fail-safe** — thumbs-up/down feedback is written to Supabase only when its secrets are configured; if it is missing or unreachable, diagnosis still works.
