"""Simple plain-English advice for each Fasal Doctor class.

The advice is general first-aid for the crop. It is NOT a prescription:
farmers must confirm with their local agriculture office before spraying
any chemical.

ADVICE / DISPLAY_NAME are the original English texts (kept unchanged so
the Gradio app in app.py still works).

The *_I18N tables below hold the same texts translated into the 7
languages of the Streamlit app. English is the fallback: any missing
translation falls back to the English text.
"""

ADVICE = {
    "Tomato___Bacterial_spot": (
        "Bacterial spot. Remove the sick leaves and throw them away (do not put "
        "them in compost). Water the soil only, never the leaves. A copper spray "
        "can help if your agriculture office advises it."
    ),
    "Tomato___Early_blight": (
        "Early blight (a fungus). Remove the sick lower leaves. Keep the leaves "
        "dry and give the plants air. A fungicide spray such as Mancozeb can help "
        "if your agriculture office advises it. Do not grow tomato in the same "
        "place next season."
    ),
    "Tomato___Late_blight": (
        "Late blight - very serious. Remove sick plants at once and destroy them. "
        "Do not let leaves stay wet. Spray a fungicide quickly and ask your "
        "agriculture office today. This disease spreads fast in wet weather."
    ),
    "Tomato___Leaf_Mold": (
        "Leaf mold (a fungus). Give the plants air and sunlight - do not plant "
        "them too close. Water the soil, not the leaves. Remove the sick leaves."
    ),
    "Tomato___Septoria_leaf_spot": (
        "Septoria leaf spot (a fungus). Remove the sick leaves from the bottom of "
        "the plant. Keep the ground clean and put dry grass (mulch) on the soil. "
        "A fungicide spray can help if needed."
    ),
    "Tomato___healthy": (
        "Your tomato leaf looks healthy. Keep watering the soil, give it sunlight, "
        "and check the leaves every week."
    ),
    "Potato___Early_blight": (
        "Early blight (a fungus). Remove the sick lower leaves. Water the soil "
        "only. A Mancozeb fungicide spray can help if your agriculture office "
        "advises it."
    ),
    "Potato___Late_blight": (
        "Late blight - very serious for potato. Remove and destroy sick plants at "
        "once. Spray a fungicide quickly and ask your agriculture office today. "
        "This disease can destroy the whole crop in days."
    ),
    "Potato___healthy": (
        "Your potato leaf looks healthy. Keep the soil a little wet, give it "
        "sunlight, and check the leaves every week."
    ),
    "Corn_(maize)___Common_rust_": (
        "Common rust (a fungus). It often stops when the weather gets hot and dry. "
        "Remove very sick leaves. Next season, use a seed that resists rust."
    ),
    "Corn_(maize)___Northern_Leaf_Blight": (
        "Northern leaf blight (a fungus). Remove the sick leaves. Do not plant "
        "corn in the same field next year. A resistant seed helps next season."
    ),
    "Corn_(maize)___healthy": (
        "Your corn leaf looks healthy. Water it well, give it sunlight, and check "
        "the leaves every week."
    ),
    "Pepper,_bell___Bacterial_spot": (
        "Bacterial spot. Remove the sick leaves and throw them away (do not "
        "put them in compost). Water the soil only, never the leaves. A "
        "copper spray can help if your agriculture office advises it."
    ),
    "Pepper,_bell___healthy": (
        "Your pepper leaf looks healthy. Keep watering the soil, give it "
        "sunlight, and check the leaves every week."
    ),
    "Wheat___Leaf_rust": (
        "Leaf rust / brown rust (a fungus). Orange-brown spots on the leaves. "
        "Remove badly sick leaves and do not let the leaves stay wet. A "
        "fungicide spray can help if your agriculture office advises it. Grow "
        "a rust-resistant wheat variety next season."
    ),
    "Wheat___Yellow_rust": (
        "Yellow rust / stripe rust (a fungus) - serious. Yellow stripes of "
        "spots on the leaves. It spreads fast in cool, wet weather. Spray a "
        "fungicide quickly and ask your agriculture office today."
    ),
    "Wheat___Powdery_mildew": (
        "Powdery mildew (a fungus). White powdery patches on the leaves. Give "
        "the plants air and sunlight - do not plant them too close. Remove "
        "the sick leaves. A fungicide spray can help if needed."
    ),
    "Wheat___Septoria": (
        "Septoria leaf blotch (a fungus). Brown spots with small black dots "
        "on the lower leaves. Remove the sick lower leaves and keep the "
        "ground clean. Do not grow wheat in the same field next season. A "
        "fungicide spray can help if your agriculture office advises it."
    ),
    "Wheat___healthy": (
        "Your wheat leaf looks healthy. Water as needed, give it sunlight, "
        "and check the leaves every week."
    ),
    "Rice___Bacterial_blight": (
        "Bacterial leaf blight. Leaves turn yellow from the tip and dry. "
        "Remove sick leaves. Do not use too much nitrogen fertilizer. A "
        "copper spray can help if your agriculture office advises it. Keep "
        "the field water clean."
    ),
    "Rice___Brown_spot": (
        "Brown spot (a fungus). Small brown round spots on the leaves. Use "
        "healthy seed and balanced fertilizer. Remove sick leaves. A "
        "fungicide spray can help if your agriculture office advises it."
    ),
    "Rice___Leaf_blast": (
        "Leaf blast (a fungus) - very serious for rice. Long spots with grey "
        "centres on the leaves. It spreads fast in wet weather. Spray a "
        "fungicide quickly and ask your agriculture office today. Do not use "
        "too much nitrogen fertilizer."
    ),
    "Rice___healthy": (
        "Your rice leaf looks healthy. Keep the water level right, give it "
        "sunlight, and check the leaves every week."
    ),

    "Cotton___Leaf_curl": (
        "Cotton leaf curl virus, spread by whiteflies. Leaves curl up and "
        "thicken, plants stay small. Remove sick plants so it does not "
        "spread. Control whiteflies and use resistant seed next time. Ask "
        "your agriculture office for the right spray."
    ),
    "Cotton___healthy": (
        "Your cotton leaf looks healthy. Water it well, give it sunlight, and "
        "check the leaves every week."
    ),

}

# Short display names for the app (crop + disease, easy to read).
DISPLAY_NAME = {
    "Tomato___Bacterial_spot": "Tomato - Bacterial Spot",
    "Tomato___Early_blight": "Tomato - Early Blight",
    "Tomato___Late_blight": "Tomato - Late Blight",
    "Tomato___Leaf_Mold": "Tomato - Leaf Mold",
    "Tomato___Septoria_leaf_spot": "Tomato - Septoria Leaf Spot",
    "Tomato___healthy": "Tomato - Healthy",
    "Potato___Early_blight": "Potato - Early Blight",
    "Potato___Late_blight": "Potato - Late Blight",
    "Potato___healthy": "Potato - Healthy",
    "Corn_(maize)___Common_rust_": "Corn (Maize) - Common Rust",
    "Corn_(maize)___Northern_Leaf_Blight": "Corn (Maize) - Northern Leaf Blight",
    "Corn_(maize)___healthy": "Corn (Maize) - Healthy",
    "Pepper,_bell___Bacterial_spot": "Pepper - Bacterial Spot",
    "Pepper,_bell___healthy": "Pepper - Healthy",
    "Wheat___Leaf_rust": "Wheat - Leaf Rust (Brown Rust)",
    "Wheat___Yellow_rust": "Wheat - Yellow Rust (Stripe Rust)",
    "Wheat___Powdery_mildew": "Wheat - Powdery Mildew",
    "Wheat___Septoria": "Wheat - Septoria Leaf Blotch",
    "Wheat___healthy": "Wheat - Healthy",
    "Rice___Bacterial_blight": "Rice - Bacterial Leaf Blight",
    "Rice___Brown_spot": "Rice - Brown Spot",
    "Rice___Leaf_blast": "Rice - Leaf Blast",
    "Rice___healthy": "Rice - Healthy",

    "Cotton___Leaf_curl": "Cotton - Leaf Curl Virus",
    "Cotton___healthy": "Cotton - Healthy",

}

# ---------------------------------------------------------------------------
# Languages
# ---------------------------------------------------------------------------
# Language code -> label shown in the selector. "Fasal Doctor" stays as the
# brand name in every language; only the descriptive part is translated.
LANGUAGES = {
    "en": "English",
    "ur": "اردو (Urdu)",
    "ko": "한국어 (Korean)",
    "it": "Italiano (Italian)",
    "de": "Deutsch (German)",
    "zh": "中文 (Chinese - Simplified)",
    "ar": "العربية (Arabic)",
}

