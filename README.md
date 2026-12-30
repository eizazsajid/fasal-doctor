# Fasal Doctor — Crop Disease Check

**Built by Eizaz Sajid** — BS Artificial Intelligence, The Islamia University of Bahawalpur.

**Live demo:** https://fasal-doctor-ermxyy7va8uuv7jdjnupcm.streamlit.app/ (free account sign-in required before checking a crop)

A farmer takes a photo of a crop leaf. This app identifies the disease (or that the leaf is healthy), shows a confidence score with the top-3 guesses, and gives simple advice in plain language.

The app speaks **7 languages: English, Urdu, Korean, Bengali, Spanish, Chinese (Simplified) and Arabic**. Pick a language at the top of the page.

It works for **12 crops and 52 leaf classes**:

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

## Architecture

Fasal Doctor is a single Streamlit app with the model, labels and advice kept as separate files, so each can be updated without touching the others. Inference runs in the app itself — there is no separate API server to host or pay for; Streamlit Community Cloud loads the `.keras` model once (cached) and predicts in-process.

```text
Farmer's phone / browser
        |
        |  sign in, choose language, upload or photograph one leaf
        v
streamlit_app.py — UI, image pre-processing (128x128),
                   prediction, confidence + top-3 display
        |                         |
        v                         v
fasal_doctor_model.keras    advice.py — plain-language advice,
(MobileNetV2, 52 classes)   spray dosage and translations
        |                   (7 languages)
        v
class_names.json — ordered labels for the model's output

Optional: thumbs-up/down feedback is written to Supabase only
when its secrets are configured; if they are missing the app
still runs.
```

## Methodology

- **Model:** MobileNetV2 (pre-trained on ImageNet) with a new classification head — transfer learning rather than training from scratch.
- **Data:** 24,658 leaf photos across the 12 crops, split into train 16,440 / validation 4,130 / test 4,088 (sources and licences below).
- **Training (current v4 model, 52 classes):** images resized to 128×128, batch size 32. Step 1 trained only the new head for 10 epochs (learning rate 1e-3; best validation accuracy 88.1% at epoch 9). Step 2 fine-tuned the last 30 layers for 5 epochs (learning rate 1e-5); it did not beat step 1 (best 87.7%), so the step-1 model was kept.
- **Split hygiene:** where a dataset contains augmented copies of the same original photo (rice, cotton, guava), all copies of one original were kept in a single split (group-aware splitting), so near-duplicates cannot leak between training and test. The mango split is **not** group-aware — see Limitations.
- **Advice and dosage:** disease guidance lives in `advice.py` as data, not code paths. A spray dose is shown **only** where an official Pakistan dose was found (PARC Pesticide Handbook 2018, the AARI Faisalabad disease chart and papers, the Mango Research Institute Multan, or a Pakistan product label); generic chemical names only, never brand names. 12 diseases have an official dose; for the rest the app says to ask the local agriculture office instead of guessing. **A dose is never invented — a wrong dose harms a farmer's crop.**

## Results (honest numbers)

- **Test accuracy: 88.4%** — 3,612 of 4,088 held-out test photos classified correctly (52 classes).
- Best areas: mango (96–100% per class) and orange greening (99%) — but see the mango warning under Limitations. Rice brown spot reaches 97%.
- Guava is a weak area: healthy 98% and rust 96% recall, but rust precision is only 64% (over-called), guava anthracnose 41% and guava canker 44% — the guava diseases look alike and are confused with each other.
- Weakest overall is wheat: healthy leaves found only 24% of the time, Yellow rust 50%, Powdery mildew 59%. Sugarcane smut (44%) and tomato Early blight (60%) are also weak.
- Cotton leaf curl: 85% recall with 99% precision — when it says leaf curl, it is almost always right.

## How to run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Then open http://localhost:8501 and upload a clear photo of **one** leaf. (On Streamlit Community Cloud, Python 3.13 is required because tensorflow-cpu has no wheel for Python 3.14.)

## Repository structure

This repository contains only the deployable app; training scripts, datasets and earlier model versions are kept locally and are not in Git.

