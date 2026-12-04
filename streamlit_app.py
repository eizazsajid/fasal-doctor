"""Fasal Doctor - Streamlit web app (v4: accounts + dashboard + privacy).

Upload a photo of a crop leaf (tomato, potato, corn/maize, pepper, wheat,
rice or cotton) and the app tells you the disease (or healthy), how sure
it is, and simple advice.

Login is REQUIRED: users sign up / log in with email + password (Supabase
Auth), then they can check leaves. Every result is saved to the user's own
history (Supabase table `checks`) and shown on the Dashboard tab. Leaf
PHOTOS are never stored - only the result (disease, confidence, date).

The app speaks 7 languages for the leaf check (English, Urdu, Korean,
Italian, German, Chinese, Hindi). Login / dashboard / privacy screens are
in Urdu and English (English fallback for other languages).

Setup: the app needs SUPABASE_URL and SUPABASE_ANON_KEY - set them in
Streamlit Cloud Secrets (or as environment variables for local testing).
Passwords are handled by Supabase Auth (hashed server-side); the app never
sees or stores a password.

Run locally:  streamlit run streamlit_app.py
Then open http://localhost:8501 in your browser.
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

try:
    from supabase import create_client
    SUPABASE_AVAILABLE = True
except Exception:
    SUPABASE_AVAILABLE = False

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
    """image: PIL image.

    Returns (class_key, display_name, confidence_str, confidence_float,
    advice_text). Same logic as predict() in app.py: RGB, resize to
    128x128, float32, argmax over all classes, top-3 alternatives, plain
    advice. Only the displayed text is translated (lang); the prediction
    itself is identical in every language.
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
        name,
        get_display_name(lang, name),
        f"{conf * 100:.1f}%",
        conf,
        f"{advice}\n\n{ui['other_possibilities']}\n{top3}\n\n{note}",
    )


# ---------------------------------------------------------------------------
# Login / dashboard / privacy text (Urdu + English; English fallback)
# ---------------------------------------------------------------------------
AUTH_TEXT = {
    "en": {
        "auth_subtitle": "Please log in to check your crop, or create a free account.",
        "tab_login": "Log In",
        "tab_signup": "Sign Up",
        "label_name": "Your name",
        "label_email": "Email",
        "label_password": "Password",
        "label_password_confirm": "Password again",
        "btn_login": "Log In",
        "btn_signup": "Create Account",
        "btn_logout": "Log Out",
        "login_ok": "Welcome back!",
        "signup_ok": "Account created! We sent a confirmation email - please confirm it, then log in.",
        "err_fields": "Please fill in all fields.",
        "err_password_match": "The two passwords do not match.",
        "err_password_short": "Password must be at least 6 characters.",
        "err_login_failed": "Login failed. Check your email and password, and confirm your email first if you just signed up.",
        "err_signup_failed": "Could not create the account. This email may already be registered.",
        "err_no_connection": "Could not reach the server. Check your internet and try again.",
        "tab_check": "Check Leaf",
        "tab_dashboard": "My History",
        "tab_privacy": "Privacy",
        "welcome": "Hello",
        "dash_title": "My past checks",
        "dash_empty": "No checks yet. Check your first leaf!",
        "dash_total": "Total checks",
        "dash_healthy": "Healthy leaves",
        "col_date": "Date",
        "col_disease": "Disease",
        "col_conf": "Confidence",
        "privacy_title": "Privacy Policy",
        "saved_note": "Your result has been saved to your history.",
        "save_failed": "Result shown, but it could not be saved to your history (internet problem).",
    },
    "ur": {
        "auth_subtitle": "اپنی فصل چیک کرنے کے لیے لاگ ان کریں، یا مفت اکاؤنٹ بنائیں۔",
        "tab_login": "لاگ ان",
        "tab_signup": "اکاؤنٹ بنائیں",
        "label_name": "آپ کا نام",
        "label_email": "ای میل",
        "label_password": "پاس ورڈ",
        "label_password_confirm": "پاس ورڈ دوبارہ",
        "btn_login": "لاگ ان کریں",
        "btn_signup": "اکاؤنٹ بنائیں",
        "btn_logout": "لاگ آؤٹ",
        "login_ok": "خوش آمدید!",
        "signup_ok": "اکاؤنٹ بن گیا! ہم نے آپ کو تصدیقی ای میل بھیجی ہے — پہلے اس کی تصدیق کریں، پھر لاگ ان کریں۔",
        "err_fields": "براہ کرم تمام خانے بھریں۔",
        "err_password_match": "دونوں پاس ورڈ ایک جیسے نہیں ہیں۔",
        "err_password_short": "پاس ورڈ کم از کم 6 حروف کا ہو۔",
        "err_login_failed": "لاگ ان ناکام ہوا۔ اپنا ای میل اور پاس ورڈ چیک کریں، اور اگر آپ نے ابھی اکاؤنٹ بنایا ہے تو پہلے ای میل کی تصدیق کریں۔",
        "err_signup_failed": "اکاؤنٹ نہیں بن سکا۔ ہو سکتا ہے یہ ای میل پہلے سے رجسٹرڈ ہو۔",
        "err_no_connection": "سرور سے رابطہ نہیں ہو سکا۔ اپنا انٹرنیٹ چیک کریں اور دوبارہ کوشش کریں۔",
        "tab_check": "پتا چیک کریں",
        "tab_dashboard": "میری ہسٹری",
        "tab_privacy": "پرائیویسی",
        "welcome": "السلام علیکم",
        "dash_title": "میری پرانی چیکنگ",
        "dash_empty": "ابھی کوئی چیک نہیں ہے۔ اپنا پہلا پتا چیک کریں!",
        "dash_total": "کل چیک",
        "dash_healthy": "صحت مند پتے",
        "col_date": "تاریخ",
        "col_disease": "بیماری",
        "col_conf": "یقین",
        "privacy_title": "پرائیویسی پالیسی",
        "saved_note": "آپ کا نتیجہ آپ کی ہسٹری میں محفوظ کر دیا گیا ہے۔",
        "save_failed": "نتیجہ دکھا دیا گیا ہے، لیکن انٹرنیٹ کے مسئلے کی وجہ سے یہ آپ کی ہسٹری میں محفوظ نہیں ہو سکا۔",
    },
}

