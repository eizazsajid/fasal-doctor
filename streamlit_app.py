"""Fasal Doctor - Streamlit web app.

Upload a photo of a crop leaf (tomato, potato or corn/maize) and the app
tells you the disease (or healthy), how sure it is, and simple advice.

This is the Streamlit version of app.py (Gradio). Same model, same
128x128 preprocessing, same advice text from advice.py.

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

from advice import ADVICE, DISPLAY_NAME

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


def predict_pil(image, model):
    """image: PIL image. Returns (disease, confidence, advice text).

    Same logic as predict() in app.py: RGB, resize to 128x128, float32,
    argmax over the 12 classes, top-3 alternatives, plain-English advice.
    """
    img = image.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    arr = np.expand_dims(np.array(img, dtype=np.float32), axis=0)
    probs = model.predict(arr, verbose=0)[0]
    top = int(np.argmax(probs))
    name = CLASS_NAMES[top]
    conf = float(probs[top])

    # top-3 list for the user to see the close alternatives
    order = np.argsort(probs)[::-1][:3]
    top3 = "\n".join(
        f"{DISPLAY_NAME.get(CLASS_NAMES[i], CLASS_NAMES[i])}: {probs[i] * 100:.1f}%"
        for i in order
    )
    advice = ADVICE.get(name, "")
    note = (
        "This is a first guess from a photo. Please confirm with your local "
        "agriculture office before spraying any chemical."
    )
    return (
        DISPLAY_NAME.get(name, name),
        f"{conf * 100:.1f}%",
        f"{advice}\n\nOther possibilities:\n{top3}\n\n{note}",
    )


if __name__ == "__main__":
    st.set_page_config(page_title="Fasal Doctor - Crop Disease Check")
    st.title("Fasal Doctor - Crop Disease Check")
    st.write(
        "Take a clear photo of ONE leaf (tomato, potato or corn/maize) and "
        "upload it. The app tells you the disease and simple advice."
    )

    uploaded = st.file_uploader(
        "Upload a leaf photo", type=["jpg", "jpeg", "png"]
    )

    if uploaded is not None:
        image = Image.open(uploaded)
        st.image(image, caption="Your leaf photo", use_container_width=True)
        with st.spinner("Checking the leaf..."):
            model = load_model()
            disease, confidence, advice_text = predict_pil(image, model)
        st.subheader("Disease")
        st.write(disease)
        st.subheader("How sure (confidence)")
        st.write(confidence)
        st.subheader("What to do")
        st.write(advice_text)
