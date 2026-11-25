# Fasal Doctor — Crop Disease Check

## What is this?
A farmer takes a photo of a crop leaf. This app tells the disease
(or that the leaf is healthy) and gives simple advice in plain English.

It works for 3 crops and 12 leaf types:

| Crop | What it can find |
|---|---|
| Tomato | Bacterial spot, Early blight, Late blight, Leaf mold, Septoria leaf spot, Healthy |
| Potato | Early blight, Late blight, Healthy |
| Corn (Maize) | Common rust, Northern leaf blight, Healthy |

## How good is it? (honest numbers)
- **Test accuracy: 90.3%** — tested on 1,126 leaf photos the model had
  never seen before.
- Best: corn leaves (98–99% correct).
- Weakest: Tomato Early blight — only 63% found correctly. It is often
  mixed up with other tomato diseases.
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

## Files in this project
| File / folder | What it is |
|---|---|
| `app.py` | The web app (Gradio). Upload photo → disease + advice. |
| `train.py` | The training script (MobileNetV2 transfer learning). |
| `finetune.py` | The second training step (fine-tuning, run after train.py). |
| `advice.py` | Simple English advice for each disease. |
| `download_data.py` | Downloads the leaf photos from the public PlantVillage dataset. |
| `build_manifest.py` | Lists the photos to download (GitHub API, no git clone). |
| `test_app.py`, `test_app2.py` | Small tests that check the app on real test photos. |
| `data/` | 6,752 leaf photos: train 4,500 / val 1,126 / test 1,126. |
| `model/fasal_doctor_model.keras` | The trained model (about 10 MB). |
| `model/class_names.json` | The 12 class names the model knows. |
| `results/test_report.txt` | Full test results (accuracy per disease). |
| `requirements.txt` | Python packages needed. |
| `run.sh` | One command to start the app. |

## Dataset
Photos come from the public **PlantVillage** dataset
(https://github.com/spMohanty/PlantVillage-Dataset) — 54,305 leaf photos
by Mohanty et al. This project uses a subset: tomato, potato and corn,
400 photos per class for training.

## How the model was trained
- Model: MobileNetV2 (already trained on ImageNet) + a new small head.
- Image size 128×128, batch 32.
- Step 1: train only the new head, 10 epochs. Best check: 91.4% correct
  on validation photos.
- Step 2: train the last 30 layers too, 5 epochs. It did not beat step 1
  (89.1%), so the final model is the step-1 model.
- Final test (photos never used in training): **90.3% correct**.

## Put it live on the internet (deployment checklist)
Nothing is deployed yet. To put it online you need these accounts
(all free) and steps:

### Option A — Hugging Face Spaces (easiest, recommended)
1. Create a free account at https://huggingface.co (email + password).
2. Create a new Space: choose **Gradio** as the SDK, **CPU basic (free)**.
3. Upload these files to the Space: `app.py`, `advice.py`,
   `requirements.txt`, and the `model/` folder
   (`fasal_doctor_model.keras` + `class_names.json`).
4. The Space builds by itself and gives you a public link like
   `https://huggingface.co/spaces/<your-name>/fasal-doctor`.
5. Share that link with farmers.

### Option B — Streamlit Cloud (needs GitHub)
1. Create a free GitHub account at https://github.com.
2. Put this whole project folder in a new GitHub repository.
3. Create a free account at https://streamlit.io (sign in with GitHub).
4. Deploy the repository. Note: the app is written for Gradio, so it
   would first need a small rewrite for Streamlit.

### What you do NOT need
- No payment, no credit card for the free options above.
- No domain name yet (the Space link works on its own).
- Do NOT pay any agent or website to deploy this for you.

## Important notes
- This app gives a **first guess from a photo only**. It is not a doctor
  for plants. Always confirm with your local agriculture office before
  spraying any chemical.
- It only knows tomato, potato and corn leaves. Other crops will give a
  wrong answer.
- The photo must show one clear leaf, in daylight, filling most of the
  picture.