PRIVACY_TEXT = {
    "en": (
        "Fasal Doctor saves only what it needs: your name, your email, and "
        "the results of your leaf checks (the disease name, how sure the "
        "app was, and the date). Your leaf PHOTOS are never saved or "
        "uploaded anywhere - the photo is checked and then forgotten. Your "
        "password is stored encrypted by our login provider (Supabase) - "
        "nobody, not even us, can see it. Your results are private: only "
        "you can see your own history. If you ever want your account and "
        "all your data deleted, email eizazkhan9@gmail.com and it will be "
        "deleted."
    ),
    "ur": (
        "فصل ڈاکٹر صرف وہی کچھ محفوظ کرتا ہے جو ضروری ہے: آپ کا نام، آپ کا "
        "ای میل، اور آپ کے پتوں کی چیکنگ کے نتائج (بیماری کا نام، کتنا یقین "
        "تھا، اور تاریخ)۔ آپ کے پتے کی تصویریں کبھی محفوظ نہیں کی جاتیں اور "
        "نہ کہیں اپ لوڈ ہوتی ہیں — تصویر چیک کر کے بھلا دی جاتی ہے۔ آپ کا "
        "پاس ورڈ خفیہ طریقے سے محفوظ ہوتا ہے — اسے کوئی بھی نہیں دیکھ "
        "سکتا، ہم بھی نہیں۔ آپ کے نتائج نجی ہیں: آپ کی ہسٹری صرف آپ ہی "
        "دیکھ سکتے ہیں۔ اگر آپ کبھی اپنا اکاؤنٹ اور تمام ڈیٹا ختم کروانا "
        "چاہیں تو eizazkhan9@gmail.com پر ای میل کریں اور یہ ختم کر دیا "
        "جائے گا۔"
    ),
}


def auth_text(lang):
    """Auth/dashboard strings; English fallback for other languages."""
    return AUTH_TEXT.get(lang, AUTH_TEXT["en"])


def privacy_text(lang):
    return PRIVACY_TEXT.get(lang, PRIVACY_TEXT["en"])


