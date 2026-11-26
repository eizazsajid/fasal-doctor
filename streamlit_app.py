"""Fasal Doctor - Streamlit web app.

Upload a photo of a crop leaf (tomato, potato, corn/maize, pepper, wheat,
rice or cotton) and the app tells you the disease (or healthy), how sure
it is, and simple advice.

This is the Streamlit version of app.py (Gradio). Same model, same
128x128 preprocessing, same advice text from advice.py.

The app speaks 7 languages (English, Urdu, Korean, Italian, German,
Chinese, Arabic). Only the displayed text is translated - the model,
the prediction logic and the 25 classes are exactly the same.

The Streamlit header (Fork / GitHub buttons, menu, footer) is hidden with
CSS so the app looks like a standalone product. The language defaults to
Urdu, and a short how-to guide is shown on the page itself.

Run locally:  streamlit run streamlit_app.py
Then open http://localhost:8501 in your browser.
Deploy free on Streamlit Community Cloud with requirements_streamlit.txt.
"""
import json
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

from advice import (
    LANGUAGES,
    get_advice,
    get_display_name,
    get_ui_text,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _find_file(name):
    """Look in model/ first, then in the app folder (flat upload layout)."""
    for candidate in (
        os.path.join(BASE_DIR, "model", name),
        os.path.join(BASE_DIR, name),
    ):
        if os.path.exists(candidate):
            return candidate
    return os.path.join(BASE_DIR, "model", name)


MODEL_PATH = _find_file("fasal_doctor_model.keras")
CLASSES_PATH = _find_file("class_names.json")

IMG_SIZE = 128

with open(CLASSES_PATH) as f:
    CLASS_NAMES = json.load(f)


@st.cache_resource
def load_model():
    """Load the trained model once and reuse it for every prediction."""
    return tf.keras.models.load_model(MODEL_PATH)


def predict_pil(image, model, lang="en"):
    """image: PIL image. Returns (disease, confidence, advice text).

    Same logic as predict() in app.py: RGB, resize to 128x128, float32,
    argmax over all classes, top-3 alternatives, plain advice.
    Only the displayed text is translated (lang); the prediction itself
    is identical in every language.
    """
    ui = get_ui_text(lang)
    img = image.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    arr = np.expand_dims(np.array(img, dtype=np.float32), axis=0)
    probs = model.predict(arr, verbose=0)[0]
    top = int(np.argmax(probs))
    name = CLASS_NAMES[top]
    conf = float(probs[top])

    # top-3 list for the user to see the close alternatives
    order = np.argsort(probs)[::-1][:3]
    top3 = "\n".join(
        f"{get_display_name(lang, CLASS_NAMES[i])}: {probs[i] * 100:.1f}%"
        for i in order
    )
    advice = get_advice(lang, name)
    note = ui["note"]
    return (
        get_display_name(lang, name),
        f"{conf * 100:.1f}%",
        f"{advice}\n\n{ui['other_possibilities']}\n{top3}\n\n{note}",
    )


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # set_page_config must be the first Streamlit call.
    st.set_page_config(page_title="Fasal Doctor - Crop Disease Check", page_icon="🌾")

    # Hide Streamlit's own chrome so the app looks like a standalone product:
    # the Fork / GitHub buttons, the menu, the footer and the deploy button.
    # Also hide the bottom-right creator avatar and the red "Made with
    # Streamlit" crown badge (both live outside the app's <main>, but the
    # injected <style> applies to the whole document, like the header rules).
    st.markdown(
        """
        <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {visibility: hidden;}
        div[data-testid="stToolbar"] {visibility: hidden;}
        div[data-testid="stDecoration"] {visibility: hidden;}
        [data-testid="stAppDeployButton"] {visibility: hidden;}
        a[aria-label="App Creator Avatar"] {display: none !important;}
        img[alt="App Creator Avatar"] {display: none !important;}
        a[href="https://streamlit.io/cloud"] {display: none !important;}
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Language selector first, so the whole page follows the choice.
    # Default is Urdu (index 1) - most users are farmers in Pakistan.
    lang = st.selectbox(
        "🌐 Language",
        options=list(LANGUAGES.keys()),
        format_func=lambda code: LANGUAGES[code],
        index=1,
    )
    ui = get_ui_text(lang)

    # Professional header banner.
    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #1b7a3d, #2e9e4f);
             padding: 18px 20px; border-radius: 14px; color: white;
             margin-bottom: 14px;">
          <div style="font-size: 28px; font-weight: 800; line-height: 1.2;">
            🌾 {ui["title"]}
          </div>
          <div style="font-size: 15px; opacity: 0.95; margin-top: 6px;">
            {ui["subtitle"]}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # How-to guide, always visible so first-time users know what to do.
    st.markdown(f"### {ui['how_to_title']}")
    st.markdown(ui["how_to"])
    st.info(ui["how_to_tips"])

    uploaded = st.file_uploader(
        ui["upload_label"], type=["jpg", "jpeg", "png"]
    )

    if uploaded is not None:
        image = Image.open(uploaded)
        st.image(image, caption=ui["image_caption"], use_container_width=True)
        with st.spinner(ui["spinner"]):
            model = load_model()
            disease, confidence, advice_text = predict_pil(image, model, lang)
        st.subheader(ui["heading_disease"])
        st.write(disease)
        st.subheader(ui["heading_confidence"])
        st.write(confidence)
        st.subheader(ui["heading_what_to_do"])
        st.write(advice_text)

    # Footer credit.
    st.markdown(
        f"<hr><p style='text-align:center; color:#666; font-size:13px;'>"
        f"🌾 {ui['about']}</p>",
        unsafe_allow_html=True,
    )