# ---------------------------------------------------------------------------
# App interface text, per language
# ---------------------------------------------------------------------------
UI_TEXT = {
    "en": {
        "title": "Fasal Doctor - Crop Disease Check",
        "subtitle": "Take a clear photo of ONE leaf (tomato, potato, corn/maize, pepper, wheat, rice or cotton) and upload it. The app tells you the disease and simple advice.",
        "upload_label": "Upload a leaf photo",
        "image_caption": "Your leaf photo",
        "spinner": "Checking the leaf...",
        "heading_disease": "Disease",
        "heading_confidence": "How sure (confidence)",
        "heading_what_to_do": "What to do",
        "other_possibilities": "Other possibilities:",
        "note": (
            "This is a first guess from a photo. Please confirm with your local "
            "agriculture office before spraying any chemical."
        ),
    },
    "ur": {
        "title": "Fasal Doctor - فصل کی بیماری کی جانچ",
        "subtitle": "ایک پتے (ٹماٹر، آلو، مکئی، مرچ، گندم، چاول یا کپاس) کی صاف تصویر لیں اور اپ لوڈ کریں۔ ایپ آپ کو بیماری اور آسان مشورہ بتائے گی۔",
        "upload_label": "پتے کی تصویر اپ لوڈ کریں",
        "image_caption": "آپ کے پتے کی تصویر",
        "spinner": "پتا چیک کیا جا رہا ہے...",
        "heading_disease": "بیماری",
        "heading_confidence": "کتنا یقین ہے",
        "heading_what_to_do": "کیا کریں",
        "other_possibilities": "دیگر امکانات:",
        "note": (
            "یہ تصویر سے پہلا اندازہ ہے۔ کوئی دوا چھڑکنے سے پہلے اپنے مقامی "
            "زراعت دفتر سے تصدیق کریں۔"
        ),
    },
    "ko": {
        "title": "Fasal Doctor - 작물 병해 진단",
        "subtitle": "잎 한 장(토마토, 감자, 옥수수, 고추, 밀, 쌀 또는 목화)을 선명하게 찍어 업로드하세요. 앱이 병명과 간단한 대처법을 알려줍니다.",
        "upload_label": "잎 사진 업로드",
        "image_caption": "내 잎 사진",
        "spinner": "잎을 확인하는 중...",
        "heading_disease": "병명",
        "heading_confidence": "확신도",
        "heading_what_to_do": "대처 방법",
        "other_possibilities": "다른 가능성:",
        "note": (
            "사진만으로 내린 첫 추측입니다. 약을 뿌리기 전에 지역 농업 "
            "사무소에 확인하세요."
        ),
    },
    "it": {
        "title": "Fasal Doctor - Controllo delle malattie delle colture",
        "subtitle": "Scatta una foto chiara di UNA foglia (pomodoro, patata, mais, peperone, grano, riso o cotone) e caricala. L'app ti dirà la malattia e un consiglio semplice.",
        "upload_label": "Carica la foto di una foglia",
        "image_caption": "La tua foto della foglia",
        "spinner": "Controllo della foglia in corso...",
        "heading_disease": "Malattia",
        "heading_confidence": "Quanto sono sicuro",
        "heading_what_to_do": "Cosa fare",
        "other_possibilities": "Altre possibilità:",
        "note": (
            "Questa è solo una prima ipotesi basata su una foto. Prima di "
            "spruzzare qualsiasi prodotto chimico, conferma con il tuo ufficio "
            "agricolo locale."
        ),
    },
    "de": {
        "title": "Fasal Doctor - Prüfung auf Pflanzenkrankheiten",
        "subtitle": "Machen Sie ein klares Foto von EINEM Blatt (Tomate, Kartoffel, Mais, Paprika, Weizen, Reis oder Baumwolle) und laden Sie es hoch. Die App nennt Ihnen die Krankheit und einen einfachen Rat.",
        "upload_label": "Blattfoto hochladen",
        "image_caption": "Ihr Blattfoto",
        "spinner": "Blatt wird geprüft...",
        "heading_disease": "Krankheit",
        "heading_confidence": "Wie sicher",
        "heading_what_to_do": "Was zu tun ist",
        "other_possibilities": "Andere Möglichkeiten:",
        "note": (
            "Dies ist nur eine erste Vermutung anhand eines Fotos. Bitte "
            "bestätigen Sie dies bei Ihrem örtlichen Landwirtschaftsamt, bevor "
            "Sie Chemikalien sprühen."
        ),
    },
    "zh": {
        "title": "Fasal Doctor - 作物病害检测",
        "subtitle": "拍一张清晰的单片叶子照片（番茄、土豆、玉米、辣椒、小麦、水稻或棉花）并上传。应用会告诉您病害名称和简单的处理建议。",
        "upload_label": "上传叶片照片",
        "image_caption": "您的叶片照片",
        "spinner": "正在检查叶片...",
        "heading_disease": "病害",
        "heading_confidence": "可信度",
        "heading_what_to_do": "处理方法",
        "other_possibilities": "其他可能：",
        "note": (
            "这只是根据照片作出的初步判断。喷洒任何化学药剂之前，请先向当地"
            "农业部门确认。"
        ),
    },
    "ar": {
        "title": "Fasal Doctor - فحص أمراض المحاصيل",
        "subtitle": "التقط صورة واضحة لورقة واحدة (طماطم أو بطاطس أو ذرة أو فلفل أو قمح أو أرز أو قطن) وارفعها. سيخبرك التطبيق بالمرض ونصيحة بسيطة.",
        "upload_label": "ارفع صورة الورقة",
        "image_caption": "صورة ورقتك",
        "spinner": "جارٍ فحص الورقة...",
        "heading_disease": "المرض",
        "heading_confidence": "مدى الثقة",
        "heading_what_to_do": "ماذا تفعل",
        "other_possibilities": "احتمالات أخرى:",
        "note": (
            "هذا مجرد تخمين أولي من صورة. يرجى التأكد من مكتب الزراعة المحلي "
            "قبل رش أي مادة كيميائية."
        ),
    },
}