| File | Role |
|---|---|
| `streamlit_app.py` | The whole app: sign-in, language picker, photo upload/camera, pre-processing, prediction, confidence display |
| `fasal_doctor_model.keras` | Trained MobileNetV2 model (v4, 52 classes, 12 crops) |
| `class_names.json` | Ordered class labels that turn the model's numeric output into readable crop and disease names |
| `advice.py` | Advice text, medicine dosage and translations in 7 languages, kept apart from the UI |
| `requirements.txt` | Dependencies for Streamlit Community Cloud (Streamlit, TensorFlow CPU, Pillow, NumPy, Supabase) |
| `LICENSE` | MIT licence — Copyright (c) 2026 Eizaz Sajid |

## Datasets (sources and licences)

| Crop | Source | Licence |
|---|---|---|
| Tomato, potato, corn, pepper | PlantVillage — https://github.com/spMohanty/PlantVillage-Dataset (Mohanty et al.) | Public dataset; cite Mohanty et al. |
| Wheat | Zenodo record 7307816, “Wheat Disease Dataset - Small” (John Innes Centre) | CC-BY-4.0 |
| Rice (diseases) | Zenodo record 15817084, “Rice Leaf Disease” | CC-BY-4.0 |
| Rice (healthy) | Hugging Face — Project-AgML/rice_leaf_disease_classification (Healthy_Rice_Leaf class) | Public dataset on Hugging Face |
| Cotton | GitHub — GoelBiju/Cotton-Disease-Identification (raw/ originals) | Public repo; no licence file in the repo |
| Orange (citrus greening) | PlantVillage — https://github.com/spMohanty/PlantVillage-Dataset (Mohanty et al.) | Public dataset; cite Mohanty et al. |
| Mango | Mendeley Data — MangoLeafBD (hxsnvwty3r); downloaded via its Hugging Face mirror (AfiqN/mango-leaf-disease) | **CC BY-NC 3.0 — non-commercial only** |
| Banana | Mendeley Data — BananaLSD (9tb7k297ff); downloaded via its Hugging Face mirror (Project-AgML/banana_leaf_disease_classification) | CC-BY-4.0 |
| Sugarcane | Mendeley Data (9twjtv92vk); downloaded via its Hugging Face mirror (Project-AgML/sugarcane_leaf_disease_classification) | CC-BY-4.0 |
| Guava | Mendeley Data — Guava Fruits and leaves Dataset (fspx44mwfp) | CC-BY-4.0 |

Notes on the data:

- The Zenodo rice set has 1,914 files but only 349 unique photos (the rest are augmented copies), so the rice split is group-aware by original photo. The cotton leaf-curl class likewise has only 125 unique originals plus 807 augmented copies, split group-aware by original number; the source repo's pre-made cotton split was not used because its hygiene could not be verified.
- **Mango licence:** MangoLeafBD is CC BY-NC 3.0 (non-commercial). The app is free, with no ads or paid features; if it ever earned money, the mango classes would need retraining on a commercially licensed dataset first.
- **Guava download:** the downloaded guava zip's SHA-256 did not match the checksum published on the Mendeley page, so every guava image was opened and fully decoded with PIL before training; 2,063 originals were checked, 1 truncated file was dropped, and only the original photos were used (never the zip's augmented copies).

## Limitations

- This app gives a **first guess from a photo only**. It is not a plant doctor: always confirm with your local agriculture office before spraying anything.
- It only knows the 12 crops and 52 classes listed above, and it detects **disease, not nutrient deficiency**.
- The photo must show one clear leaf, in daylight, filling most of the picture. Cluttered field photos, multiple leaves or poor light will reduce accuracy.
- **Mango accuracy is probably inflated.** MangoLeafBD has only about 1,800 distinct leaves and no leaf IDs, so near-identical copies can sit in both the training and test splits; the 96–100% mango figures should be read with that warning.
- Wheat, guava diseases, sugarcane smut and tomato Early blight are comparatively weak (see Results). The app shows a confidence number and top-3 guesses with every answer — if confidence is low, do not trust it alone.
- Spray dosage is shown only where an official Pakistan source was found; 18 diseases have no dose checked yet, and some have no cure or need no spray. Where no dose is shown, ask the local agriculture office.