# ---------------------------------------------------------------------------
# Supabase helpers
# ---------------------------------------------------------------------------
def _secret(name):
    try:
        value = st.secrets.get(name, "")
        if value:
            return value
    except Exception:
        pass
    return os.environ.get(name, "")


def get_supabase():
    """Supabase client, or None if the app is not configured / lib missing."""
    if not SUPABASE_AVAILABLE:
        return None
    url = _secret("SUPABASE_URL")
    key = _secret("SUPABASE_ANON_KEY")
    if not url or not key:
        return None
    return create_client(url, key)


def save_check(sb, user_id, class_key, confidence):
    """Save one result to the user's history (photos are never saved)."""
    sb.table("checks").insert(
        {
            "user_id": user_id,
            "disease": class_key,
            "confidence": round(float(confidence), 4),
        }
    ).execute()


def load_history(sb, user_id, limit=50):
    """Newest-first list of the user's past checks."""
    res = (
        sb.table("checks")
        .select("disease,confidence,created_at")
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .limit(limit)
        .execute()
    )
    return res.data or []


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # set_page_config must be the first Streamlit call.
    st.set_page_config(page_title="Fasal Doctor - Crop Disease Check", page_icon="🌾")

    # Hide Streamlit's own chrome so the app looks like a standalone product:
    # the GitHub / Fork button in the top-right toolbar, the deploy button,
    # the menu and the footer. `display: none !important` is used (not just
    # `visibility: hidden`) because newer Streamlit versions re-render the
    # toolbar and the old selectors no longer caught the GitHub icon.
    # (The bottom-right creator avatar + red crown badge live in Streamlit's
    # hosting page outside the app frame, so in-app CSS cannot hide them.)
    st.markdown(
        """
        <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {display: none !important;}
        .stAppHeader {display: none !important;}
        div[data-testid="stToolbar"] {display: none !important;}
        div[data-testid="stDecoration"] {visibility: hidden;}
        [data-testid="stAppDeployButton"] {display: none !important;}
        header a[href*="github.com"] {display: none !important;}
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
    at = auth_text(lang)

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

    sb = get_supabase()
    if sb is None:
        st.error(
            "App setup is incomplete (login server not configured). "
            "Please contact eizazkhan9@gmail.com"
            if lang == "en"
            else "ایپ کی سیٹ اپ مکمل نہیں ہے (لاگ ان سرور سیٹ نہیں ہوا)۔ براہ کرم eizazkhan9@gmail.com سے رابطہ کریں۔"
        )
        st.stop()

    # --- Restore the login session, if one was saved ---
    # NOTE: a fresh Supabase client is built on every rerun, so the saved
    # tokens must be attached on EVERY run — not only when `user` is missing.
    # Otherwise history save/load silently fails (the database only allows
    # a logged-in user to save their own rows).
    user = st.session_state.get("user")
    if st.session_state.get("sb_access_token"):
        try:
            sb.auth.set_session(
                st.session_state["sb_access_token"],
                st.session_state["sb_refresh_token"],
            )
            sess = sb.auth.get_session()
            if sess and sess.access_token:
                st.session_state["sb_access_token"] = sess.access_token
                st.session_state["sb_refresh_token"] = sess.refresh_token
            if user is None:
                me = sb.auth.get_user()
                if me and me.user:
                    meta = me.user.user_metadata or {}
                    user = {
                        "id": me.user.id,
                        "email": me.user.email,
                        "name": meta.get("full_name", me.user.email),
                    }
                    st.session_state["user"] = user
        except Exception:
            st.session_state.pop("sb_access_token", None)
            st.session_state.pop("sb_refresh_token", None)
            st.session_state.pop("user", None)
            user = None

    # --- Not logged in: login / signup screens ---
    if user is None:
        st.write(at["auth_subtitle"])
        tab_login, tab_signup = st.tabs([at["tab_login"], at["tab_signup"]])

        with tab_login:
            login_email = st.text_input(at["label_email"], key="login_email")
            login_pw = st.text_input(
                at["label_password"], type="password", key="login_pw"
            )
            if st.button(at["btn_login"], key="btn_login"):
                if not login_email.strip() or not login_pw:
                    st.error(at["err_fields"])
                else:
                    try:
                        res = sb.auth.sign_in_with_password(
                            {"email": login_email.strip(), "password": login_pw}
                        )
                        session = res.session
                        u = res.user
                        meta = u.user_metadata or {}
                        st.session_state["sb_access_token"] = session.access_token
                        st.session_state["sb_refresh_token"] = session.refresh_token
                        st.session_state["user"] = {
                            "id": u.id,
                            "email": u.email,
                            "name": meta.get("full_name", u.email),
                        }
                        st.success(at["login_ok"])
                        st.rerun()
                    except Exception:
                        st.error(at["err_login_failed"])

        with tab_signup:
            su_name = st.text_input(at["label_name"], key="su_name")
            su_email = st.text_input(at["label_email"], key="su_email")
            su_pw = st.text_input(
                at["label_password"], type="password", key="su_pw"
            )
            su_pw2 = st.text_input(
                at["label_password_confirm"], type="password", key="su_pw2"
            )
            if st.button(at["btn_signup"], key="btn_signup"):
                if (
                    not su_name.strip()
                    or not su_email.strip()
                    or not su_pw
                    or not su_pw2
                ):
                    st.error(at["err_fields"])
                elif su_pw != su_pw2:
                    st.error(at["err_password_match"])
                elif len(su_pw) < 6:
                    st.error(at["err_password_short"])
                else:
                    try:
                        sb.auth.sign_up(
                            {
                                "email": su_email.strip(),
                                "password": su_pw,
                                "options": {"data": {"full_name": su_name.strip()}},
                            }
                        )
                        st.success(at["signup_ok"])
                    except Exception:
                        st.error(at["err_signup_failed"])

        st.markdown(
            f"<hr><p style='text-align:center; color:#666; font-size:13px;'>"
            f"🌾 {ui['about']}</p>",
            unsafe_allow_html=True,
        )
        st.stop()

    # --- Logged in: welcome + logout, then the app tabs ---
    col_welcome, col_logout = st.columns([4, 1])
    with col_welcome:
        st.write(f"👋 {at['welcome']}, **{user['name']}**")
    with col_logout:
        if st.button(at["btn_logout"], key="btn_logout"):
            try:
                sb.auth.sign_out()
            except Exception:
                pass
            st.session_state.pop("sb_access_token", None)
            st.session_state.pop("sb_refresh_token", None)
            st.session_state.pop("user", None)
            st.rerun()

    tab_check, tab_dash, tab_privacy = st.tabs(
        [
            f"🌾 {at['tab_check']}",
            f"📊 {at['tab_dashboard']}",
            f"🔒 {at['tab_privacy']}",
        ]
    )

    with tab_check:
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
                class_key, disease, confidence, conf_float, advice_text = predict_pil(
                    image, model, lang
                )
            st.subheader(ui["heading_disease"])
            st.write(disease)
            st.subheader(ui["heading_confidence"])
            st.write(confidence)
            st.subheader(ui["heading_what_to_do"])
            st.write(advice_text)
            try:
                save_check(sb, user["id"], class_key, conf_float)
                st.success(at["saved_note"])
            except Exception:
                st.warning(at["save_failed"])

    with tab_dash:
        st.markdown(f"### {at['dash_title']}")
        try:
            rows = load_history(sb, user["id"])
        except Exception:
            st.error(at["err_no_connection"])
            rows = []
        if not rows:
            st.info(at["dash_empty"])
        else:
            healthy = sum(1 for r in rows if str(r["disease"]).endswith("healthy"))
            col1, col2 = st.columns(2)
            col1.metric(at["dash_total"], len(rows))
            col2.metric(at["dash_healthy"], healthy)
            table_rows = [
                {
                    at["col_date"]: str(r["created_at"])[:16].replace("T", " "),
                    at["col_disease"]: get_display_name(lang, r["disease"]),
                    at["col_conf"]: f"{float(r['confidence']) * 100:.1f}%",
                }
                for r in rows
            ]
            st.dataframe(table_rows, use_container_width=True)

    with tab_privacy:
        st.markdown(f"### {at['privacy_title']}")
        st.write(privacy_text(lang))

    # Footer credit.
    st.markdown(
        f"<hr><p style='text-align:center; color:#666; font-size:13px;'>"
        f"🌾 {ui['about']}</p>",
        unsafe_allow_html=True,
    )