# ---------------------------------------------------------------------------
# Disease display names, per language.
# The English name is kept in brackets so the result stays recognizable.
# ---------------------------------------------------------------------------
DISPLAY_NAME_I18N = {
    "en": dict(DISPLAY_NAME),
    "ur": {
        "Tomato___Bacterial_spot": "ٹماٹر - بیکٹیریل سپاٹ (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "ٹماٹر - ارلی بلائٹ (Tomato - Early Blight)",
        "Tomato___Late_blight": "ٹماٹر - لیٹ بلائٹ (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "ٹماٹر - لیف مولڈ (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "ٹماٹر - سیپٹوریا لیف سپاٹ (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "ٹماٹر - صحت مند (Tomato - Healthy)",
        "Potato___Early_blight": "آلو - ارلی بلائٹ (Potato - Early Blight)",
        "Potato___Late_blight": "آلو - لیٹ بلائٹ (Potato - Late Blight)",
        "Potato___healthy": "آلو - صحت مند (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "مکئی - کامن رسٹ (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "مکئی - ناردرن لیف بلائٹ (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "مکئی - صحت مند (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "مرچ - بیکٹیریل سپاٹ (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "مرچ - صحت مند (Pepper - Healthy)",
        "Wheat___Leaf_rust": "گندم - لیف رسٹ / براؤن رسٹ (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "گندم - یلو رسٹ / سٹرائپ رسٹ (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "گندم - پاؤڈری ملڈیو (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "گندم - سیپٹوریا لیف بلوچ (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "گندم - صحت مند (Wheat - Healthy)",

        "Rice___Bacterial_blight": "چاول - بیکٹیریل لیف بلائٹ (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "چاول - براؤن سپاٹ (Rice - Brown Spot)",
        "Rice___Leaf_blast": "چاول - لیف بلاسٹ (Rice - Leaf Blast)",
        "Rice___healthy": "چاول - صحت مند (Rice - Healthy)",

        "Cotton___Leaf_curl": "کپاس - لیف کرل وائرس (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "کپاس - صحت مند (Cotton - Healthy)",

    },
    "ko": {
        "Tomato___Bacterial_spot": "토마토 - 세균성 반점 (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "토마토 - 초기 마름병 (Tomato - Early Blight)",
        "Tomato___Late_blight": "토마토 - 역병 (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "토마토 - 잎곰팡이병 (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "토마토 - 셉토리아 잎반점 (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "토마토 - 건강함 (Tomato - Healthy)",
        "Potato___Early_blight": "감자 - 초기 마름병 (Potato - Early Blight)",
        "Potato___Late_blight": "감자 - 역병 (Potato - Late Blight)",
        "Potato___healthy": "감자 - 건강함 (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "옥수수 - 보통 녹병 (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "옥수수 - 북부 잎마름병 (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "옥수수 - 건강함 (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "고추 - 세균성 점무늬병 (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "고추 - 건강 (Pepper - Healthy)",
        "Wheat___Leaf_rust": "밀 - 잎녹병 (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "밀 - 줄무늬녹병 (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "밀 - 흰가루병 (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "밀 - 셉토리아 잎마름병 (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "밀 - 건강 (Wheat - Healthy)",

        "Rice___Bacterial_blight": "쌀 - 세균성 잎마름병 (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "쌀 - 갈색점무늬병 (Rice - Brown Spot)",
        "Rice___Leaf_blast": "쌀 - 잎도열병 (Rice - Leaf Blast)",
        "Rice___healthy": "쌀 - 건강 (Rice - Healthy)",

        "Cotton___Leaf_curl": "목화 - 잎말림병 (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "목화 - 건강 (Cotton - Healthy)",

    },
    "it": {
        "Tomato___Bacterial_spot": "Pomodoro - Macchia batterica (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "Pomodoro - Alternariosi (Tomato - Early Blight)",
        "Tomato___Late_blight": "Pomodoro - Peronospora (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "Pomodoro - Cladosporiosi (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "Pomodoro - Septoriosi (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "Pomodoro - Sano (Tomato - Healthy)",
        "Potato___Early_blight": "Patata - Alternariosi (Potato - Early Blight)",
        "Potato___Late_blight": "Patata - Peronospora (Potato - Late Blight)",
        "Potato___healthy": "Patata - Sana (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "Mais - Ruggine comune (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "Mais - Elmintosporiosi (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "Mais - Sano (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "Peperone - Macchia batterica (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "Peperone - Sano (Pepper - Healthy)",
        "Wheat___Leaf_rust": "Grano - Ruggine fogliare (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "Grano - Ruggine gialla (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "Grano - Oidio (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "Grano - Septoriosi (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "Grano - Sano (Wheat - Healthy)",

        "Rice___Bacterial_blight": "Riso - Brusone batterico (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "Riso - Macchia bruna (Rice - Brown Spot)",
        "Rice___Leaf_blast": "Riso - Brusone (Rice - Leaf Blast)",
        "Rice___healthy": "Riso - Sano (Rice - Healthy)",

        "Cotton___Leaf_curl": "Cotone - Virus dell'arricciamento fogliare (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "Cotone - Sano (Cotton - Healthy)",

    },
    "de": {
        "Tomato___Bacterial_spot": "Tomate - Bakterienflecken (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "Tomate - Frühfäule (Tomato - Early Blight)",
        "Tomato___Late_blight": "Tomate - Krautfäule (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "Tomate - Blattschimmel (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "Tomate - Septoria-Blattflecken (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "Tomate - Gesund (Tomato - Healthy)",
        "Potato___Early_blight": "Kartoffel - Frühfäule (Potato - Early Blight)",
        "Potato___Late_blight": "Kartoffel - Kraut- und Knollenfäule (Potato - Late Blight)",
        "Potato___healthy": "Kartoffel - Gesund (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "Mais - Gewöhnlicher Rost (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "Mais - Turcicum-Blattflecken (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "Mais - Gesund (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "Paprika - Bakterienflecken (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "Paprika - Gesund (Pepper - Healthy)",
        "Wheat___Leaf_rust": "Weizen - Braunrost (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "Weizen - Gelbrost (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "Weizen - Mehltau (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "Weizen - Septoria-Blattflecken (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "Weizen - Gesund (Wheat - Healthy)",

        "Rice___Bacterial_blight": "Reis - Bakterielle Blattfäule (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "Reis - Braunfleckenkrankheit (Rice - Brown Spot)",
        "Rice___Leaf_blast": "Reis - Blattbrand (Rice - Leaf Blast)",
        "Rice___healthy": "Reis - Gesund (Rice - Healthy)",

        "Cotton___Leaf_curl": "Baumwolle - Blattkräuselvirus (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "Baumwolle - Gesund (Cotton - Healthy)",

    },
    "zh": {
        "Tomato___Bacterial_spot": "番茄 - 细菌性斑点 (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "番茄 - 早疫病 (Tomato - Early Blight)",
        "Tomato___Late_blight": "番茄 - 晚疫病 (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "番茄 - 叶霉病 (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "番茄 - 斑枯病 (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "番茄 - 健康 (Tomato - Healthy)",
        "Potato___Early_blight": "土豆 - 早疫病 (Potato - Early Blight)",
        "Potato___Late_blight": "土豆 - 晚疫病 (Potato - Late Blight)",
        "Potato___healthy": "土豆 - 健康 (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "玉米 - 普通锈病 (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "玉米 - 北部叶枯病 (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "玉米 - 健康 (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "辣椒 - 细菌性斑点病 (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "辣椒 - 健康 (Pepper - Healthy)",
        "Wheat___Leaf_rust": "小麦 - 叶锈病 (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "小麦 - 条锈病 (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "小麦 - 白粉病 (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "小麦 - 壳针孢叶斑病 (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "小麦 - 健康 (Wheat - Healthy)",

        "Rice___Bacterial_blight": "水稻 - 白叶枯病 (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "水稻 - 褐斑病 (Rice - Brown Spot)",
        "Rice___Leaf_blast": "水稻 - 稻瘟病 (Rice - Leaf Blast)",
        "Rice___healthy": "水稻 - 健康 (Rice - Healthy)",

        "Cotton___Leaf_curl": "棉花 - 曲叶病毒 (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "棉花 - 健康 (Cotton - Healthy)",

    },
    "ar": {
        "Tomato___Bacterial_spot": "طماطم - البقعة البكتيرية (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "طماطم - اللفحة المبكرة (Tomato - Early Blight)",
        "Tomato___Late_blight": "طماطم - اللفحة المتأخرة (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "طماطم - العفن الورقي (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "طماطم - بقعة سبتوريا الورقية (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "طماطم - سليم (Tomato - Healthy)",
        "Potato___Early_blight": "بطاطس - اللفحة المبكرة (Potato - Early Blight)",
        "Potato___Late_blight": "بطاطس - اللفحة المتأخرة (Potato - Late Blight)",
        "Potato___healthy": "بطاطس - سليمة (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "ذرة - الصدأ الشائع (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "ذرة - اللفحة الشمالية للأوراق (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "ذرة - سليمة (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "فلفل - بقعة بكتيرية (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "فلفل - سليم (Pepper - Healthy)",
        "Wheat___Leaf_rust": "قمح - صدأ الأوراق (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "قمح - الصدأ الأصفر (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "قمح - البياض الدقيقي (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "قمح - تبقع سيبتوريا (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "قمح - سليم (Wheat - Healthy)",

        "Rice___Bacterial_blight": "أرز - اللفحة البكتيرية (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "أرز - البقعة البنية (Rice - Brown Spot)",
        "Rice___Leaf_blast": "أرز - لفحة الأوراق (Rice - Leaf Blast)",
        "Rice___healthy": "أرز - سليم (Rice - Healthy)",

        "Cotton___Leaf_curl": "قطن - فيروس تجعد الأوراق (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "قطن - سليم (Cotton - Healthy)",

    },
}

# ---------------------------------------------------------------------------
# Advice text, per language (same 12 classes, same meaning as English).
# ---------------------------------------------------------------------------
ADVICE_I18N = {
    "en": dict(ADVICE),
    "ur": {
        "Tomato___Bacterial_spot": (
            "بیکٹیریل سپاٹ ہے۔ بیمار پتے توڑ کر پھینک دیں (کھاد میں نہ ڈالیں)۔ "
            "صرف مٹی کو پانی دیں، پتوں کو کبھی نہیں۔ اگر زراعت دفتر مشورہ دے تو "
            "تانبے والا سپرے مدد کر سکتا ہے۔"
        ),
        "Tomato___Early_blight": (
            "ارلی بلائٹ ہے (ایک فنگس)۔ نیچے والے بیمار پتے ہٹا دیں۔ پتوں کو "
            "خشک رکھیں اور پودوں کو ہوا دیں۔ اگر زراعت دفتر مشورہ دے تو مینکوزیب "
            "جیسا فنگس کش سپرے مدد کر سکتا ہے۔ اگلے سال اسی جگہ ٹماٹر نہ اگائیں۔"
        ),
        "Tomato___Late_blight": (
            "لیٹ بلائٹ ہے — بہت خطرناک۔ بیمار پودے فوراً نکال کر تلف کر دیں۔ "
            "پتوں کو گیلا نہ رہنے دیں۔ جلدی فنگس کش سپرے کریں اور آج ہی اپنے "
            "زراعت دفتر سے پوچھیں۔ یہ بیماری گیلے موسم میں تیزی سے پھیلتی ہے۔"
        ),
        "Tomato___Leaf_Mold": (
            "لیف مولڈ ہے (ایک فنگس)۔ پودوں کو ہوا اور دھوپ دیں — انہیں بہت قریب "
            "نہ لگائیں۔ مٹی کو پانی دیں، پتوں کو نہیں۔ بیمار پتے ہٹا دیں۔"
        ),
        "Tomato___Septoria_leaf_spot": (
            "سیپٹوریا لیف سپاٹ ہے (ایک فنگس)۔ پودے کے نیچے والے بیمار پتے ہٹا "
            "دیں۔ زمین صاف رکھیں اور مٹی پر خشک گھاس (ملچ) ڈالیں۔ ضرورت پڑے تو "
            "فنگس کش سپرے مدد کر سکتا ہے۔"
        ),
        "Tomato___healthy": (
            "آپ کے ٹماٹر کا پتا صحت مند لگتا ہے۔ مٹی کو پانی دیتے رہیں، دھوپ "
            "دیں، اور ہر ہفتے پتے چیک کریں۔"
        ),
        "Potato___Early_blight": (
            "ارلی بلائٹ ہے (ایک فنگس)۔ نیچے والے بیمار پتے ہٹا دیں۔ صرف مٹی کو "
            "پانی دیں۔ اگر زراعت دفتر مشورہ دے تو مینکوزیب فنگس کش سپرے مدد کر "
            "سکتا ہے۔"
        ),
        "Potato___Late_blight": (
            "لیٹ بلائٹ ہے — آلو کے لیے بہت خطرناک۔ بیمار پودے فوراً نکال کر تلف "
            "کر دیں۔ جلدی فنگس کش سپرے کریں اور آج ہی اپنے زراعت دفتر سے پوچھیں۔ "
            "یہ بیماری چند دنوں میں پوری فصل تباہ کر سکتی ہے۔"
        ),
        "Potato___healthy": (
            "آپ کے آلو کا پتا صحت مند لگتا ہے۔ مٹی کو تھوڑا گیلا رکھیں، دھوپ "
            "دیں، اور ہر ہفتے پتے چیک کریں۔"
        ),
        "Corn_(maize)___Common_rust_": (
            "کامن رسٹ ہے (ایک فنگس)۔ موسم گرم اور خشک ہونے پر یہ اکثر خود رک جاتا "
            "ہے۔ بہت بیمار پتے ہٹا دیں۔ اگلے سال رسٹ سے بچاؤ والا بیج استعمال کریں۔"
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "ناردرن لیف بلائٹ ہے (ایک فنگس)۔ بیمار پتے ہٹا دیں۔ اگلے سال اسی "
            "کھیت میں مکئی نہ لگائیں۔ اگلے سال مزاحمتی بیج مدد کرے گا۔"
        ),
        "Corn_(maize)___healthy": (
            "آپ کی مکئی کا پتا صحت مند لگتا ہے۔ اسے اچھی طرح پانی دیں، دھوپ "
            "دیں، اور ہر ہفتے پتے چیک کریں۔"
        ),
        "Pepper,_bell___Bacterial_spot": (
            "بیکٹیریل سپاٹ۔ بیمار پتے ہٹا کر پھینک دیں (کھاد میں نہ ڈالیں)۔ صرف "
            "مٹی کو پانی دیں، پتوں کو کبھی نہیں۔ اگر زراعت دفتر مشورہ دے تو تانبے "
            "کا سپرے مدد کر سکتا ہے۔"
        ),
        "Pepper,_bell___healthy": (
            "آپ کی مرچ کا پتا صحت مند لگتا ہے۔ مٹی کو پانی دیتے رہیں، دھوپ دیں، "
            "اور ہر ہفتے پتے چیک کریں۔"
        ),
        "Wheat___Leaf_rust": (
            "لیف رسٹ / براؤن رسٹ (ایک فنگس)۔ پتوں پر نارنجی بھورے دھبے۔ بہت بیمار "
            "پتے ہٹا دیں اور پتوں کو گیلا نہ رہنے دیں۔ اگر زراعت دفتر مشورہ دے تو "
            "فنگس والی دوا کا سپرے مدد کر سکتا ہے۔ اگلے موسم میں رسٹ سے بچنے والی "
            "گندم کی قسم اگائیں۔"
        ),
        "Wheat___Yellow_rust": (
            "یلو رسٹ / سٹرائپ رسٹ (ایک فنگس) - سنگین۔ پتوں پر پیلے دھبوں کی "
            "لکیریں۔ یہ ٹھنڈے، گیلے موسم میں تیزی سے پھیلتا ہے۔ جلدی فنگس والی "
            "دوا چھڑکیں اور آج ہی اپنے زراعت دفتر سے پوچھیں۔"
        ),
        "Wheat___Powdery_mildew": (
            "پاؤڈری ملڈیو (ایک فنگس)۔ پتوں پر سفید پاؤڈر جیسے دھبے۔ پودوں کو ہوا "
            "اور دھوپ دیں - انہیں بہت قریب نہ لگائیں۔ بیمار پتے ہٹا دیں۔ ضرورت "
            "پڑے تو فنگس والی دوا کا سپرے مدد کر سکتا ہے۔"
        ),
        "Wheat___Septoria": (
            "سیپٹوریا لیف بلوچ (ایک فنگس)۔ نیچے والے پتوں پر کالے چھوٹے نقطوں "
            "والے بھورے دھبے۔ بیمار نیچے والے پتے ہٹا دیں اور زمین صاف رکھیں۔ "
            "اگلے موسم میں اسی کھیت میں گندم نہ اگائیں۔ اگر زراعت دفتر مشورہ دے "
            "تو فنگس والی دوا کا سپرے مدد کر سکتا ہے۔"
        ),
        "Wheat___healthy": (
            "آپ کی گندم کا پتا صحت مند لگتا ہے۔ ضرورت کے مطابق پانی دیں، دھوپ "
            "دیں، اور ہر ہفتے پتے چیک کریں۔"
        ),

        "Rice___Bacterial_blight": (
            "بیکٹیریل لیف بلائٹ۔ پتے سرے سے پیلے ہو کر سوکھ جاتے ہیں۔ بیمار پتے "
            "ہٹا دیں۔ زیادہ نائٹروجن کھاد استعمال نہ کریں۔ اگر زراعت دفتر مشورہ "
            "دے تو تانبے کا سپرے مدد کر سکتا ہے۔ کھیت کا پانی صاف رکھیں۔"
        ),
        "Rice___Brown_spot": (
            "براؤن سپاٹ (ایک فنگس)۔ پتوں پر چھوٹے گول بھورے دھبے۔ صحت مند بیج اور "
            "متوازن کھاد استعمال کریں۔ بیمار پتے ہٹا دیں۔ اگر زراعت دفتر مشورہ دے "
            "تو فنگس والی دوا کا سپرے مدد کر سکتا ہے۔"
        ),
        "Rice___Leaf_blast": (
            "لیف بلاسٹ (ایک فنگس) - چاول کے لیے بہت سنگین۔ پتوں پر سرمئی درمیان "
            "والے لمبے دھبے۔ یہ گیلے موسم میں تیزی سے پھیلتا ہے۔ جلدی فنگس والی "
            "دوا چھڑکیں اور آج ہی اپنے زراعت دفتر سے پوچھیں۔ زیادہ نائٹروجن کھاد "
            "استعمال نہ کریں۔"
        ),
        "Rice___healthy": (
            "آپ کی چاول کا پتا صحت مند لگتا ہے۔ پانی کی سطح درست رکھیں، دھوپ دیں، "
            "اور ہر ہفتے پتے چیک کریں۔"
        ),

        "Cotton___Leaf_curl": (
            "کپاس لیف کرل وائرس، جو سفید مکھی سے پھیلتا ہے۔ پتے مڑ جاتے ہیں اور "
            "موٹے ہو جاتے ہیں، پودے چھوٹے رہ جاتے ہیں۔ بیمار پودے ہٹا دیں تاکہ یہ "
            "نہ پھیلے۔ سفید مکھی کنٹرول کریں اور اگلی بار مزاحم بیج استعمال کریں۔ "
            "صحیح سپرے کے لیے اپنے زراعت دفتر سے پوچھیں۔"
        ),
        "Cotton___healthy": (
            "آپ کی کپاس کا پتا صحت مند لگتا ہے۔ اچھی طرح پانی دیں، دھوپ دیں، اور "
            "ہر ہفتے پتے چیک کریں۔"
        ),

    },
    "ko": {
        "Tomato___Bacterial_spot": (
            "세균성 반점입니다. 병든 잎을 떼어 버리세요 (퇴비에 넣지 마세요). "
            "잎이 아니라 흙에만 물을 주세요. 농업 사무소에서 권하면 구리 살균제 "
            "살포가 도움이 될 수 있습니다."
        ),
        "Tomato___Early_blight": (
            "초기 마름병입니다(곰팡이). 아래쪽 병든 잎을 제거하세요. 잎을 건조하게 "
            "유지하고 통풍을 좋게 하세요. 농업 사무소에서 권하면 만코제브 같은 "
            "살균제 살포가 도움이 될 수 있습니다. 내년에는 같은 장소에 토마토를 "
            "심지 마세요."
        ),
        "Tomato___Late_blight": (
            "역병입니다 - 매우 심각합니다. 병든 식물을 즉시 뽑아 없애세요. 잎이 "
            "젖어 있지 않게 하세요. 살균제를 빨리 뿌리고 오늘 농업 사무소에 "
            "문의하세요. 이 병은 습한 날씨에 빠르게 퍼집니다."
        ),
        "Tomato___Leaf_Mold": (
            "잎곰팡이병입니다(곰팡이). 통풍과 햇빛을 충분히 주세요 - 너무 가깝게 "
            "심지 마세요. 잎이 아니라 흙에 물을 주세요. 병든 잎을 제거하세요."
        ),
        "Tomato___Septoria_leaf_spot": (
            "셉토리아 잎반점입니다(곰팡이). 식물 아래쪽의 병든 잎을 제거하세요. "
            "땅을 깨끗하게 유지하고 흙 위에 마른 풀(멀치)을 덮으세요. 필요하면 "
            "살균제 살포가 도움이 될 수 있습니다."
        ),
        "Tomato___healthy": (
            "토마토 잎이 건강해 보입니다. 흙에 계속 물을 주고 햇빛을 쬐어 주며 "
            "매주 잎을 확인하세요."
        ),
        "Potato___Early_blight": (
            "초기 마름병입니다(곰팡이). 아래쪽 병든 잎을 제거하세요. 흙에만 물을 "
            "주세요. 농업 사무소에서 권하면 만코제브 살균제 살포가 도움이 될 수 "
            "있습니다."
        ),
        "Potato___Late_blight": (
            "역병입니다 - 감자에 매우 심각합니다. 병든 식물을 즉시 뽑아 "
            "없애세요. 살균제를 빨리 뿌리고 오늘 농업 사무소에 문의하세요. 이 "
            "병은 며칠 만에 작물 전체를 망칠 수 있습니다."
        ),
        "Potato___healthy": (
            "감자 잎이 건강해 보입니다. 흙을 약간 축축하게 유지하고 햇빛을 쬐어 "
            "주며 매주 잎을 확인하세요."
        ),
        "Corn_(maize)___Common_rust_": (
            "보통 녹병입니다(곰팡이). 날씨가 덥고 건조해지면 저절로 멈추는 경우가 "
            "많습니다. 심하게 병든 잎을 제거하세요. 내년에는 녹병에 강한 종자를 "
            "사용하세요."
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "북부 잎마름병입니다(곰팡이). 병든 잎을 제거하세요. 내년에는 같은 "
            "밭에 옥수수를 심지 마세요. 저항성 종자가 내년에 도움이 됩니다."
        ),
        "Corn_(maize)___healthy": (
            "옥수수 잎이 건강해 보입니다. 물을 충분히 주고 햇빛을 쬐어 주며 매주 "
            "잎을 확인하세요."
        ),
        "Pepper,_bell___Bacterial_spot": (
            "세균성 점무늬병입니다. 병든 잎을 떼어 버리세요(퇴비에 넣지 마세요). 잎이 아닌 흙에만 물을 주세요. 농업 사무소에서 "
            "권하면 구리 살균제를 뿌리는 것이 도움이 될 수 있습니다."
        ),
        "Pepper,_bell___healthy": (
            "고추 잎이 건강해 보입니다. 흙에 계속 물을 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
        ),
        "Wheat___Leaf_rust": (
            "잎녹병/갈색녹병(곰팡이)입니다. 잎에 주황갈색 반점이 생깁니다. 심하게 병든 잎은 떼어내고 잎이 젖은 상태로 두지 마세요. "
            "농업 사무소에서 권하면 살균제를 뿌리는 것이 도움이 될 수 있습니다. 다음 시즌에는 녹병에 강한 밀 품종을 심으세요."
        ),
        "Wheat___Yellow_rust": (
            "황색녹병/줄무늬녹병(곰팡이)으로 심각합니다. 잎에 노란 줄무늬 반점이 생깁니다. 서늘하고 습한 날씨에 빠르게 퍼집니다. "
            "살균제를 빨리 뿌리고 오늘 농업 사무소에 문의하세요."
        ),
        "Wheat___Powdery_mildew": (
            "흰가루병(곰팡이)입니다. 잎에 흰 가루 같은 반점이 생깁니다. 식물에 바람과 햇빛이 들게 하세요. 너무 가깝게 심지 "
            "마세요. 병든 잎은 떼어내세요. 필요하면 살균제를 뿌리는 것이 도움이 될 수 있습니다."
        ),
        "Wheat___Septoria": (
            "셉토리아 잎마름병(곰팡이)입니다. 아래 잎에 작은 검은 점이 있는 갈색 반점이 생깁니다. 병든 아래 잎을 떼어내고 땅을 "
            "깨끗하게 유지하세요. 다음 시즌에는 같은 밭에 밀을 심지 마세요. 농업 사무소에서 권하면 살균제를 뿌리는 것이 도움이 될 "
            "수 있습니다."
        ),
        "Wheat___healthy": (
            "밀 잎이 건강해 보입니다. 필요에 따라 물을 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
        ),

        "Rice___Bacterial_blight": (
            "세균성 잎마름병입니다. 잎이 끝부터 누렇게 변해 마릅니다. 병든 잎을 떼어내세요. 질소 비료를 너무 많이 쓰지 마세요. "
            "농업 사무소에서 권하면 구리 살균제를 뿌리는 것이 도움이 될 수 있습니다. 논물을 깨끗하게 유지하세요."
        ),
        "Rice___Brown_spot": (
            "갈색점무늬병(곰팡이)입니다. 잎에 작고 둥근 갈색 반점이 생깁니다. 건강한 종자와 균형 잡힌 비료를 사용하세요. 병든 잎을 "
            "떼어내세요. 농업 사무소에서 권하면 살균제를 뿌리는 것이 도움이 될 수 있습니다."
        ),
        "Rice___Leaf_blast": (
            "잎도열병(곰팡이)으로 벼에 매우 심각합니다. 잎에 회색 중심의 긴 반점이 생깁니다. 습한 날씨에 빠르게 퍼집니다. 살균제를 "
            "빨리 뿌리고 오늘 농업 사무소에 문의하세요. 질소 비료를 너무 많이 쓰지 마세요."
        ),
        "Rice___healthy": (
            "벼 잎이 건강해 보입니다. 물 높이를 알맞게 유지하고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
        ),

        "Cotton___Leaf_curl": (
            "목화 잎말림 바이러스로, 흰파리에 의해 퍼집니다. 잎이 말리고 두꺼워지며 식물이 작게 자랍니다. 퍼지지 않도록 병든 식물을 "
            "제거하세요. 흰파리를 방제하고 다음에는 저항성 종자를 사용하세요. 알맞은 약제는 농업 사무소에 문의하세요."
        ),
        "Cotton___healthy": (
            "목화 잎이 건강해 보입니다. 물을 충분히 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
        ),

    },
    "it": {
        "Tomato___Bacterial_spot": (
            "Macchia batterica. Togli le foglie malate e buttale via (non "
            "metterle nel compost). Annaffia solo il terreno, mai le foglie. Uno "
            "spray a base di rame può aiutare se lo consiglia il tuo ufficio "
            "agricolo."
        ),
        "Tomato___Early_blight": (
            "Alternariosi (un fungo). Togli le foglie malate più basse. Mantieni "
            "le foglie asciutte e dai aria alle piante. Uno spray fungicida come "
            "il Mancozeb può aiutare se lo consiglia il tuo ufficio agricolo. "
            "Non coltivare pomodori nello stesso posto la prossima stagione."
        ),
        "Tomato___Late_blight": (
            "Peronospora - molto grave. Togli subito le piante malate e "
            "distruggile. Non lasciare le foglie bagnate. Spruzza subito un "
            "fungicida e chiedi oggi stesso al tuo ufficio agricolo. Questa "
            "malattia si diffonde velocemente con il tempo umido."
        ),
        "Tomato___Leaf_Mold": (
            "Cladosporiosi (un fungo). Dai alle piante aria e sole - non "
            "piantarle troppo vicine. Annaffia il terreno, non le foglie. Togli "
            "le foglie malate."
        ),
        "Tomato___Septoria_leaf_spot": (
            "Septoriosi (un fungo). Togli le foglie malate dalla parte bassa "
            "della pianta. Tieni il terreno pulito e metti erba secca "
            "(pacciamatura) sul suolo. Uno spray fungicida può aiutare se serve."
        ),
        "Tomato___healthy": (
            "La tua foglia di pomodoro sembra sana. Continua ad annaffiare il "
            "terreno, dalle sole e controlla le foglie ogni settimana."
        ),
        "Potato___Early_blight": (
            "Alternariosi (un fungo). Togli le foglie malate più basse. Annaffia "
            "solo il terreno. Uno spray fungicida a base di Mancozeb può aiutare "
            "se lo consiglia il tuo ufficio agricolo."
        ),
        "Potato___Late_blight": (
            "Peronospora - molto grave per la patata. Togli e distruggi subito "
            "le piante malate. Spruzza subito un fungicida e chiedi oggi stesso "
            "al tuo ufficio agricolo. Questa malattia può distruggere l'intero "
            "raccolto in pochi giorni."
        ),
        "Potato___healthy": (
            "La tua foglia di patata sembra sana. Tieni il terreno un po' umido, "
            "dalle sole e controlla le foglie ogni settimana."
        ),
        "Corn_(maize)___Common_rust_": (
            "Ruggine comune (un fungo). Spesso si ferma quando il tempo diventa "
            "caldo e secco. Togli le foglie molto malate. La prossima stagione "
            "usa un seme resistente alla ruggine."
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "Elmintosporiosi (un fungo). Togli le foglie malate. Non piantare "
            "mais nello stesso campo l'anno prossimo. Un seme resistente aiuta "
            "la prossima stagione."
        ),
        "Corn_(maize)___healthy": (
            "La tua foglia di mais sembra sana. Annaffiala bene, dalle sole e "
            "controlla le foglie ogni settimana."
        ),
        "Pepper,_bell___Bacterial_spot": (
            "Macchia batterica. Togli le foglie malate e buttale via (non "
            "metterle nel compost). Annaffia solo il terreno, mai le foglie. Uno "
            "spray a base di rame può aiutare se te lo consiglia l'ufficio "
            "agricolo."
        ),
        "Pepper,_bell___healthy": (
            "La tua foglia di peperone sembra sana. Continua ad annaffiare il "
            "terreno, dalle sole e controlla le foglie ogni settimana."
        ),
        "Wheat___Leaf_rust": (
            "Ruggine fogliare / ruggine bruna (un fungo). Macchie arancioni- "
            "marroni sulle foglie. Togli le foglie molto malate e non lasciare le "
            "foglie bagnate. Uno spray fungicida può aiutare se te lo consiglia "
            "l'ufficio agricolo. La prossima stagione coltiva una varietà di "
            "grano resistente alla ruggine."
        ),
        "Wheat___Yellow_rust": (
            "Ruggine gialla / ruggine striata (un fungo) - grave. Strisce gialle "
            "di macchie sulle foglie. Si diffonde velocemente con il tempo fresco "
            "e umido. Spruzza subito un fungicida e chiedi oggi stesso "
            "all'ufficio agricolo."
        ),
        "Wheat___Powdery_mildew": (
            "Oidio (un fungo). Macchie bianche e polverose sulle foglie. Dai alle "
            "piante aria e sole - non piantarle troppo vicine. Togli le foglie "
            "malate. Uno spray fungicida può aiutare se serve."
        ),
        "Wheat___Septoria": (
            "Septoriosi (un fungo). Macchie marroni con piccoli punti neri sulle "
            "foglie basse. Togli le foglie basse malate e tieni il terreno "
            "pulito. Non coltivare grano nello stesso campo la prossima stagione. "
            "Uno spray fungicida può aiutare se te lo consiglia l'ufficio "
            "agricolo."
        ),
        "Wheat___healthy": (
            "La tua foglia di grano sembra sana. Annaffia quando serve, dalle "
            "sole e controlla le foglie ogni settimana."
        ),

        "Rice___Bacterial_blight": (
            "Brusone batterico. Le foglie ingialliscono dalla punta e seccano. "
            "Togli le foglie malate. Non usare troppo fertilizzante azotato. Uno "
            "spray a base di rame può aiutare se te lo consiglia l'ufficio "
            "agricolo. Tieni pulita l'acqua del campo."
        ),
        "Rice___Brown_spot": (
            "Macchia bruna (un fungo). Piccole macchie rotonde marroni sulle "
            "foglie. Usa semi sani e fertilizzante equilibrato. Togli le foglie "
            "malate. Uno spray fungicida può aiutare se te lo consiglia l'ufficio "
            "agricolo."
        ),
        "Rice___Leaf_blast": (
            "Brusone (un fungo) - molto grave per il riso. Lunghe macchie con il "
            "centro grigio sulle foglie. Si diffonde velocemente con il tempo "
            "umido. Spruzza subito un fungicida e chiedi oggi stesso all'ufficio "
            "agricolo. Non usare troppo fertilizzante azotato."
        ),
        "Rice___healthy": (
            "La tua foglia di riso sembra sana. Tieni giusto il livello "
            "dell'acqua, dalle sole e controlla le foglie ogni settimana."
        ),

        "Cotton___Leaf_curl": (
            "Virus dell'arricciamento fogliare del cotone, diffuso dalla mosca "
            "bianca. Le foglie si arricciano e si ispessiscono, le piante restano "
            "piccole. Togli le piante malate per non farlo diffondere. Controlla "
            "la mosca bianca e la prossima volta usa semi resistenti. Chiedi "
            "all'ufficio agricolo lo spray giusto."
        ),
        "Cotton___healthy": (
            "La tua foglia di cotone sembra sana. Annaffiala bene, dalle sole e "
            "controlla le foglie ogni settimana."
        ),

    },
    "de": {
        "Tomato___Bacterial_spot": (
            "Bakterienflecken. Entfernen Sie die kranken Blätter und werfen Sie "
            "sie weg (nicht auf den Kompost). Gießen Sie nur den Boden, niemals "
            "die Blätter. Ein Kupferspritzmittel kann helfen, wenn Ihr "
            "Landwirtschaftsamt es empfiehlt."
        ),
        "Tomato___Early_blight": (
            "Frühfäule (ein Pilz). Entfernen Sie die kranken unteren Blätter. "
            "Halten Sie die Blätter trocken und geben Sie den Pflanzen Luft. Ein "
            "Fungizid wie Mancozeb kann helfen, wenn Ihr Landwirtschaftsamt es "
            "empfiehlt. Bauen Sie nächstes Jahr keine Tomaten an derselben "
            "Stelle an."
        ),
        "Tomato___Late_blight": (
            "Krautfäule - sehr ernst. Entfernen Sie kranke Pflanzen sofort und "
            "vernichten Sie sie. Lassen Sie die Blätter nicht nass bleiben. "
            "Sprühen Sie schnell ein Fungizid und fragen Sie noch heute Ihr "
            "Landwirtschaftsamt. Diese Krankheit breitet sich bei feuchtem "
            "Wetter schnell aus."
        ),
        "Tomato___Leaf_Mold": (
            "Blattschimmel (ein Pilz). Geben Sie den Pflanzen Luft und Sonne - "
            "pflanzen Sie sie nicht zu dicht. Gießen Sie den Boden, nicht die "
            "Blätter. Entfernen Sie die kranken Blätter."
        ),
        "Tomato___Septoria_leaf_spot": (
            "Septoria-Blattflecken (ein Pilz). Entfernen Sie die kranken Blätter "
            "am unteren Teil der Pflanze. Halten Sie den Boden sauber und legen "
            "Sie trockenes Gras (Mulch) auf die Erde. Ein Fungizid kann bei "
            "Bedarf helfen."
        ),
        "Tomato___healthy": (
            "Ihr Tomatenblatt sieht gesund aus. Gießen Sie den Boden weiter, "
            "geben Sie ihm Sonne und prüfen Sie die Blätter jede Woche."
        ),
        "Potato___Early_blight": (
            "Frühfäule (ein Pilz). Entfernen Sie die kranken unteren Blätter. "
            "Gießen Sie nur den Boden. Ein Mancozeb-Fungizid kann helfen, wenn "
            "Ihr Landwirtschaftsamt es empfiehlt."
        ),
        "Potato___Late_blight": (
            "Kraut- und Knollenfäule - sehr ernst für Kartoffeln. Entfernen und "
            "vernichten Sie kranke Pflanzen sofort. Sprühen Sie schnell ein "
            "Fungizid und fragen Sie noch heute Ihr Landwirtschaftsamt. Diese "
            "Krankheit kann die ganze Ernte in wenigen Tagen zerstören."
        ),
        "Potato___healthy": (
            "Ihr Kartoffelblatt sieht gesund aus. Halten Sie den Boden etwas "
            "feucht, geben Sie ihm Sonne und prüfen Sie die Blätter jede Woche."
        ),
        "Corn_(maize)___Common_rust_": (
            "Gewöhnlicher Rost (ein Pilz). Er hört oft von selbst auf, wenn das "
            "Wetter heiß und trocken wird. Entfernen Sie sehr kranke Blätter. "
            "Verwenden Sie nächstes Jahr ein rostresistentes Saatgut."
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "Turcicum-Blattflecken (ein Pilz). Entfernen Sie die kranken "
            "Blätter. Pflanzen Sie nächstes Jahr keinen Mais auf demselben Feld. "
            "Ein resistentes Saatgut hilft nächstes Jahr."
        ),
        "Corn_(maize)___healthy": (
            "Ihr Maisblatt sieht gesund aus. Gießen Sie es gut, geben Sie ihm "
            "Sonne und prüfen Sie die Blätter jede Woche."
        ),
        "Pepper,_bell___Bacterial_spot": (
            "Bakterienflecken. Entfernen Sie die kranken Blätter und werfen Sie "
            "sie weg (nicht in den Kompost). Gießen Sie nur den Boden, niemals "
            "die Blätter. Ein Kupferspray kann helfen, wenn Ihr "
            "Landwirtschaftsamt es empfiehlt."
        ),
        "Pepper,_bell___healthy": (
            "Ihr Paprikablatt sieht gesund aus. Gießen Sie den Boden weiter, "
            "geben Sie ihm Sonnenlicht und prüfen Sie die Blätter jede Woche."
        ),
        "Wheat___Leaf_rust": (
            "Blattrost / Braunrost (ein Pilz). Orange-braune Flecken auf den "
            "Blättern. Entfernen Sie stark befallene Blätter und lassen Sie die "
            "Blätter nicht nass bleiben. Ein Fungizidspray kann helfen, wenn Ihr "
            "Landwirtschaftsamt es empfiehlt. Bauen Sie nächste Saison eine "
            "rostresistente Weizensorte an."
        ),
        "Wheat___Yellow_rust": (
            "Gelbrost / Streifenrost (ein Pilz) - ernst. Gelbe Streifen aus "
            "Flecken auf den Blättern. Er breitet sich bei kühlem, feuchtem "
            "Wetter schnell aus. Sprühen Sie schnell ein Fungizid und fragen Sie "
            "noch heute Ihr Landwirtschaftsamt."
        ),
        "Wheat___Powdery_mildew": (
            "Mehltau (ein Pilz). Weiße, pudrige Flecken auf den Blättern. Geben "
            "Sie den Pflanzen Luft und Sonne - pflanzen Sie sie nicht zu dicht. "
            "Entfernen Sie die kranken Blätter. Ein Fungizidspray kann bei Bedarf "
            "helfen."
        ),
        "Wheat___Septoria": (
            "Septoria-Blattflecken (ein Pilz). Braune Flecken mit kleinen "
            "schwarzen Punkten auf den unteren Blättern. Entfernen Sie die "
            "kranken unteren Blätter und halten Sie den Boden sauber. Bauen Sie "
            "nächste Saison keinen Weizen auf demselben Feld an. Ein "
            "Fungizidspray kann helfen, wenn Ihr Landwirtschaftsamt es empfiehlt."
        ),
        "Wheat___healthy": (
            "Ihr Weizenblatt sieht gesund aus. Gießen Sie nach Bedarf, geben Sie "
            "ihm Sonnenlicht und prüfen Sie die Blätter jede Woche."
        ),

        "Rice___Bacterial_blight": (
            "Bakterielle Blattfäule. Die Blätter werden von der Spitze her gelb "
            "und trocknen aus. Entfernen Sie kranke Blätter. Verwenden Sie nicht "
            "zu viel Stickstoffdünger. Ein Kupferspray kann helfen, wenn Ihr "
            "Landwirtschaftsamt es empfiehlt. Halten Sie das Feldwasser sauber."
        ),
        "Rice___Brown_spot": (
            "Braunfleckenkrankheit (ein Pilz). Kleine runde braune Flecken auf "
            "den Blättern. Verwenden Sie gesundes Saatgut und ausgewogenen "
            "Dünger. Entfernen Sie kranke Blätter. Ein Fungizidspray kann helfen, "
            "wenn Ihr Landwirtschaftsamt es empfiehlt."
        ),
        "Rice___Leaf_blast": (
            "Blattbrand (ein Pilz) - sehr ernst für Reis. Lange Flecken mit "
            "grauer Mitte auf den Blättern. Er breitet sich bei feuchtem Wetter "
            "schnell aus. Sprühen Sie schnell ein Fungizid und fragen Sie noch "
            "heute Ihr Landwirtschaftsamt. Verwenden Sie nicht zu viel "
            "Stickstoffdünger."
        ),
        "Rice___healthy": (
            "Ihr Reisblatt sieht gesund aus. Halten Sie den Wasserstand richtig, "
            "geben Sie ihm Sonnenlicht und prüfen Sie die Blätter jede Woche."
        ),

        "Cotton___Leaf_curl": (
            "Baumwoll-Blattkräuselvirus, verbreitet durch Weiße Fliegen. Die "
            "Blätter rollen sich ein und verdicken sich, die Pflanzen bleiben "
            "klein. Entfernen Sie kranke Pflanzen, damit es sich nicht "
            "ausbreitet. Bekämpfen Sie Weiße Fliegen und verwenden Sie nächstes "
            "Mal resistentes Saatgut. Fragen Sie Ihr Landwirtschaftsamt nach dem "
            "richtigen Spray."
        ),
        "Cotton___healthy": (
            "Ihr Baumwollblatt sieht gesund aus. Gießen Sie es gut, geben Sie ihm "
            "Sonnenlicht und prüfen Sie die Blätter jede Woche."
        ),

    },
    "zh": {
        "Tomato___Bacterial_spot": (
            "细菌性斑点。请摘除病叶并扔掉（不要放入堆肥）。只浇土壤，不要浇叶子。"
            "如果当地农业部门建议，铜制杀菌剂喷洒可能会有帮助。"
        ),
        "Tomato___Early_blight": (
            "早疫病（一种真菌）。请摘除下部病叶。保持叶片干燥，给植株通风。"
            "如果当地农业部门建议，代森锰锌等杀菌剂喷洒可能会有帮助。下个季节"
            "不要在同一地方种番茄。"
        ),
        "Tomato___Late_blight": (
            "晚疫病——非常严重。请立即拔除病株并销毁。不要让叶片保持潮湿。"
            "尽快喷洒杀菌剂，并今天就向当地农业部门咨询。这种病在潮湿天气"
            "传播很快。"
        ),
        "Tomato___Leaf_Mold": (
            "叶霉病（一种真菌）。给植株通风和阳光——不要种得太密。浇土壤，"
            "不要浇叶子。摘除病叶。"
        ),
        "Tomato___Septoria_leaf_spot": (
            "斑枯病（一种真菌）。请摘除植株下部的病叶。保持地面清洁，在土壤"
            "上铺干草（覆盖物）。如有需要，杀菌剂喷洒可能会有帮助。"
        ),
        "Tomato___healthy": (
            "您的番茄叶看起来很健康。请继续给土壤浇水、晒太阳，每周检查"
            "一次叶片。"
        ),
        "Potato___Early_blight": (
            "早疫病（一种真菌）。请摘除下部病叶。只浇土壤。如果当地农业部门"
            "建议，代森锰锌杀菌剂喷洒可能会有帮助。"
        ),
        "Potato___Late_blight": (
            "晚疫病——对土豆非常严重。请立即拔除并销毁病株。尽快喷洒杀菌剂，"
            "并今天就向当地农业部门咨询。这种病几天内就能毁掉整片作物。"
        ),
        "Potato___healthy": (
            "您的土豆叶看起来很健康。请保持土壤稍湿、晒太阳，每周检查一次"
            "叶片。"
        ),
        "Corn_(maize)___Common_rust_": (
            "普通锈病（一种真菌）。天气变热变干时常常会自行停止。请摘除病重"
            "的叶片。下个季节请使用抗锈病的种子。"
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "北部叶枯病（一种真菌）。请摘除病叶。明年不要在同一块地里种玉米。"
            "抗病种子对下个季节有帮助。"
        ),
        "Corn_(maize)___healthy": (
            "您的玉米叶看起来很健康。请充分浇水、晒太阳，每周检查一次叶片。"
        ),
        "Pepper,_bell___Bacterial_spot": (
            "细菌性斑点病。请摘除病叶并丢弃（不要放入堆肥）。只给土壤浇水，不要浇到叶子上。如果农业部门建议，喷洒铜制剂可能会有帮助。"
        ),
        "Pepper,_bell___healthy": (
            "您的辣椒叶片看起来很健康。请继续给土壤浇水、提供阳光，并每周检查一次叶片。"
        ),
        "Wheat___Leaf_rust": (
            "叶锈病/褐锈病（真菌）。叶片上出现橙褐色斑点。请摘除病重的叶片，不要让叶片长期潮湿。如果农业部门建议，喷洒杀菌剂可能会有帮助。下个季节请 "
            "种植抗锈病的小麦品种。"
        ),
        "Wheat___Yellow_rust": (
            "条锈病/黄锈病（真菌），情况严重。叶片上出现黄色条状斑点。在凉爽潮湿的天气里传播很快。请尽快喷洒杀菌剂，并于今天向农业部门咨询。"
        ),
        "Wheat___Powdery_mildew": (
            "白粉病（真菌）。叶片上出现白色粉状斑块。请让植株通风见光，不要种得太密。摘除病叶。如有需要，喷洒杀菌剂可能会有帮助。"
        ),
        "Wheat___Septoria": (
            "壳针孢叶斑病（真菌）。下部叶片上出现带有小黑点的褐色斑点。请摘除病重的下部叶片，保持地面清洁。下个季节不要在同一块田里种小麦。如果农业部 "
            "门建议，喷洒杀菌剂可能会有帮助。"
        ),
        "Wheat___healthy": (
            "您的小麦叶片看起来很健康。请按需浇水、提供阳光，并每周检查一次叶片。"
        ),

        "Rice___Bacterial_blight": (
            "白叶枯病（细菌）。叶片从叶尖开始变黄干枯。请摘除病叶。不要使用过多的氮肥。如果农业部门建议，喷洒铜制剂可能会有帮助。请保持田水清洁。"
        ),
        "Rice___Brown_spot": (
            "褐斑病（真菌）。叶片上出现小的圆形褐色斑点。请使用健康种子和均衡肥料。摘除病叶。如果农业部门建议，喷洒杀菌剂可能会有帮助。"
        ),
        "Rice___Leaf_blast": (
            "稻瘟病（真菌），对水稻非常严重。叶片上出现中心灰色的长形斑点。在潮湿天气里传播很快。请尽快喷洒杀菌剂，并于今天向农业部门咨询。不要使用过 "
            "多的氮肥。"
        ),
        "Rice___healthy": (
            "您的水稻叶片看起来很健康。请保持适当的水位、提供阳光，并每周检查一次叶片。"
        ),

        "Cotton___Leaf_curl": (
            "棉花曲叶病毒，由粉虱传播。叶片卷曲变厚，植株长不大。请拔除病株以防止扩散。防治粉虱，下次使用抗病种子。请向农业部门咨询合适的药剂。"
        ),
        "Cotton___healthy": (
            "您的棉花叶片看起来很健康。请充分浇水、提供阳光，并每周检查一次叶片。"
        ),

    },
    "ar": {
        "Tomato___Bacterial_spot": (
            "البقعة البكتيرية. أزل الأوراق المريضة وتخلص منها (لا تضعها في "
            "السماد). اسقِ التربة فقط، ولا تسقِ الأوراق أبدًا. قد يساعد رش "
            "النحاس إذا نصح بذلك مكتب الزراعة المحلي."
        ),
        "Tomato___Early_blight": (
            "اللفحة المبكرة (فطر). أزل الأوراق السفلية المريضة. حافظ على جفاف "
            "الأوراق ووفر الهواء للنباتات. قد يساعد رش مبيد فطري مثل المانكوزيب "
            "إذا نصح بذلك مكتب الزراعة المحلي. لا تزرع الطماطم في المكان نفسه "
            "الموسم القادم."
        ),
        "Tomato___Late_blight": (
            "اللفحة المتأخرة - خطيرة جدًا. أزل النباتات المريضة فورًا وأتلفها. "
            "لا تدع الأوراق تبقى مبللة. رش مبيدًا فطريًا بسرعة واسأل مكتب "
            "الزراعة المحلي اليوم. ينتشر هذا المرض بسرعة في الطقس الرطب."
        ),
        "Tomato___Leaf_Mold": (
            "العفن الورقي (فطر). وفر للنباتات الهواء وأشعة الشمس - ولا تزرعها "
            "متقاربة جدًا. اسقِ التربة وليس الأوراق. أزل الأوراق المريضة."
        ),
        "Tomato___Septoria_leaf_spot": (
            "بقعة سبتوريا الورقية (فطر). أزل الأوراق المريضة من أسفل النبات. "
            "حافظ على نظافة الأرض وضع عشبًا جافًا (غطاءً) على التربة. قد يساعد "
            "رش مبيد فطري عند الحاجة."
        ),
        "Tomato___healthy": (
            "ورقة الطماطم تبدو سليمة. استمر في سقي التربة، ووفر لها أشعة "
            "الشمس، وافحص الأوراق كل أسبوع."
        ),
        "Potato___Early_blight": (
            "اللفحة المبكرة (فطر). أزل الأوراق السفلية المريضة. اسقِ التربة "
            "فقط. قد يساعد رش مبيد المانكوزيب الفطري إذا نصح بذلك مكتب الزراعة "
            "المحلي."
        ),
        "Potato___Late_blight": (
            "اللفحة المتأخرة - خطيرة جدًا على البطاطس. أزل النباتات المريضة "
            "وأتلفها فورًا. رش مبيدًا فطريًا بسرعة واسأل مكتب الزراعة المحلي "
            "اليوم. يمكن لهذا المرض أن يدمر المحصول كله في أيام."
        ),
        "Potato___healthy": (
            "ورقة البطاطس تبدو سليمة. حافظ على رطوبة التربة قليلًا، ووفر لها "
            "أشعة الشمس، وافحص الأوراق كل أسبوع."
        ),
        "Corn_(maize)___Common_rust_": (
            "الصدأ الشائع (فطر). يتوقف غالبًا عندما يصبح الطقس حارًا وجافًا. "
            "أزل الأوراق المريضة جدًا. الموسم القادم استخدم بذورًا مقاومة "
            "للصدأ."
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "اللفحة الشمالية للأوراق (فطر). أزل الأوراق المريضة. لا تزرع الذرة "
            "في الحقل نفسه العام القادم. البذور المقاومة تساعد الموسم القادم."
        ),
        "Corn_(maize)___healthy": (
            "ورقة الذرة تبدو سليمة. اسقها جيدًا، ووفر لها أشعة الشمس، وافحص "
            "الأوراق كل أسبوع."
        ),
        "Pepper,_bell___Bacterial_spot": (
            "بقعة بكتيرية. أزل الأوراق المريضة وتخلص منها (لا تضعها في السماد "
            "العضوي). اسقِ التربة فقط، ولا تسقِ الأوراق أبدًا. قد يساعد رش النحاس "
            "إذا نصح بذلك مكتب الزراعة."
        ),
        "Pepper,_bell___healthy": (
            "ورقة الفلفل تبدو سليمة. استمر في سقي التربة، ووفر لها أشعة الشمس، "
            "وافحص الأوراق كل أسبوع."
        ),
        "Wheat___Leaf_rust": (
            "صدأ الأوراق / الصدأ البني (فطر). بقع برتقالية بنية على الأوراق. أزل "
            "الأوراق المريضة بشدة ولا تدع الأوراق تبقى مبللة. قد يساعد رش مبيد "
            "فطري إذا نصح بذلك مكتب الزراعة. ازرع صنف قمح مقاوم للصدأ في الموسم "
            "القادم."
        ),
        "Wheat___Yellow_rust": (
            "الصدأ الأصفر / الصدأ المخطط (فطر) - خطير. خطوط صفراء من البقع على "
            "الأوراق. ينتشر بسرعة في الطقس البارد الرطب. رش مبيدًا فطريًا بسرعة "
            "واسأل مكتب الزراعة اليوم."
        ),
        "Wheat___Powdery_mildew": (
            "البياض الدقيقي (فطر). بقع بيضاء مسحوقية على الأوراق. وفر للنباتات "
            "الهواء وأشعة الشمس - ولا تزرعها متقاربة جدًا. أزل الأوراق المريضة. "
            "قد يساعد رش مبيد فطري عند الحاجة."
        ),
        "Wheat___Septoria": (
            "تبقع سيبتوريا (فطر). بقع بنية فيها نقاط سوداء صغيرة على الأوراق "
            "السفلية. أزل الأوراق السفلية المريضة وحافظ على نظافة الأرض. لا تزرع "
            "القمح في الحقل نفسه في الموسم القادم. قد يساعد رش مبيد فطري إذا نصح "
            "بذلك مكتب الزراعة."
        ),
        "Wheat___healthy": (
            "ورقة القمح تبدو سليمة. اسقِ عند الحاجة، ووفر لها أشعة الشمس، وافحص "
            "الأوراق كل أسبوع."
        ),

        "Rice___Bacterial_blight": (
            "اللفحة البكتيرية للأوراق. تتحول الأوراق إلى اللون الأصفر من الطرف "
            "وتجف. أزل الأوراق المريضة. لا تستخدم الكثير من السماد النيتروجيني. "
            "قد يساعد رش النحاس إذا نصح بذلك مكتب الزراعة. حافظ على نظافة مياه "
            "الحقل."
        ),
        "Rice___Brown_spot": (
            "البقعة البنية (فطر). بقع بنية صغيرة مستديرة على الأوراق. استخدم "
            "بذورًا سليمة وسمادًا متوازنًا. أزل الأوراق المريضة. قد يساعد رش مبيد "
            "فطري إذا نصح بذلك مكتب الزراعة."
        ),
        "Rice___Leaf_blast": (
            "لفحة الأوراق (فطر) - خطيرة جدًا على الأرز. بقع طويلة ذات مراكز "
            "رمادية على الأوراق. تنتشر بسرعة في الطقس الرطب. رش مبيدًا فطريًا "
            "بسرعة واسأل مكتب الزراعة اليوم. لا تستخدم الكثير من السماد "
            "النيتروجيني."
        ),
        "Rice___healthy": (
            "ورقة الأرز تبدو سليمة. حافظ على مستوى الماء المناسب، ووفر لها أشعة "
            "الشمس، وافحص الأوراق كل أسبوع."
        ),

        "Cotton___Leaf_curl": (
            "فيروس تجعد أوراق القطن، ينتشر عن طريق الذبابة البيضاء. تتجعد الأوراق "
            "وتسمك، وتبقى النباتات صغيرة. أزل النباتات المريضة حتى لا ينتشر. كافح "
            "الذبابة البيضاء واستخدم بذورًا مقاومة في المرة القادمة. اسأل مكتب "
            "الزراعة عن الرش المناسب."
        ),
        "Cotton___healthy": (
            "ورقة القطن تبدو سليمة. اسقِها جيدًا، ووفر لها أشعة الشمس، وافحص "
            "الأوراق كل أسبوع."
        ),

    },
}


# ---------------------------------------------------------------------------
# Helpers (English fallback if a translation is ever missing)
# ---------------------------------------------------------------------------
def get_ui_text(lang):
    """UI strings for a language code; English if unknown."""
    return UI_TEXT.get(lang, UI_TEXT["en"])


def get_display_name(lang, class_key):
    """Translated display name for one class; English if missing."""
    return DISPLAY_NAME_I18N.get(lang, DISPLAY_NAME_I18N["en"]).get(
        class_key, DISPLAY_NAME.get(class_key, class_key)
    )


def get_advice(lang, class_key):
    """Translated advice for one class; English if missing."""
    return ADVICE_I18N.get(lang, ADVICE_I18N["en"]).get(
        class_key, ADVICE.get(class_key, "")
    )
