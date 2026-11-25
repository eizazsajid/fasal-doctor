# Fasal Doctor — Crop Disease Check

**Built by Eizaz Sajid** — BS Artificial Intelligence, The Islamia University of Bahawalpur.
Live app: https://fasal-doctor-ermxyy7va8uuv7jdjnupcm.streamlit.app/ | Code: https://github.com/eizazsajid/fasal-doctor

## What is this?
A farmer takes a photo of a crop leaf. This app tells the disease
(or that the leaf is healthy) and gives simple advice in plain language.

The app speaks 7 languages: English, Urdu, Korean, Italian, German,
Chinese (Simplified) and Arabic. Pick a language at the top of the page.

It works for 7 crops and 25 leaf types:

| Crop | What it can find |
|---|---|
| Tomato | Bacterial spot, Early blight, Late blight, Leaf mold, Septoria leaf spot, Healthy |
| Potato | Early blight, Late blight, Healthy |
| Corn (Maize) | Common rust, Northern leaf blight, Healthy |
| Pepper (Bell) | Bacterial spot, Healthy |
| Wheat | Septoria, Yellow rust, Powdery mildew, Leaf rust (brown rust), Healthy |
| Rice | Bacterial leaf blight, Brown spot, Leaf blast, Healthy |
| Cotton | Leaf curl virus, Healthy |

## How good is it? (honest numbers)
- **Test accuracy: 89.3%** — tested on 2,140 leaf photos the model had
  never seen before (test split, 25 classes).
- Best: corn leaves (97–100% correct), rice brown spot (98%), pepper (96–97%).
- Weakest: **wheat** — Powdery mildew only 44% found, Yellow rust 60%,
  Leaf rust 64%. Wheat photos are field photos (whole plants, not single
  clean leaves) and the wheat classes look alike, so the model mixes them
  up. More wheat photos would help. Tomato Early blight is also weak
  (65% found) — the same weakness as the first version.
- Cotton leaf curl: 80% found (precision 99% — when it says leaf curl,
  it is almost always right; it sometimes misses it and says healthy).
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
| `train_v2.py` | The v2 training script (same recipe, 25 classes). |
| `finetune.py` | The second training step (fine-tuning, run after train.py). |
| `advice.py` | Simple advice for each disease, in 7 languages. |
| `advice_v2_data.py` | The new crops' advice (pepper, wheat, rice, cotton). |
| `merge_advice_v2.py` | Merges the new advice into advice.py. |
| `download_data.py` | Downloads the leaf photos from the public PlantVillage dataset. |
| `build_manifest.py` | Lists the photos to download (GitHub API, no git clone). |
| `prepare_v2_data.py` | Prepares the pepper + wheat photos (train/val/test splits). |
| `prepare_rice_data.py` | Prepares the rice photos (group-aware split, see below). |
| `prepare_cotton_data.py` | Prepares the cotton photos (group-aware split, see below). |
| `download_cotton.py` | Downloads the cotton photos from GitHub. |
| `test_app.py`, `test_app2.py` | Small tests that check the app on real test photos. |
| `data/` | 12,996 leaf photos: train 8,668 / val 2,188 / test 2,140. |
| `model/fasal_doctor_model.keras` | The trained v2 model (about 22 MB). |
| `model/fasal_doctor_model_v1.keras` | The v1 model (12 classes, kept as backup). |
| `model/class_names.json` | The 25 class names the model knows. |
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
https://github.com/eizazsajid/fasal-doctor (public).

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
- It only knows tomato, potato, corn, pepper, wheat, rice and cotton
  leaves. Other crops will give a wrong answer.
- The photo must show one clear leaf, in daylight, filling most of the
  picture.
- The app detects **disease, not nutrient deficiency** — that is a
  future version.
