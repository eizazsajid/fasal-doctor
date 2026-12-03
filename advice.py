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
        "spread. Control whiteflies and use resistant seed next time. Ask your agriculture office."
    ),
    "Cotton___healthy": (
        "Your cotton leaf looks healthy. Water it well, give it sunlight, and "
        "check the leaves every week."
    ),


    "Banana___Sigatoka": (
        "Sigatoka leaf spot is a fungus. Yellow streaks turn into brown spots with "
        "grey centres. Remove very sick leaves. Keep air moving between plants. A "
        "fungicide spray can help if your agriculture office advises it."
    ),
    "Banana___Xanthomonas": (
        "Xanthomonas wilt is a bacterial disease and very serious. Leaves turn yellow "
        "and wilt, and the plant may die. Remove and destroy sick plants at once. Do "
        "not share cutting tools between plants without cleaning them. Ask your "
        "agriculture office today."
    ),
    "Banana___healthy": (
        "Your banana leaf looks healthy. Water it well, give it sunlight, and check "
        "the leaves every week."
    ),
    "Mango___Anthracnose": (
        "Anthracnose is a fungus. Black spots appear on leaves, flowers and fruit. "
        "Remove sick leaves and fallen fruit. Keep the tree open to air and sunlight. "
        "A fungicide spray can help if your agriculture office advises it."
    ),
    "Mango___Bacterial_Canker": (
        "Bacterial canker. Dark watery spots and cracks on leaves, stems and fruit. "
        "Cut off sick branches and destroy them. Do not work on wet trees. A copper "
        "spray can help if your agriculture office advises it."
    ),
    "Mango___Cutting_Weevil": (
        "Cutting weevil is an insect. It cuts young leaves and shoots. Collect and "
        "destroy fallen leaves and cut shoots. Keep the orchard clean. Ask your "
        "agriculture office about the right spray."
    ),
    "Mango___Die_Back": (
        "Die back is a fungus. Branch tips dry and die from the top down. Cut the dry "
        "branches well below the sick part and destroy them. Keep the tree healthy "
        "with water and food. A fungicide spray can help if needed."
    ),
    "Mango___Gall_Midge": (
        "Gall midge is a small fly. Small bumps (galls) grow on leaves and flowers. "
        "Remove the galled leaves and destroy them. Keep the orchard clean. Ask your "
        "agriculture office about the right spray."
    ),
    "Mango___Healthy": (
        "Your mango leaf looks healthy. Water the tree well, give it sunlight, and "
        "check the leaves every week."
    ),
    "Mango___Powdery_Mildew": (
        "Powdery mildew is a fungus. White powdery patches on leaves and flowers. "
        "Flowers may fall and fruit may not set. Give the tree air and sunlight. A "
        "fungicide spray can help if your agriculture office advises it."
    ),
    "Mango___Sooty_Mould": (
        "Sooty mould is a black fungus that grows on the sticky drops left by "
        "sap-sucking insects. It makes a black coating on leaves. Control the insects "
        "first, then wash the leaves. Ask your agriculture office."
    ),
    "Orange___Haunglongbing_(Citrus_greening)": (
        "Citrus greening (Huanglongbing) is a serious bacterial disease spread by a "
        "small insect (psyllid). Leaves turn yellow in patches and fruit stays small "
        "and bitter. There is no cure. Remove badly sick trees so it does not spread, "
        "control the psyllid insect, and plant only healthy nursery trees. Ask your "
        "agriculture office."
    ),
    "Sugarcane___Banded_Chlorosis": (
        "Banded chlorosis. Pale yellow bands grow across the leaves. It is often "
        "caused by weather stress or a nutrient problem, not an infection. Give "
        "balanced fertilizer and water. Ask your agriculture office if it spreads."
    ),
    "Sugarcane___Brown_Rust": (
        "Brown rust is a fungus. Small orange-brown spots on the leaves. It spreads "
        "in warm, wet weather. Remove very sick leaves. A fungicide spray can help if "
        "your agriculture office advises it. Use a resistant variety next season."
    ),
    "Sugarcane___Brown_Spot": (
        "Brown spot is a fungus. Small brown round spots on the leaves. Remove very "
        "sick leaves. Use healthy seed cane and do not plant cane in the same field "
        "every year. A fungicide spray can help if your agriculture office advises "
        "it."
    ),
    "Sugarcane___Grassy_Shoot": (
        "Grassy shoot disease. Many thin, grass-like shoots grow instead of a normal "
        "cane. There is no spray cure. Remove and destroy the sick plants at once and "
        "use healthy seed cane. Ask your agriculture office."
    ),
    "Sugarcane___Healthy": (
        "Your sugarcane leaf looks healthy. Water it well, give it sunlight, and "
        "check the leaves every week."
    ),
    "Sugarcane___Pokkah_Boeng": (
        "Pokkah boeng is a fungus. Young leaves twist and bend, and the top of the "
        "cane may rot. Remove the sick tops. Do not use too much nitrogen fertilizer. "
        "A fungicide spray can help if your agriculture office advises it."
    ),
    "Sugarcane___Sett_Rot": (
        "Sett rot is a fungus. The planted cane piece (sett) rots and does not "
        "sprout. Use healthy seed cane and treat the setts before planting, as your "
        "agriculture office advises. Do not plant in waterlogged fields."
    ),
    "Sugarcane___Smut": (
        "Smut is a fungus. A long black whip grows from the top of the cane. Cut it "
        "off at once and destroy it — do not let the black dust spread. Use healthy "
        "seed cane and a resistant variety. Ask your agriculture office."
    ),
    "Sugarcane___Viral_Disease": (
        "Viral disease (mosaic type). Yellow-green mosaic patterns on the leaves and "
        "stunted growth. There is no spray cure. Remove sick plants and use healthy, "
        "disease-free seed cane. Control sap-sucking insects. Ask your agriculture "
        "office."
    ),
    "Sugarcane___Yellow_Leaf": (
        "Yellow leaf disease. Leaves turn yellow from the tip, starting with older "
        "leaves. It is often linked to a virus and aphids. Remove very sick plants "
        "and control aphids. Ask your agriculture office."
    ),
    "Guava___Anthracnose": (
        "Anthracnose (a fungus). Small black spots on the leaves and fruit. "
        "Remove the sick leaves and fallen fruit. Give the tree air and "
        "sunlight. A fungicide spray can help if your agriculture office "
        "advises it."
    ),
    "Guava___Canker": (
        "Canker. Raised brown spots with a rough surface on the leaves. "
        "Remove the sick leaves. Give the tree air and sunlight. A copper "
        "spray can help if your agriculture office advises it."
    ),
    "Guava___Dot": (
        "Leaf dot. Small round green-grey dots on the leaves. It is usually "
        "a mild disease. Remove the sick leaves and give the tree air and "
        "sunlight. Improve drainage so the leaves dry quickly."
    ),
    "Guava___Rust": (
        "Rust. Orange-red spots on the leaves. It is usually mild on healthy "
        "trees. Remove the sick leaves, give the tree air and sunlight, and "
        "do not let the leaves stay wet."
    ),
    "Guava___healthy": (
        "Your guava leaf looks healthy. Water the soil, give it sunlight, "
        "and check the leaves every week."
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


    "Banana___Sigatoka": 'Banana - Sigatoka Leaf Spot',
    "Banana___Xanthomonas": 'Banana - Xanthomonas Wilt',
    "Banana___healthy": 'Banana - Healthy',
    "Mango___Anthracnose": 'Mango - Anthracnose',
    "Mango___Bacterial_Canker": 'Mango - Bacterial Canker',
    "Mango___Cutting_Weevil": 'Mango - Cutting Weevil',
    "Mango___Die_Back": 'Mango - Die Back',
    "Mango___Gall_Midge": 'Mango - Gall Midge',
    "Mango___Healthy": 'Mango - Healthy',
    "Mango___Powdery_Mildew": 'Mango - Powdery Mildew',
    "Mango___Sooty_Mould": 'Mango - Sooty Mould',
    "Orange___Haunglongbing_(Citrus_greening)": 'Orange - Citrus Greening (Huanglongbing)',
    "Sugarcane___Banded_Chlorosis": 'Sugarcane - Banded Chlorosis',
    "Sugarcane___Brown_Rust": 'Sugarcane - Brown Rust',
    "Sugarcane___Brown_Spot": 'Sugarcane - Brown Spot',
    "Sugarcane___Grassy_Shoot": 'Sugarcane - Grassy Shoot',
    "Sugarcane___Healthy": 'Sugarcane - Healthy',
    "Sugarcane___Pokkah_Boeng": 'Sugarcane - Pokkah Boeng',
    "Sugarcane___Sett_Rot": 'Sugarcane - Sett Rot',
    "Sugarcane___Smut": 'Sugarcane - Smut',
    "Sugarcane___Viral_Disease": 'Sugarcane - Viral Disease',
    "Sugarcane___Yellow_Leaf": 'Sugarcane - Yellow Leaf',
    "Guava___Anthracnose": 'Guava - Anthracnose',
    "Guava___Canker": 'Guava - Canker',
    "Guava___Dot": 'Guava - Dot',
    "Guava___Rust": 'Guava - Rust',
    "Guava___healthy": 'Guava - Healthy',
}

# ---------------------------------------------------------------------------
# Languages
# ---------------------------------------------------------------------------
# Language code -> label shown in the selector. "Fasal Doctor" stays as the
# brand name in every language; only the descriptive part is translated.
LANGUAGES = {
    "en": "English",
    "ur": "اردو (Urdu)",
    "hi": "हिन्दी (Hindi)",
    "zh": "中文 (Chinese - Simplified)",
    "bn": "বাংলা (Bengali)",
    "es": "Español (Spanish)",
    "ko": "한국어 (Korean)",
}

# ---------------------------------------------------------------------------
# App interface text, per language
# ---------------------------------------------------------------------------
UI_TEXT = {
    "en": {
        "title": "Fasal Doctor - Crop Disease Check",
        "subtitle": "Take a clear photo of ONE leaf (tomato, potato, corn/maize, pepper, wheat, rice, cotton, orange, mango, banana, sugarcane or guava) and upload it. The app tells you the disease and simple advice.",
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
        "how_to_title": "\U0001f4d6 How to use this app",
        "how_to": (
            "**1. Pick ONE sick leaf** from the plant \u2014 tomato, potato, corn, pepper, wheat, rice, cotton, orange, mango, banana, sugarcane or guava.\n"
            "**2. Take a clear photo** of the leaf in daylight, close up, with "
            "the whole leaf in the photo.\n"
            "**3. Tap Upload** and choose the photo.\n"
            "**4. Read the result** \u2014 the app tells you the disease, how sure "
            "it is, and what to do."
        ),
        "how_to_tips": (
            "\U0001f4a1 Tips: one leaf in one photo, not the whole plant. Take the photo "
            "in daylight. For wheat, take a close-up of a single leaf \u2014 a field "
            "photo from far away does not work well."
        ),
        "about": (
            "Free for farmers \u2022 Checks 52 diseases in 12 crops \u2022 "
            "Built by Eizaz Sajid"
        ),
    },
    "ur": {
        "title": "Fasal Doctor - فصل کی بیماری کی جانچ",
        "subtitle": "ایک پتے (ٹماٹر، آلو، مکئی، مرچ، گندم، چاول، کپاس، کینو، آم، کیلا، گنا یا امرود) کی صاف تصویر لیں اور اپ لوڈ کریں۔ ایپ آپ کو بیماری اور آسان مشورہ بتائے گی۔",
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
        "how_to_title": "\U0001f4d6 \u0627\u06cc\u067e \u06a9\u06cc\u0633\u06d2 \u0627\u0633\u062a\u0639\u0645\u0627\u0644 \u06a9\u0631\u06cc\u06ba",
        "how_to": (
            "**1. \u067e\u0648\u062f\u06d2 \u0633\u06d2 \u0627\u06cc\u06a9 \u0628\u06cc\u0645\u0627\u0631 \u067e\u062a\u0627 \u0686\u0646\u06cc\u06ba** \u2014 \u0679\u0645\u0627\u0679\u0631\u060c \u0622\u0644\u0648\u060c \u0645\u06a9\u0626\u06cc\u060c \u0645\u0631\u0686\u060c \u06af\u0646\u062f\u0645\u060c \u0686\u0627\u0648\u0644\u060c \u06a9\u067e\u0627\u0633\u060c \u06a9\u06cc\u0646\u0648\u060c \u0622\u0645\u060c \u06a9\u06cc\u0644\u0627\u060c \u06af\u0646\u0627 \u06cc\u0627 \u0627\u0645\u0631\u0648\u062f\u06d4\n"
            "**2. \u062f\u0646 \u06a9\u06cc \u0631\u0648\u0634\u0646\u06cc \u0645\u06cc\u06ba \u067e\u062a\u06d2 \u06a9\u06cc \u0635\u0627\u0641 \u062a\u0635\u0648\u06cc\u0631 \u0644\u06cc\u06ba** \u2014 \u0642\u0631\u06cc\u0628 \u0633\u06d2\u060c \u067e\u0648\u0631\u0627 \u067e\u062a\u0627 "
            "\u062a\u0635\u0648\u06cc\u0631 \u0645\u06cc\u06ba \u0622\u0626\u06d2\u06d4\n"
            "**3. \u0627\u067e \u0644\u0648\u0688 \u062f\u0628\u0627\u0626\u06cc\u06ba** \u0627\u0648\u0631 \u062a\u0635\u0648\u06cc\u0631 \u0686\u0646\u06cc\u06ba\u06d4\n"
            "**4. \u0646\u062a\u06cc\u062c\u06c1 \u067e\u0691\u06be\u06cc\u06ba** \u2014 \u0627\u06cc\u067e \u0628\u06cc\u0645\u0627\u0631\u06cc\u060c \u06cc\u0642\u06cc\u0646 \u0627\u0648\u0631 \u06a9\u06cc\u0627 \u06a9\u0631\u0646\u0627 \u06c1\u06d2\u060c \u0628\u062a\u0627 \u062f\u06d2 \u06af\u06cc\u06d4"
        ),
        "how_to_tips": (
            "\U0001f4a1 \u0645\u0634\u0648\u0631\u06c1: \u0627\u06cc\u06a9 \u062a\u0635\u0648\u06cc\u0631 \u0645\u06cc\u06ba \u0627\u06cc\u06a9 \u06c1\u06cc \u067e\u062a\u0627 \u06c1\u0648\u060c \u067e\u0648\u0631\u0627 \u067e\u0648\u062f\u0627 \u0646\u06c1\u06cc\u06ba\u06d4 \u062a\u0635\u0648\u06cc\u0631 \u062f\u0646 \u06a9\u06cc "
            "\u0631\u0648\u0634\u0646\u06cc \u0645\u06cc\u06ba \u0644\u06cc\u06ba\u06d4 \u06af\u0646\u062f\u0645 \u06a9\u06d2 \u0644\u06cc\u06d2 \u0627\u06cc\u06a9 \u067e\u062a\u06d2 \u06a9\u06cc \u0642\u0631\u06cc\u0628\u06cc \u062a\u0635\u0648\u06cc\u0631 \u0644\u06cc\u06ba \u2014 \u06a9\u06be\u06cc\u062a \u06a9\u06cc "
            "\u062f\u0648\u0631 \u0633\u06d2 \u0644\u06cc \u06af\u0626\u06cc \u062a\u0635\u0648\u06cc\u0631 \u0679\u06cc\u06a9 \u06a9\u0627\u0645 \u0646\u06c1\u06cc\u06ba \u06a9\u0631\u062a\u06cc\u06d4"
        ),
        "about": (
            "\u06a9\u0633\u0627\u0646\u0648\u06ba \u06a9\u06d2 \u0644\u06cc\u06d2 \u0645\u0641\u062a \u2022 12 \u0641\u0635\u0644\u0648\u06ba \u06a9\u06cc 52 \u0628\u06cc\u0645\u0627\u0631\u06cc\u0627\u06ba \u0686\u06cc\u06a9 \u06a9\u0631\u062a\u0627 \u06c1\u06d2 \u2022 "
            "\u0628\u0646\u0627\u0646\u06d2 \u0648\u0627\u0644\u0627: \u0627\u0639\u0632\u0627\u0632 \u0633\u0627\u062c\u062f"
        ),
    },
    "ko": {
        "title": "Fasal Doctor - 작물 병해 진단",
        "subtitle": "잎 한 장(토마토, 감자, 옥수수, 고추, 밀, 쌀, 목화, 오렌지, 망고, 바나나, 사탕수수 또는 구아바)을 선명하게 찍어 업로드하세요. 앱이 병명과 간단한 대처법을 알려줍니다.",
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
        "how_to_title": "\U0001f4d6 \uc571 \uc0ac\uc6a9 \ubc29\ubc95",
        "how_to": (
            "**1. \ubcd1\ub4e0 \uc78e \ud558\ub098\ub97c \uace0\ub974\uc138\uc694** \u2014 \ud1a0\ub9c8\ud1a0, \uac10\uc790, \uc625\uc218\uc218, \uace0\ucd94, \ubc00, \uc300, \ubaa9\ud654, \uc624\ub80c\uc9c0, \ub9dd\uace0, \ubc14\ub098\ub098, \uc0ac\ud0d5\uc218\uc218 \ub610\ub294 \uad6c\uc544\ubc14.\n"
            "**2. \ub0ae\uc5d0 \uc78e\uc744 \uac00\uae4c\uc774\uc5d0\uc11c \uc120\uba85\ud558\uac8c \ucc0d\uc73c\uc138\uc694** \u2014 \uc78e \uc804\uccb4\uac00 \uc0ac\uc9c4\uc5d0 "
            "\ub098\uc640\uc57c \ud569\ub2c8\ub2e4.\n"
            "**3. \uc5c5\ub85c\ub4dc\ub97c \ub20c\ub7ec** \uc0ac\uc9c4\uc744 \uc120\ud0dd\ud558\uc138\uc694.\n"
            "**4. \uacb0\uacfc\ub97c \ud655\uc778\ud558\uc138\uc694** \u2014 \uc571\uc774 \ubcd1\uba85, \ud655\uc2e0\ub3c4, \ub300\ucc98 \ubc29\ubc95\uc744 \uc54c\ub824\uc90d\ub2c8\ub2e4."
        ),
        "how_to_tips": (
            "\U0001f4a1 \ud301: \ud55c \uc0ac\uc9c4\uc5d0\ub294 \uc78e \ud558\ub098\ub9cc, \uc2dd\ubb3c \uc804\uccb4\uac00 \uc544\ub2d9\ub2c8\ub2e4. \ub0ae\uc5d0 \ucc0d\uc73c\uc138\uc694. "
            "\ubc00\uc740 \uc78e \ud558\ub098\ub97c \uac00\uae4c\uc774\uc5d0\uc11c \ucc0d\uc73c\uc138\uc694 \u2014 \uba40\ub9ac\uc11c \ucc0d\uc740 \ubc2d \uc0ac\uc9c4\uc740 \uc798 "
            "\uc548 \ub429\ub2c8\ub2e4."
        ),
        "about": (
            "\ub18d\ubbfc\uc744 \uc704\ud55c \ubb34\ub8cc \uc571 \u2022 12\uac00\uc9c0 \uc791\ubb3c, 52\uac00\uc9c0 \ubcd1\ud574 \uc9c4\ub2e8 \u2022 "
            "\uac1c\ubc1c\uc790: Eizaz Sajid"
        ),
    },
    "zh": {
        "title": "Fasal Doctor - 作物病害检测",
        "subtitle": "拍一张清晰的单片叶子照片（番茄、土豆、玉米、辣椒、小麦、水稻、棉花、橙子、芒果、香蕉、甘蔗或番石榴）并上传。应用会告诉您病害名称和简单的处理建议。",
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
        "how_to_title": "\U0001f4d6 \u5982\u4f55\u4f7f\u7528\u672c\u5e94\u7528",
        "how_to": (
            "**1. \u6311\u9009\u4e00\u7247\u75c5\u53f6**\u2014\u2014\u756a\u8304\u3001\u571f\u8c46\u3001\u7389\u7c73\u3001\u8fa3\u6912\u3001\u5c0f\u9ea6\u3001\u6c34\u7a3b\u3001\u68c9\u82b1\u3001\u6a59\u5b50\u3001\u8292\u679c\u3001\u9999\u8549\u3001\u7518\u8517\u6216\u756a\u77f3\u69b4\u3002\n"
            "**2. \u5728\u767d\u5929\u8fd1\u8ddd\u7a0d\u62cd\u4e00\u5f20\u6e05\u6670\u7684\u7167\u7247**\uff0c\u6574\u7247\u53f6\u5b50\u90fd\u8981\u62cd\u8fdb\u7167\u7247\u3002\n"
            "**3. \u70b9\u51fb\u4e0a\u4f20**\uff0c\u9009\u62e9\u7167\u7247\u3002\n"
            "**4. \u67e5\u770b\u7ed3\u679c**\u2014\u2014\u5e94\u7528\u4f1a\u544a\u8bc9\u60a8\u75c5\u540d\u3001\u53ef\u4fe1\u5ea6\u4ee5\u53ca\u5904\u7406\u65b9\u6cd5\u3002"
        ),
        "how_to_tips": (
            "\U0001f4a1 \u63d0\u793a\uff1a\u4e00\u5f20\u7167\u7247\u53ea\u62cd\u4e00\u7247\u53f6\u5b50\uff0c\u4e0d\u8981\u62cd\u6574\u682a\u690d\u7269\u3002\u8bf7\u5728\u767d\u5929\u62cd\u7167\u3002"
            "\u5c0f\u9ea6\u8bf7\u8fd1\u8ddd\u7a0d\u62cd\u5355\u7247\u53f6\u5b50\u2014\u2014\u8fdc\u5904\u62cd\u7684\u7530\u95f4\u7167\u7247\u6548\u679c\u4e0d\u597d\u3002"
        ),
        "about": (
            "\u514d\u8d39\u4f9b\u519c\u6c11\u4f7f\u7528 \u2022 \u53ef\u68c0\u67e5 12 \u79cd\u4f5c\u7269\u7684 52 \u79cd\u75c5\u5bb3 \u2022 "
            "\u5f00\u53d1\u8005\uff1aEizaz Sajid"
        ),
    },
    "hi": {
        "title": "Fasal Doctor - फसल रोग जाँच",
        "subtitle": (
            "एक पत्ते (टमाटर, आलू, मक्का, मिर्च, गेहूँ, चावल, कपास, संतरा, आम, केला, "
            "गन्ना या अमरूद) की साफ़ फ़ोटो लें और अपलोड करें। ऐप आपको बीमारी और आसान "
            "सलाह बताएगा।"
        ),
        "upload_label": "पत्ते की फ़ोटो अपलोड करें",
        "image_caption": "आपके पत्ते की फ़ोटो",
        "spinner": "पत्ता जाँचा जा रहा है...",
        "heading_disease": "बीमारी",
        "heading_confidence": "कितना भरोसा है",
        "heading_what_to_do": "क्या करें",
        "other_possibilities": "अन्य संभावनाएँ:",
        "note": (
            "यह फ़ोटो से पहला अनुमान है। कोई भी रसायन छिड़कने से पहले अपने स्थानीय "
            "कृषि कार्यालय से पुष्टि करें।"
        ),
        "how_to_title": "📖 इस ऐप का उपयोग कैसे करें",
        "how_to": (
            "**1. एक बीमार पत्ता चुनें** — टमाटर, आलू, मक्का, मिर्च, गेहूँ, चावल, "
            "कपास, संतरा, आम, केला, गन्ना या अमरूद का।\n**2. दिन की रोशनी में पत्ते "
            "की साफ़ फ़ोटो लें**, करीब से, पूरा पत्ता फ़ोटो में आए।\n**3. अपलोड "
            "दबाएँ** और फ़ोटो चुनें।\n**4. नतीजा पढ़ें** — ऐप बीमारी, कितना भरोसा है, "
            "और क्या करना है, यह बताएगा।"
        ),
        "how_to_tips": (
            "💡 सुझाव: एक फ़ोटो में एक पत्ता, पूरा पौधा नहीं। फ़ोटो दिन की रोशनी में "
            "लें। गेहूँ के लिए एक पत्ते का करीब से फ़ोटो लें — दूर से खेत की फ़ोटो "
            "ठीक काम नहीं करती।"
        ),
        "about": (
            "किसानों के लिए मुफ़्त • 12 फ़सलों की 52 बीमारियाँ जाँचता है • बनाया: "
            "Eizaz Sajid"
        ),
    },
    "bn": {
        "title": "Fasal Doctor - ফসলের রোগ পরীক্ষা",
        "subtitle": "একটি পাতার পরিষ্কার ছবি তুলুন (টমেটো, আলু, ভুট্টা, ক্যাপসিকাম, গম, ধান, তুলা, কমলা, আম, কলা, আখ বা পেয়ারা) এবং আপলোড করুন। অ্যাপটি রোগটি জানাবে এবং সহজ পরামর্শ দেবে।",
        "upload_label": "পাতার ছবি আপলোড করুন",
        "image_caption": "আপনার পাতার ছবি",
        "spinner": "পাতা পরীক্ষা করা হচ্ছে...",
        "heading_disease": "রোগ",
        "heading_confidence": "কতটা নিশ্চিত",
        "heading_what_to_do": "কী করবেন",
        "other_possibilities": "অন্যান্য সম্ভাবনা:",
        "note": "এটি ছবি দেখে প্রথম অনুমান মাত্র। কোনো রাসায়নিক ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসের সঙ্গে নিশ্চিত করুন।",
        "how_to_title": "📖 এই অ্যাপটি কীভাবে ব্যবহার করবেন",
        "how_to": "**১. একটি অসুস্থ পাতা বেছে নিন** — টমেটো, আলু, ভুট্টা, ক্যাপসিকাম, গম, ধান, তুলা, কমলা, আম, কলা, আখ বা পেয়ারা।\n**২. পরিষ্কার ছবি তুলুন** — দিনের আলোতে, কাছ থেকে, পুরো পাতাটি ছবিতে রেখে।\n**৩. আপলোড চাপুন** এবং ছবিটি বেছে নিন।\n**৪. ফলাফল পড়ুন** — অ্যাপটি রোগটি, কতটা নিশ্চিত এবং কী করবেন তা জানাবে।",
        "how_to_tips": "💡 পরামর্শ: একটি ছবিতে একটি পাতা, পুরো গাছ নয়। দিনের আলোতে ছবি তুলুন। গমের জন্য একটি পাতার কাছ থেকে ছবি তুলুন — দূর থেকে মাঠের ছবি ভালো কাজ করে না।",
        "about": "কৃষকদের জন্য বিনামূল্যে • ১২টি ফসলের ৫২টি রোগ পরীক্ষা করে • তৈরি করেছেন Eizaz Sajid",
    },
    "es": {
        "title": "Fasal Doctor - Revisión de enfermedades de cultivos",
        "subtitle": "Tome una foto clara de UNA hoja (tomate, papa, maíz, pimiento, trigo, arroz, algodón, naranja, mango, plátano, caña de azúcar o guayaba) y súbala. La aplicación le dirá la enfermedad y un consejo sencillo.",
        "upload_label": "Subir una foto de la hoja",
        "image_caption": "Su foto de la hoja",
        "spinner": "Revisando la hoja...",
        "heading_disease": "Enfermedad",
        "heading_confidence": "Qué tan seguro",
        "heading_what_to_do": "Qué hacer",
        "other_possibilities": "Otras posibilidades:",
        "note": "Esto es solo una primera suposición a partir de una foto. Por favor, confirme con su oficina local de agricultura antes de rociar cualquier producto químico.",
        "how_to_title": "📖 Cómo usar esta aplicación",
        "how_to": "**1. Elija UNA hoja enferma** — tomate, papa, maíz, pimiento, trigo, arroz, algodón, naranja, mango, plátano, caña de azúcar o guayaba.\n**2. Tome una foto clara** de la hoja a la luz del día, de cerca, con toda la hoja en la foto.\n**3. Toque Subir** y elija la foto.\n**4. Lea el resultado** — la aplicación le dirá la enfermedad, qué tan segura está y qué hacer.",
        "how_to_tips": "💡 Consejos: una hoja por foto, no toda la planta. Tome la foto a la luz del día. Para el trigo, tome un primer plano de una sola hoja — una foto del campo desde lejos no funciona bien.",
        "about": "Gratis para los agricultores • Revisa 52 enfermedades en 12 cultivos • Creada por Eizaz Sajid",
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


    "Banana___Sigatoka": 'کیلا - سگا ٹوکا (Banana - Sigatoka)',
    "Banana___Xanthomonas": 'کیلا - زینتھوموناس ولٹ (Banana - Xanthomonas Wilt)',
    "Banana___healthy": 'کیلا - صحت مند (Banana - Healthy)',
    "Mango___Anthracnose": 'آم - اینتھراکنوز (Mango - Anthracnose)',
    "Mango___Bacterial_Canker": 'آم - بیکٹیریل کینکر (Mango - Bacterial Canker)',
    "Mango___Cutting_Weevil": 'آم - کٹنگ ویول (Mango - Cutting Weevil)',
    "Mango___Die_Back": 'آم - ڈائی بیک (Mango - Die Back)',
    "Mango___Gall_Midge": 'آم - گال مڈج (Mango - Gall Midge)',
    "Mango___Healthy": 'آم - صحت مند (Mango - Healthy)',
    "Mango___Powdery_Mildew": 'آم - پاؤڈری ملڈیو (Mango - Powdery Mildew)',
    "Mango___Sooty_Mould": 'آم - سوٹی مولڈ (Mango - Sooty Mould)',
    "Orange___Haunglongbing_(Citrus_greening)": 'کینو - سٹرس گریننگ (Orange - Citrus Greening)',
    "Sugarcane___Banded_Chlorosis": 'گنا - بینڈڈ کلوروسس (Sugarcane - Banded Chlorosis)',
    "Sugarcane___Brown_Rust": 'گنا - براؤن رسٹ (Sugarcane - Brown Rust)',
    "Sugarcane___Brown_Spot": 'گنا - براؤن سپاٹ (Sugarcane - Brown Spot)',
    "Sugarcane___Grassy_Shoot": 'گنا - گراسی شوٹ (Sugarcane - Grassy Shoot)',
    "Sugarcane___Healthy": 'گنا - صحت مند (Sugarcane - Healthy)',
    "Sugarcane___Pokkah_Boeng": 'گنا - پوکہ بوئنگ (Sugarcane - Pokkah Boeng)',
    "Sugarcane___Sett_Rot": 'گنا - سیٹ روٹ (Sugarcane - Sett Rot)',
    "Sugarcane___Smut": 'گنا - سمٹ (Sugarcane - Smut)',
    "Sugarcane___Viral_Disease": 'گنا - وائرل بیماری (Sugarcane - Viral Disease)',
    "Sugarcane___Yellow_Leaf": 'گنا - یلو لیف (Sugarcane - Yellow Leaf)',
    "Guava___Anthracnose": 'امرود - اینتھراکنوز (Guava - Anthracnose)',
    "Guava___Canker": 'امرود - کینکر (Guava - Canker)',
    "Guava___Dot": 'امرود - ڈاٹ (Guava - Dot)',
    "Guava___Rust": 'امرود - رسٹ (Guava - Rust)',
    "Guava___healthy": 'امرود - صحت مند (Guava - Healthy)',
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


    "Banana___Sigatoka": '바나나 - 시가토카병 (Banana - Sigatoka)',
    "Banana___Xanthomonas": '바나나 - 세균성 시들음병 (Banana - Xanthomonas Wilt)',
    "Banana___healthy": '바나나 - 건강함 (Banana - Healthy)',
    "Mango___Anthracnose": '망고 - 탄저병 (Mango - Anthracnose)',
    "Mango___Bacterial_Canker": '망고 - 세균성 궤양병 (Mango - Bacterial Canker)',
    "Mango___Cutting_Weevil": '망고 - 절단 바구미 (Mango - Cutting Weevil)',
    "Mango___Die_Back": '망고 - 고사병 (Mango - Die Back)',
    "Mango___Gall_Midge": '망고 - 혹파리 (Mango - Gall Midge)',
    "Mango___Healthy": '망고 - 건강함 (Mango - Healthy)',
    "Mango___Powdery_Mildew": '망고 - 흰가루병 (Mango - Powdery Mildew)',
    "Mango___Sooty_Mould": '망고 - 그을음병 (Mango - Sooty Mould)',
    "Orange___Haunglongbing_(Citrus_greening)": '오렌지 - 감귤 녹화병 (Orange - Citrus Greening)',
    "Sugarcane___Banded_Chlorosis": '사탕수수 - 띠무늬 황화 (Sugarcane - Banded Chlorosis)',
    "Sugarcane___Brown_Rust": '사탕수수 - 갈색 녹병 (Sugarcane - Brown Rust)',
    "Sugarcane___Brown_Spot": '사탕수수 - 갈색 반점병 (Sugarcane - Brown Spot)',
    "Sugarcane___Grassy_Shoot": '사탕수수 - 풀잎 증상 (Sugarcane - Grassy Shoot)',
    "Sugarcane___Healthy": '사탕수수 - 건강함 (Sugarcane - Healthy)',
    "Sugarcane___Pokkah_Boeng": '사탕수수 - 포카보엥병 (Sugarcane - Pokkah Boeng)',
    "Sugarcane___Sett_Rot": '사탕수수 - 종묘 부패병 (Sugarcane - Sett Rot)',
    "Sugarcane___Smut": '사탕수수 - 깜부기병 (Sugarcane - Smut)',
    "Sugarcane___Viral_Disease": '사탕수수 - 바이러스병 (Sugarcane - Viral Disease)',
    "Sugarcane___Yellow_Leaf": '사탕수수 - 황화엽병 (Sugarcane - Yellow Leaf)',
    "Guava___Anthracnose": '구아바 - 탄저병 (Guava - Anthracnose)',
    "Guava___Canker": '구아바 - 궤양병 (Guava - Canker)',
    "Guava___Dot": '구아바 - 점무늬병 (Guava - Dot)',
    "Guava___Rust": '구아바 - 녹병 (Guava - Rust)',
    "Guava___healthy": '구아바 - 건강함 (Guava - Healthy)',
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


    "Banana___Sigatoka": '香蕉 - 叶斑病 (Banana - Sigatoka)',
    "Banana___Xanthomonas": '香蕉 - 细菌性枯萎病 (Banana - Xanthomonas Wilt)',
    "Banana___healthy": '香蕉 - 健康 (Banana - Healthy)',
    "Mango___Anthracnose": '芒果 - 炭疽病 (Mango - Anthracnose)',
    "Mango___Bacterial_Canker": '芒果 - 细菌性溃疡病 (Mango - Bacterial Canker)',
    "Mango___Cutting_Weevil": '芒果 - 切叶象甲 (Mango - Cutting Weevil)',
    "Mango___Die_Back": '芒果 - 枯梢病 (Mango - Die Back)',
    "Mango___Gall_Midge": '芒果 - 瘿蚊 (Mango - Gall Midge)',
    "Mango___Healthy": '芒果 - 健康 (Mango - Healthy)',
    "Mango___Powdery_Mildew": '芒果 - 白粉病 (Mango - Powdery Mildew)',
    "Mango___Sooty_Mould": '芒果 - 煤污病 (Mango - Sooty Mould)',
    "Orange___Haunglongbing_(Citrus_greening)": '橙子 - 柑橘黄龙病 (Orange - Citrus Greening)',
    "Sugarcane___Banded_Chlorosis": '甘蔗 - 条带失绿症 (Sugarcane - Banded Chlorosis)',
    "Sugarcane___Brown_Rust": '甘蔗 - 褐锈病 (Sugarcane - Brown Rust)',
    "Sugarcane___Brown_Spot": '甘蔗 - 褐斑病 (Sugarcane - Brown Spot)',
    "Sugarcane___Grassy_Shoot": '甘蔗 - 丛生苗病 (Sugarcane - Grassy Shoot)',
    "Sugarcane___Healthy": '甘蔗 - 健康 (Sugarcane - Healthy)',
    "Sugarcane___Pokkah_Boeng": '甘蔗 - 梢腐病 (Sugarcane - Pokkah Boeng)',
    "Sugarcane___Sett_Rot": '甘蔗 - 种茎腐烂病 (Sugarcane - Sett Rot)',
    "Sugarcane___Smut": '甘蔗 - 黑穗病 (Sugarcane - Smut)',
    "Sugarcane___Viral_Disease": '甘蔗 - 病毒病 (Sugarcane - Viral Disease)',
    "Sugarcane___Yellow_Leaf": '甘蔗 - 黄叶病 (Sugarcane - Yellow Leaf)',
    "Guava___Anthracnose": '番石榴 - 炭疽病',
    "Guava___Canker": '番石榴 - 溃疡病',
    "Guava___Dot": '番石榴 - 斑点病',
    "Guava___Rust": '番石榴 - 锈病',
    "Guava___healthy": '番石榴 - 健康',
    },
    "hi": {
        "Tomato___Bacterial_spot": "टमाटर - जीवाणु धब्बा (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "टमाटर - अगेती झुलसा (Tomato - Early Blight)",
        "Tomato___Late_blight": "टमाटर - पछेती झुलसा (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "टमाटर - पत्ती फफूँद (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "टमाटर - सेप्टोरिया पत्ती धब्बा (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "टमाटर - स्वस्थ (Tomato - Healthy)",
        "Potato___Early_blight": "आलू - अगेती झुलसा (Potato - Early Blight)",
        "Potato___Late_blight": "आलू - पछेती झुलसा (Potato - Late Blight)",
        "Potato___healthy": "आलू - स्वस्थ (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "मक्का - सामान्य रतुआ (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "मक्का - उत्तरी पत्ती झुलसा (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "मक्का - स्वस्थ (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "मिर्च - जीवाणु धब्बा (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "मिर्च - स्वस्थ (Pepper - Healthy)",
        "Wheat___Leaf_rust": "गेहूँ - पत्ती रतुआ (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "गेहूँ - पीला रतुआ (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "गेहूँ - चूर्णी फफूँद (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "गेहूँ - सेप्टोरिया पत्ती धब्बा (Wheat - Septoria Leaf Blotch)",
        "Wheat___healthy": "गेहूँ - स्वस्थ (Wheat - Healthy)",

        "Rice___Bacterial_blight": "चावल - जीवाणु पत्ती झुलसा (Rice - Bacterial Leaf Blight)",
        "Rice___Brown_spot": "चावल - भूरा धब्बा (Rice - Brown Spot)",
        "Rice___Leaf_blast": "चावल - पत्ती झुलसा (Rice - Leaf Blast)",
        "Rice___healthy": "चावल - स्वस्थ (Rice - Healthy)",

        "Cotton___Leaf_curl": "कपास - पत्ती मरोड़ विषाणु (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "कपास - स्वस्थ (Cotton - Healthy)",


    "Banana___Sigatoka": 'केला - सिगाटोका (Banana - Sigatoka)',
    "Banana___Xanthomonas": 'केला - ज़ैंथोमोनास मुरझान (Banana - Xanthomonas Wilt)',
    "Banana___healthy": 'केला - स्वस्थ (Banana - Healthy)',
    "Mango___Anthracnose": 'आम - एन्थ्रेक्नोज (Mango - Anthracnose)',
    "Mango___Bacterial_Canker": 'आम - जीवाणु कैंकर (Mango - Bacterial Canker)',
    "Mango___Cutting_Weevil": 'आम - कर्तन घुन (Mango - Cutting Weevil)',
    "Mango___Die_Back": 'आम - डाई बैक (Mango - Die Back)',
    "Mango___Gall_Midge": 'आम - गॉल मिज (Mango - Gall Midge)',
    "Mango___Healthy": 'आम - स्वस्थ (Mango - Healthy)',
    "Mango___Powdery_Mildew": 'आम - चूर्णी फफूँद (Mango - Powdery Mildew)',
    "Mango___Sooty_Mould": 'आम - कालिख फफूँद (Mango - Sooty Mould)',
    "Orange___Haunglongbing_(Citrus_greening)": 'संतरा - सिट्रस ग्रीनिंग (Orange - Citrus Greening)',
    "Sugarcane___Banded_Chlorosis": 'गन्ना - धारीदार हरिमाहीनता (Sugarcane - Banded Chlorosis)',
    "Sugarcane___Brown_Rust": 'गन्ना - भूरा रतुआ (Sugarcane - Brown Rust)',
    "Sugarcane___Brown_Spot": 'गन्ना - भूरा धब्बा (Sugarcane - Brown Spot)',
    "Sugarcane___Grassy_Shoot": 'गन्ना - घासीय प्ररोह (Sugarcane - Grassy Shoot)',
    "Sugarcane___Healthy": 'गन्ना - स्वस्थ (Sugarcane - Healthy)',
    "Sugarcane___Pokkah_Boeng": 'गन्ना - पोक्का बोएंग (Sugarcane - Pokkah Boeng)',
    "Sugarcane___Sett_Rot": 'गन्ना - सेट सड़न (Sugarcane - Sett Rot)',
    "Sugarcane___Smut": 'गन्ना - कंडुआ (Sugarcane - Smut)',
    "Sugarcane___Viral_Disease": 'गन्ना - विषाणु रोग (Sugarcane - Viral Disease)',
    "Sugarcane___Yellow_Leaf": 'गन्ना - पीला पत्ता (Sugarcane - Yellow Leaf)',
    "Guava___Anthracnose": 'अमरूद - एन्थ्रेक्नोज (Guava - Anthracnose)',
    "Guava___Canker": 'अमरूद - कैंकर (Guava - Canker)',
    "Guava___Dot": 'अमरूद - धब्बा (Guava - Dot)',
    "Guava___Rust": 'अमरूद - रतुआ (Guava - Rust)',
    "Guava___healthy": 'अमरूद - स्वस्थ (Guava - Healthy)',
    },
    "bn": {
        "Tomato___Bacterial_spot": "টমেটো - ব্যাকটেরিয়াজনিত দাগ (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "টমেটো - আগাম ঝলসা (Tomato - Early Blight)",
        "Tomato___Late_blight": "টমেটো - নাবি ঝলসা (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "টমেটো - পাতার ছত্রাক (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "টমেটো - সেপ্টোরিয়া পাতার দাগ (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "টমেটো - সুস্থ (Tomato - Healthy)",
        "Potato___Early_blight": "আলু - আগাম ঝলসা (Potato - Early Blight)",
        "Potato___Late_blight": "আলু - নাবি ঝলসা (Potato - Late Blight)",
        "Potato___healthy": "আলু - সুস্থ (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "ভুট্টা - সাধারণ মরিচা (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "ভুট্টা - উত্তর পাতা ঝলসা (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "ভুট্টা - সুস্থ (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "ক্যাপসিকাম - ব্যাকটেরিয়াজনিত দাগ (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "ক্যাপসিকাম - সুস্থ (Pepper - Healthy)",
        "Wheat___Leaf_rust": "গম - পাতার মরিচা (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "গম - হলুদ মরিচা (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "গম - গুঁড়ো ছত্রাক (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "গম - সেপ্টোরিয়া (Wheat - Septoria)",
        "Wheat___healthy": "গম - সুস্থ (Wheat - Healthy)",
        "Rice___Bacterial_blight": "ধান - ব্যাকটেরিয়াজনিত ঝলসা (Rice - Bacterial Blight)",
        "Rice___Brown_spot": "ধান - বাদামি দাগ (Rice - Brown Spot)",
        "Rice___Leaf_blast": "ধান - পাতা ব্লাস্ট (Rice - Leaf Blast)",
        "Rice___healthy": "ধান - সুস্থ (Rice - Healthy)",
        "Cotton___Leaf_curl": "তুলা - পাতা কুঁকড়ানো ভাইরাস (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "তুলা - সুস্থ (Cotton - Healthy)",
        "Banana___Sigatoka": "কলা - সিগাটোকা (Banana - Sigatoka)",
        "Banana___Xanthomonas": "কলা - জ্যান্থোমোনাস ঢলে যাওয়া (Banana - Xanthomonas Wilt)",
        "Banana___healthy": "কলা - সুস্থ (Banana - Healthy)",
        "Mango___Anthracnose": "আম - অ্যানথ্রাকনোজ (Mango - Anthracnose)",
        "Mango___Bacterial_Canker": "আম - ব্যাকটেরিয়াজনিত ক্যাংকার (Mango - Bacterial Canker)",
        "Mango___Cutting_Weevil": "আম - কাটিং উইভিল (Mango - Cutting Weevil)",
        "Mango___Die_Back": "আম - ডাই ব্যাক (Mango - Die Back)",
        "Mango___Gall_Midge": "আম - গল মিজ (Mango - Gall Midge)",
        "Mango___Healthy": "আম - সুস্থ (Mango - Healthy)",
        "Mango___Powdery_Mildew": "আম - গুঁড়ো ছত্রাক (Mango - Powdery Mildew)",
        "Mango___Sooty_Mould": "আম - সুটি মোল্ড (Mango - Sooty Mould)",
        "Orange___Haunglongbing_(Citrus_greening)": "কমলা - সাইট্রাস গ্রিনিং (Orange - Citrus Greening (Huanglongbing))",
        "Sugarcane___Banded_Chlorosis": "আখ - ডোরাকাটা ক্লোরোসিস (Sugarcane - Banded Chlorosis)",
        "Sugarcane___Brown_Rust": "আখ - বাদামি মরিচা (Sugarcane - Brown Rust)",
        "Sugarcane___Brown_Spot": "আখ - বাদামি দাগ (Sugarcane - Brown Spot)",
        "Sugarcane___Grassy_Shoot": "আখ - ঘাসের মতো কুঁড়ি (Sugarcane - Grassy Shoot)",
        "Sugarcane___Healthy": "আখ - সুস্থ (Sugarcane - Healthy)",
        "Sugarcane___Pokkah_Boeng": "আখ - পোক্কা বোয়েং (Sugarcane - Pokkah Boeng)",
        "Sugarcane___Sett_Rot": "আখ - চারা পচা (Sugarcane - Sett Rot)",
        "Sugarcane___Smut": "আখ - স্মাট (Sugarcane - Smut)",
        "Sugarcane___Viral_Disease": "আখ - ভাইরাল রোগ (Sugarcane - Viral Disease)",
        "Sugarcane___Yellow_Leaf": "আখ - হলুদ পাতা (Sugarcane - Yellow Leaf)",
        "Guava___Anthracnose": "পেয়ারা - অ্যানথ্রাকনোজ (Guava - Anthracnose)",
        "Guava___Canker": "পেয়ারা - ক্যাংকার (Guava - Canker)",
        "Guava___Dot": "পেয়ারা - দাগ (Guava - Dot)",
        "Guava___Rust": "পেয়ারা - মরিচা (Guava - Rust)",
        "Guava___healthy": "পেয়ারা - সুস্থ (Guava - Healthy)",
    },
    "es": {
        "Tomato___Bacterial_spot": "Tomate - Mancha bacteriana (Tomato - Bacterial Spot)",
        "Tomato___Early_blight": "Tomate - Tizón temprano (Tomato - Early Blight)",
        "Tomato___Late_blight": "Tomate - Tizón tardío (Tomato - Late Blight)",
        "Tomato___Leaf_Mold": "Tomate - Moho de la hoja (Tomato - Leaf Mold)",
        "Tomato___Septoria_leaf_spot": "Tomate - Mancha foliar por Septoria (Tomato - Septoria Leaf Spot)",
        "Tomato___healthy": "Tomate - Sana (Tomato - Healthy)",
        "Potato___Early_blight": "Papa - Tizón temprano (Potato - Early Blight)",
        "Potato___Late_blight": "Papa - Tizón tardío (Potato - Late Blight)",
        "Potato___healthy": "Papa - Sana (Potato - Healthy)",
        "Corn_(maize)___Common_rust_": "Maíz - Roya común (Corn (Maize) - Common Rust)",
        "Corn_(maize)___Northern_Leaf_Blight": "Maíz - Tizón foliar del norte (Corn (Maize) - Northern Leaf Blight)",
        "Corn_(maize)___healthy": "Maíz - Sano (Corn (Maize) - Healthy)",
        "Pepper,_bell___Bacterial_spot": "Pimiento - Mancha bacteriana (Pepper - Bacterial Spot)",
        "Pepper,_bell___healthy": "Pimiento - Sano (Pepper - Healthy)",
        "Wheat___Leaf_rust": "Trigo - Roya de la hoja (Wheat - Leaf Rust)",
        "Wheat___Yellow_rust": "Trigo - Roya amarilla (Wheat - Yellow Rust)",
        "Wheat___Powdery_mildew": "Trigo - Mildiu polvoriento (Wheat - Powdery Mildew)",
        "Wheat___Septoria": "Trigo - Septoria (Wheat - Septoria)",
        "Wheat___healthy": "Trigo - Sano (Wheat - Healthy)",
        "Rice___Bacterial_blight": "Arroz - Tizón bacteriano (Rice - Bacterial Blight)",
        "Rice___Brown_spot": "Arroz - Mancha marrón (Rice - Brown Spot)",
        "Rice___Leaf_blast": "Arroz - Añublo de la hoja (Rice - Leaf Blast)",
        "Rice___healthy": "Arroz - Sano (Rice - Healthy)",
        "Cotton___Leaf_curl": "Algodón - Virus del rizado de la hoja (Cotton - Leaf Curl Virus)",
        "Cotton___healthy": "Algodón - Sano (Cotton - Healthy)",
        "Banana___Sigatoka": "Plátano - Sigatoka (Banana - Sigatoka)",
        "Banana___Xanthomonas": "Plátano - Marchitez por Xanthomonas (Banana - Xanthomonas Wilt)",
        "Banana___healthy": "Plátano - Sano (Banana - Healthy)",
        "Mango___Anthracnose": "Mango - Antracnosis (Mango - Anthracnose)",
        "Mango___Bacterial_Canker": "Mango - Cancro bacteriano (Mango - Bacterial Canker)",
        "Mango___Cutting_Weevil": "Mango - Gorgojo cortador (Mango - Cutting Weevil)",
        "Mango___Die_Back": "Mango - Muerte regresiva (Mango - Die Back)",
        "Mango___Gall_Midge": "Mango - Mosca de las agallas (Mango - Gall Midge)",
        "Mango___Healthy": "Mango - Sano (Mango - Healthy)",
        "Mango___Powdery_Mildew": "Mango - Mildiu polvoriento (Mango - Powdery Mildew)",
        "Mango___Sooty_Mould": "Mango - Fumagina (Mango - Sooty Mould)",
        "Orange___Haunglongbing_(Citrus_greening)": "Naranja - Enverdecimiento de los cítricos (Orange - Citrus Greening (Huanglongbing))",
        "Sugarcane___Banded_Chlorosis": "Caña de azúcar - Clorosis bandeada (Sugarcane - Banded Chlorosis)",
        "Sugarcane___Brown_Rust": "Caña de azúcar - Roya marrón (Sugarcane - Brown Rust)",
        "Sugarcane___Brown_Spot": "Caña de azúcar - Mancha marrón (Sugarcane - Brown Spot)",
        "Sugarcane___Grassy_Shoot": "Caña de azúcar - Brote herbáceo (Sugarcane - Grassy Shoot)",
        "Sugarcane___Healthy": "Caña de azúcar - Sana (Sugarcane - Healthy)",
        "Sugarcane___Pokkah_Boeng": "Caña de azúcar - Pokkah boeng (Sugarcane - Pokkah Boeng)",
        "Sugarcane___Sett_Rot": "Caña de azúcar - Pudrición del esqueje (Sugarcane - Sett Rot)",
        "Sugarcane___Smut": "Caña de azúcar - Carbón (Sugarcane - Smut)",
        "Sugarcane___Viral_Disease": "Caña de azúcar - Enfermedad viral (Sugarcane - Viral Disease)",
        "Sugarcane___Yellow_Leaf": "Caña de azúcar - Hoja amarilla (Sugarcane - Yellow Leaf)",
        "Guava___Anthracnose": "Guayaba - Antracnosis (Guava - Anthracnose)",
        "Guava___Canker": "Guayaba - Cancro (Guava - Canker)",
        "Guava___Dot": "Guayaba - Mancha (Guava - Dot)",
        "Guava___Rust": "Guayaba - Roya (Guava - Rust)",
        "Guava___healthy": "Guayaba - Sana (Guava - Healthy)",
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
            "اپنے زراعت دفتر سے پوچھیں۔"
        ),
        "Cotton___healthy": (
            "آپ کی کپاس کا پتا صحت مند لگتا ہے۔ اچھی طرح پانی دیں، دھوپ دیں، اور "
            "ہر ہفتے پتے چیک کریں۔"
        ),


    "Banana___Sigatoka": (
        "سگا ٹوکا لیف سپاٹ ہے (ایک فنگس)۔ پیلی لکیریں سرمئی مرکز والے بھورے دھبوں میں "
        "بدل جاتی ہیں۔ بہت بیمار پتے ہٹا دیں۔ پودوں کے درمیان ہوا آنے دیں۔ اگر زراعت "
        "دفتر مشورہ دے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Banana___Xanthomonas": (
        "زینتھوموناس ولٹ ہے (ایک بیکٹیریل بیماری) — بہت خطرناک۔ پتے پیلے ہو کر مرجھا "
        "جاتے ہیں اور پودا مر سکتا ہے۔ بیمار پودے فوراً نکال کر تلف کر دیں۔ اوزار صاف "
        "کیے بغیر پودوں کے درمیان مشترک نہ کریں۔ آج ہی زراعت دفتر سے پوچھیں۔"
    ),
    "Banana___healthy": (
        "آپ کے کیلے کا پتا صحت مند لگتا ہے۔ اسے اچھی طرح پانی دیں، دھوپ دیں، اور ہر "
        "ہفتے پتے چیک کریں۔"
    ),
    "Mango___Anthracnose": (
        "اینتھراکنوز ہے (ایک فنگس)۔ پتوں، پھولوں اور پھل پر کالے دھبے پڑتے ہیں۔ بیمار "
        "پتے اور گرے ہوئے پھل ہٹا دیں۔ درخت کو ہوا اور دھوپ دیں۔ اگر زراعت دفتر مشورہ "
        "دے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Mango___Bacterial_Canker": (
        "بیکٹیریل کینکر ہے۔ پتوں، ٹہنیوں اور پھل پر گہرے پانی والے دھبے اور دراڑیں "
        "پڑتی ہیں۔ بیمار ٹہنیاں کاٹ کر تلف کر دیں۔ گیلے درختوں پر کام نہ کریں۔ اگر "
        "زراعت دفتر مشورہ دے تو تانبے کا سپرے مدد کر سکتا ہے۔"
    ),
    "Mango___Cutting_Weevil": (
        "کٹنگ ویول ہے (ایک کیڑا)۔ یہ چھوٹے پتے اور کونپلیں کاٹتا ہے۔ گرے ہوئے پتے اور "
        "کٹی ہوئی کونپلیں جمع کر کے تلف کر دیں۔ باغ صاف رکھیں۔ صحیح سپرے کے لیے زراعت "
        "دفتر سے پوچھیں۔"
    ),
    "Mango___Die_Back": (
        "ڈائی بیک ہے (ایک فنگس)۔ ٹہنیوں کے سرے اوپر سے نیچے سوکھ کر مر جاتے ہیں۔ "
        "سوکھی ٹہنیاں بیمار حصے سے کافی نیچے سے کاٹ کر تلف کر دیں۔ درخت کو پانی اور "
        "خوراک دے کر صحت مند رکھیں۔ ضرورت پڑے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Mango___Gall_Midge": (
        "گال مڈج ہے (ایک چھوٹی مکھی)۔ پتوں اور پھولوں پر چھوٹے ابھار (گال) بنتے ہیں۔ "
        "گال والے پتے ہٹا کر تلف کر دیں۔ باغ صاف رکھیں۔ صحیح سپرے کے لیے زراعت دفتر "
        "سے پوچھیں۔"
    ),
    "Mango___Healthy": (
        "آپ کے آم کا پتا صحت مند لگتا ہے۔ درخت کو اچھی طرح پانی دیں، دھوپ دیں، اور ہر "
        "ہفتے پتے چیک کریں۔"
    ),
    "Mango___Powdery_Mildew": (
        "پاؤڈری ملڈیو ہے (ایک فنگس)۔ پتوں اور پھولوں پر سفید پاؤڈر جیسے دھبے۔ پھول گر "
        "سکتے ہیں اور پھل نہیں لگتا۔ درخت کو ہوا اور دھوپ دیں۔ اگر زراعت دفتر مشورہ "
        "دے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Mango___Sooty_Mould": (
        "سوٹی مولڈ ہے (ایک کالا فنگس جو کیڑوں کے رس پر اگتا ہے)۔ پتوں پر کالی تہہ جم "
        "جاتی ہے۔ پہلے رس چوسنے والے کیڑوں کو کنٹرول کریں، پھر پتے دھوئیں۔ زراعت دفتر "
        "سے پوچھیں۔"
    ),
    "Orange___Haunglongbing_(Citrus_greening)": (
        "سٹرس گریننگ (ہوانگ لونگ بنگ) ایک سنگین بیکٹیریل بیماری ہے جو ایک چھوٹے کیڑے "
        "(سائلا) سے پھیلتی ہے۔ پتے دھبوں میں پیلے ہو جاتے ہیں اور پھل چھوٹا اور کڑوا "
        "رہتا ہے۔ اس کا کوئی علاج نہیں ہے۔ بہت بیمار درخت نکال دیں تاکہ یہ نہ پھیلے، "
        "کیڑے کو کنٹرول کریں، اور صرف صحت مند نرسری پودے لگائیں۔ زراعت دفتر سے "
        "پوچھیں۔"
    ),
    "Sugarcane___Banded_Chlorosis": (
        "بینڈڈ کلوروسس ہے۔ پتوں پر ہلکی پیلی پٹیاں بنتی ہیں۔ یہ اکثر موسم کی سختی یا "
        "خوراک کی کمی سے ہوتا ہے، انفیکشن سے نہیں۔ متوازن کھاد اور پانی دیں۔ اگر "
        "پھیلے تو زراعت دفتر سے پوچھیں۔"
    ),
    "Sugarcane___Brown_Rust": (
        "براؤن رسٹ ہے (ایک فنگس)۔ پتوں پر چھوٹے نارنجی بھورے دھبے۔ یہ گرم، گیلے موسم "
        "میں پھیلتا ہے۔ بہت بیمار پتے ہٹا دیں۔ اگر زراعت دفتر مشورہ دے تو فنگس کش "
        "سپرے مدد کر سکتا ہے۔ اگلے موسم میں مزاحمتی قسم استعمال کریں۔"
    ),
    "Sugarcane___Brown_Spot": (
        "براؤن سپاٹ ہے (ایک فنگس)۔ پتوں پر چھوٹے بھورے گول دھبے۔ بہت بیمار پتے ہٹا "
        "دیں۔ صحت مند بیج استعمال کریں اور ہر سال اسی کھیت میں گنا نہ لگائیں۔ اگر "
        "زراعت دفتر مشورہ دے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Sugarcane___Grassy_Shoot": (
        "گراسی شوٹ بیماری ہے۔ عام گنے کی بجائے بہت سی پتلی، گھاس جیسی کونپلیں نکلتی "
        "ہیں۔ اس کا کوئی سپرے علاج نہیں ہے۔ بیمار پودے فوراً نکال کر تلف کر دیں اور "
        "صحت مند بیج استعمال کریں۔ زراعت دفتر سے پوچھیں۔"
    ),
    "Sugarcane___Healthy": (
        "آپ کے گنے کا پتا صحت مند لگتا ہے۔ اسے اچھی طرح پانی دیں، دھوپ دیں، اور ہر "
        "ہفتے پتے چیک کریں۔"
    ),
    "Sugarcane___Pokkah_Boeng": (
        "پوکہ بوئنگ ہے (ایک فنگس)۔ چھوٹے پتے مڑ جاتے ہیں اور گنے کا اوپر والا حصہ سڑ "
        "سکتا ہے۔ بیمار اوپر والے حصے ہٹا دیں۔ نائٹروجن کھاد زیادہ نہ دیں۔ اگر زراعت "
        "دفتر مشورہ دے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Sugarcane___Sett_Rot": (
        "سیٹ روٹ ہے (ایک فنگس)۔ لگایا ہوا گنے کا ٹکڑا سڑ جاتا ہے اور نہیں اگتا۔ صحت "
        "مند بیج استعمال کریں اور زراعت دفتر کے مشورے سے لگانے سے پہلے اس کا علاج "
        "کریں۔ پانی بھرے کھیت میں نہ لگائیں۔"
    ),
    "Sugarcane___Smut": (
        "سمٹ ہے (ایک فنگس)۔ گنے کے اوپر سے ایک لمبی کالی چابک نکلتی ہے۔ چابک فوراً "
        "کاٹ کر تلف کر دیں — کالی دھول پھیلنے نہ دیں۔ صحت مند بیج اور مزاحمتی قسم "
        "استعمال کریں۔ زراعت دفتر سے پوچھیں۔"
    ),
    "Sugarcane___Viral_Disease": (
        "وائرل بیماری ہے (موزیک قسم)۔ پتوں پر پیلے سبز موزیک نمونے اور رکی ہوئی "
        "بڑھوتری۔ اس کا کوئی سپرے علاج نہیں ہے۔ بیمار پودے ہٹا دیں اور صحت مند، "
        "بیماری سے پاک بیج استعمال کریں۔ رس چوسنے والے کیڑوں کو کنٹرول کریں۔ زراعت "
        "دفتر سے پوچھیں۔"
    ),
    "Sugarcane___Yellow_Leaf": (
        "یلو لیف بیماری ہے۔ پتے سرے سے پیلے ہو جاتے ہیں، پہلے پرانے پتے۔ یہ اکثر "
        "وائرس اور چست (ایفڈ) سے جڑی ہوتی ہے۔ بہت بیمار پودے ہٹا دیں اور چست کو "
        "کنٹرول کریں۔ زراعت دفتر سے پوچھیں۔"
    ),
    "Guava___Anthracnose": (
        "اینتھراکنوز ہے (ایک فنگس)۔ پتوں اور پھل پر کالے دھبے پڑتے ہیں۔ بیمار پتے اور گرے ہوئے پھل ہٹا دیں۔ درخت کو ہوا اور دھوپ دیں۔ اگر زراعت دفتر مشورہ دے تو فنگس کش سپرے مدد کر سکتا ہے۔"
    ),
    "Guava___Canker": (
        "کینکر ہے۔ پتوں پر بھورے ابھرے ہوئے کھردرے دھبے ہوتے ہیں۔ بیمار پتے ہٹا دیں۔ درخت کو ہوا اور دھوپ دیں۔ اگر زراعت دفتر مشورہ دے تو کاپر سپرے مدد کر سکتا ہے۔"
    ),
    "Guava___Dot": (
        "پتوں پر دھبے ہیں۔ پتوں پر چھوٹے گول سبز سرمئی دھبے ہوتے ہیں۔ یہ عام طور پر ہلکی بیماری ہے۔ بیمار پتے ہٹا دیں، درخت کو ہوا اور دھوپ دیں، اور پانی کا نکاس بہتر کریں تاکہ پتے جلدی خشک ہوں۔"
    ),
    "Guava___Rust": (
        "رسٹ ہے۔ پتوں پر نارنجی سرخ دھبے ہوتے ہیں۔ صحت مند درخت پر یہ عام طور پر ہلکی ہوتی ہے۔ بیمار پتے ہٹا دیں، درخت کو ہوا اور دھوپ دیں، اور پتوں کو گیلا نہ رہنے دیں۔"
    ),
    "Guava___healthy": (
        "آپ کا امرود کا پتا صحت مند لگتا ہے۔ مٹی کو پانی دیں، دھوپ دیں، اور ہر ہفتے پتے چیک کریں۔"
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
            "제거하세요. 흰파리를 방제하고 다음에는 저항성 종자를 사용하세요. 농업 사무소에 문의하세요."
        ),
        "Cotton___healthy": (
            "목화 잎이 건강해 보입니다. 물을 충분히 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
        ),


    "Banana___Sigatoka": (
        "시가토카 잎반점병(곰팡이)입니다. 노란 줄무늬가 회색 중심의 갈색 반점으로 변합니다. 심하게 병든 잎을 제거하고 통풍이 잘 되게 하세요. "
        "농업 사무소에서 권하면 살균제를 뿌릴 수 있습니다."
    ),
    "Banana___Xanthomonas": (
        "세균성 시들음병 — 매우 심각합니다. 잎이 누렇게 변하고 시들며 식물이 죽을 수 있습니다. 병든 식물을 즉시 뽑아 없애세요. 소독하지 "
        "않은 도구를 식물 간에 함께 사용하지 마세요. 오늘 농업 사무소에 문의하세요."
    ),
    "Banana___healthy": (
        "바나나 잎이 건강해 보입니다. 물을 잘 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
    ),
    "Mango___Anthracnose": (
        "탄저병(곰팡이)입니다. 잎, 꽃, 열매에 검은 반점이 생깁니다. 병든 잎과 떨어진 열매를 제거하고 통풍이 잘 되게 하세요. 농업 "
        "사무소에서 권하면 살균제를 뿌릴 수 있습니다."
    ),
    "Mango___Bacterial_Canker": (
        "세균성 궤양병입니다. 잎, 줄기, 열매에 어두운 물집과 갈라짐이 생깁니다. 병든 가지를 잘라 없애고 젖은 나무는 만지지 마세요. 농업 "
        "사무소에서 권하면 구리 살포제를 사용할 수 있습니다."
    ),
    "Mango___Cutting_Weevil": (
        "절단 바구미(곤충)입니다. 어린 잎과 새순을 잘라 먹습니다. 떨어진 잎과 잘린 새순을 모아 없애고 과수원을 깨끗이 하세요. 알맞은 "
        "살포제는 농업 사무소에 문의하세요."
    ),
    "Mango___Die_Back": (
        "고사병(곰팡이)입니다. 가지 끝이 위에서 아래로 말라 죽습니다. 마른 가지를 병든 부분 아래까지 잘라 없애세요. 물과 거름으로 나무를 "
        "건강하게 유지하세요. 필요하면 살균제를 뿌릴 수 있습니다."
    ),
    "Mango___Gall_Midge": (
        "혹파리(작은 파리)입니다. 잎과 꽃에 작은 혹이 생깁니다. 혹이 생긴 잎을 제거하고 없애세요. 과수원을 깨끗이 하세요. 알맞은 살포제는 "
        "농업 사무소에 문의하세요."
    ),
    "Mango___Healthy": (
        "망고 잎이 건강해 보입니다. 물을 잘 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
    ),
    "Mango___Powdery_Mildew": (
        "흰가루병(곰팡이)입니다. 잎과 꽃에 흰 가루 같은 반점이 생깁니다. 꽃이 떨어지고 열매가 맺히지 않을 수 있습니다. 통풍과 햇빛을 "
        "주세요. 농업 사무소에서 권하면 살균제를 뿌릴 수 있습니다."
    ),
    "Mango___Sooty_Mould": (
        "그을음병(검은 곰팡이)입니다. 흡즙 해충의 단물에 생깁니다. 잎에 검은 코팅이 생깁니다. 먼저 해충을 방제하고 잎을 씻으세요. 농업 "
        "사무소에 문의하세요."
    ),
    "Orange___Haunglongbing_(Citrus_greening)": (
        "감귤 녹화병(황룡병)은 작은 벌레(감귤나무이)가 옮기는 심각한 세균병입니다. 잎이 얼룩덜룩 누렇게 변하고 열매가 작고 쓰게 됩니다. "
        "치료제가 없습니다. 심하게 병든 나무를 제거하고 매개충을 방제하며 건강한 묘목만 심으세요. 농업 사무소에 문의하세요."
    ),
    "Sugarcane___Banded_Chlorosis": (
        "띠무늬 황화입니다. 잎에 옅은 노란 띠가 생깁니다. 감염이 아니라 날씨나 양분 문제인 경우가 많습니다. 균형 잡힌 거름과 물을 주세요. "
        "퍼지면 농업 사무소에 문의하세요."
    ),
    "Sugarcane___Brown_Rust": (
        "갈색 녹병(곰팡이)입니다. 잎에 작은 주황빛 갈색 반점이 생깁니다. 따뜻하고 습한 날씨에 퍼집니다. 심하게 병든 잎을 제거하세요. 농업 "
        "사무소에서 권하면 살균제를 뿌릴 수 있습니다. 다음에는 저항성 품종을 사용하세요."
    ),
    "Sugarcane___Brown_Spot": (
        "갈색 반점병(곰팡이)입니다. 잎에 작은 갈색 둥근 반점이 생깁니다. 심하게 병든 잎을 제거하세요. 건강한 종묘를 사용하고 매년 같은 밭에 "
        "심지 마세요. 농업 사무소에서 권하면 살균제를 뿌릴 수 있습니다."
    ),
    "Sugarcane___Grassy_Shoot": (
        "풀잎 증상입니다. 정상적인 줄기 대신 가늘고 풀 같은 싹이 많이 자랍니다. 살포제로는 치료할 수 없습니다. 병든 식물을 뽑아 없애고 "
        "건강한 종묘를 사용하세요. 농업 사무소에 문의하세요."
    ),
    "Sugarcane___Healthy": (
        "사탕수수 잎이 건강해 보입니다. 물을 잘 주고 햇빛을 쬐어 주며 매주 잎을 확인하세요."
    ),
    "Sugarcane___Pokkah_Boeng": (
        "포카보엥병(곰팡이)입니다. 어린 잎이 뒤틀리고 줄기 윗부분이 썩을 수 있습니다. 병든 윗부분을 제거하세요. 질소 거름을 너무 많이 주지 "
        "마세요. 농업 사무소에서 권하면 살균제를 뿌릴 수 있습니다."
    ),
    "Sugarcane___Sett_Rot": (
        "종묘 부패병(곰팡이)입니다. 심은 종묘가 썩어 싹이 나지 않습니다. 농업 사무소의 지시에 따라 건강한 종묘를 사용하고 심기 전에 "
        "처리하세요. 물이 고인 밭에는 심지 마세요."
    ),
    "Sugarcane___Smut": (
        "깜부기병(곰팡이)입니다. 줄기 위에서 긴 검은 채찍이 자랍니다. 채찍을 즉시 잘라 없애세요. 검은 가루가 퍼지지 않게 하세요. 건강한 "
        "종묘와 저항성 품종을 사용하세요. 농업 사무소에 문의하세요."
    ),
    "Sugarcane___Viral_Disease": (
        "바이러스병(모자이크형)입니다. 잎에 황록색 모자이크 무늬가 생기고 성장이 멈춥니다. 살포제로는 치료할 수 없습니다. 병든 식물을 제거하고 "
        "건강한 종묘를 사용하세요. 흡즙 해충을 방제하세요. 농업 사무소에 문의하세요."
    ),
    "Sugarcane___Yellow_Leaf": (
        "황화엽병입니다. 오래된 잎부터 끝에서부터 누렇게 변합니다. 바이러스나 진딧물과 관련이 있는 경우가 많습니다. 심하게 병든 식물을 제거하고 "
        "진딧물을 방제하세요. 농업 사무소에 문의하세요."
    ),
    "Guava___Anthracnose": (
        "탄저병(곰팡이)입니다. 잎과 열매에 작은 검은 반점이 생깁니다. 병든 잎과 떨어진 열매를 제거하세요. 나무에 바람과 햇빛이 들게 하세요. 농업 사무소가 권하면 살균제 살포가 도움이 될 수 있습니다."
    ),
    "Guava___Canker": (
        "궤양병입니다. 잎에 갈색으로 부풀어 오른 거친 반점이 생깁니다. 병든 잎을 제거하세요. 나무에 바람과 햇빛이 들게 하세요. 농업 사무소가 권하면 구리 살균제가 도움이 될 수 있습니다."
    ),
    "Guava___Dot": (
        "잎에 반점이 있습니다. 잎에 작은 둥근 녹회색 점이 생깁니다. 보통 가벼운 병입니다. 병든 잎을 제거하고, 나무에 바람과 햇빛이 들게 하며, 배수를 좋게 하여 잎이 빨리 마르게 하세요."
    ),
    "Guava___Rust": (
        "녹병입니다. 잎에 주황빛 붉은 반점이 생깁니다. 건강한 나무에서는 보통 가볍습니다. 병든 잎을 제거하고, 나무에 바람과 햇빛이 들게 하며, 잎이 젖은 채로 있지 않게 하세요."
    ),
    "Guava___healthy": (
        "구아바 잎이 건강해 보입니다. 흙에 물을 주고, 햇빛을 받게 하며, 매주 잎을 확인하세요."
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
            "棉花曲叶病毒，由粉虱传播。叶片卷曲变厚，植株长不大。请拔除病株以防止扩散。防治粉虱，下次使用抗病种子。请咨询农业部门。"
        ),
        "Cotton___healthy": (
            "您的棉花叶片看起来很健康。请充分浇水、提供阳光，并每周检查一次叶片。"
        ),


    "Banana___Sigatoka": (
        "叶斑病（真菌）。黄色条纹会变成中心灰色的褐色斑点。请清除严重病叶，保持通风。如果农业部门建议，可以喷洒杀菌剂。"
    ),
    "Banana___Xanthomonas": (
        "细菌性枯萎病——非常严重。叶片变黄萎蔫，植株可能死亡。请立即移除并销毁病株，切勿在未清洁工具的情况下在植株间共用工具。请今天就咨询农业部门。"
    ),
    "Banana___healthy": (
        "您的香蕉叶看起来很健康。请保持浇水和光照，每周检查一次叶片。"
    ),
    "Mango___Anthracnose": (
        "炭疽病（真菌）。叶片、花和果实上出现黑斑。请清除病叶和落果，保持通风。如果农业部门建议，可以喷洒杀菌剂。"
    ),
    "Mango___Bacterial_Canker": (
        "细菌性溃疡病。叶片、枝条和果实上出现深色水渍斑和裂纹。请剪除病枝并销毁，不要在树体潮湿时操作。如果农业部门建议，可以喷洒铜制剂。"
    ),
    "Mango___Cutting_Weevil": (
        "切叶象甲（昆虫）。它会切断幼叶和嫩梢。请收集并销毁落叶和被切的嫩梢，保持果园清洁。合适的喷药请咨询农业部门。"
    ),
    "Mango___Die_Back": (
        "枯梢病（真菌）。枝梢自上而下干枯死亡。请在病部下方剪除干枯枝条并销毁，保持树体水分和养分充足。必要时可喷洒杀菌剂。"
    ),
    "Mango___Gall_Midge": (
        "瘿蚊（一种小蝇）。叶片和花上长出小瘿。请摘除带瘿叶片并销毁，保持果园清洁。合适的喷药请咨询农业部门。"
    ),
    "Mango___Healthy": (
        "您的芒果叶看起来很健康。请保持浇水和光照，每周检查一次叶片。"
    ),
    "Mango___Powdery_Mildew": (
        "白粉病（真菌）。叶片和花上出现白色粉状斑点，花可能脱落、果实无法坐果。请保持通风和光照。如果农业部门建议，可以喷洒杀菌剂。"
    ),
    "Mango___Sooty_Mould": (
        "煤污病（黑色真菌，生长在吸汁害虫的蜜露上）。叶片上出现黑色覆盖物。请先防治吸汁害虫，再清洗叶片。请咨询农业部门。"
    ),
    "Orange___Haunglongbing_(Citrus_greening)": (
        "柑橘黄龙病——由小型昆虫（木虱）传播的严重细菌病害。叶片出现斑驳黄化，果实小而苦。无法治愈。请移除严重病树，防治木虱，只种植健康苗木。请咨询农业部门。"
    ),
    "Sugarcane___Banded_Chlorosis": (
        "条带失绿症。叶片上出现淡黄色条带，通常由气候胁迫或营养问题引起，而非感染。请合理施肥浇水。如果蔓延，请咨询农业部门。"
    ),
    "Sugarcane___Brown_Rust": (
        "褐锈病（真菌）。叶片上出现小的橙褐色斑点，在温暖潮湿的天气蔓延。请清除严重病叶。如果农业部门建议，可以喷洒杀菌剂。下季请使用抗病品种。"
    ),
    "Sugarcane___Brown_Spot": (
        "褐斑病（真菌）。叶片上出现小的褐色圆斑。请清除严重病叶，使用健康种茎，不要每年在同一块地种植。如果农业部门建议，可以喷洒杀菌剂。"
    ),
    "Sugarcane___Grassy_Shoot": (
        "丛生苗病。长出许多细弱的草状嫩梢，而不是正常的蔗茎。喷药无法治愈。请立即移除并销毁病株，使用健康种茎。请咨询农业部门。"
    ),
    "Sugarcane___Healthy": (
        "您的甘蔗叶看起来很健康。请保持浇水和光照，每周检查一次叶片。"
    ),
    "Sugarcane___Pokkah_Boeng": (
        "梢腐病（真菌）。幼叶扭曲，蔗茎顶部可能腐烂。请清除病梢，不要施用过多氮肥。如果农业部门建议，可以喷洒杀菌剂。"
    ),
    "Sugarcane___Sett_Rot": (
        "种茎腐烂病（真菌）。种下的蔗茎腐烂，无法发芽。请使用健康种茎，并按农业部门的建议在种植前处理种茎。不要在积水的田里种植。"
    ),
    "Sugarcane___Smut": (
        "黑穗病（真菌）。蔗茎顶部长出一条长长的黑色鞭状物。请立即剪除并销毁，不要让黑粉扩散。使用健康种茎和抗病品种。请咨询农业部门。"
    ),
    "Sugarcane___Viral_Disease": (
        "病毒病（花叶型）。叶片上出现黄绿色花叶斑纹，生长受阻。喷药无法治愈。请移除病株，使用健康无病种茎，并防治吸汁害虫。请咨询农业部门。"
    ),
    "Sugarcane___Yellow_Leaf": (
        "黄叶病。叶片从叶尖开始变黄，先是老叶。常与病毒和蚜虫有关。请移除严重病株并防治蚜虫。请咨询农业部门。"
    ),
    "Guava___Anthracnose": (
        "炭疽病（一种真菌）。叶片和果实上出现小的黑色斑点。请摘除病叶和落果，让树通风见光。如果当地农业部门建议，喷洒杀菌剂会有帮助。"
    ),
    "Guava___Canker": (
        "溃疡病。叶片上出现凸起的褐色粗糙斑点。请摘除病叶，让树通风见光。如果当地农业部门建议，喷洒铜制剂会有帮助。"
    ),
    "Guava___Dot": (
        "叶斑病。叶片上出现小的圆形灰绿色斑点。通常病情较轻。请摘除病叶，让树通风见光，并改善排水，使叶片尽快干燥。"
    ),
    "Guava___Rust": (
        "锈病。叶片上出现橙红色斑点。在健康树上通常较轻。请摘除病叶，让树通风见光，不要让叶片长时间潮湿。"
    ),
    "Guava___healthy": (
        "您的番石榴叶看起来很健康。请给土壤浇水、晒太阳，并每周检查叶片。"
    ),
    },
    "hi": {
        "Tomato___Bacterial_spot": (
            "जीवाणु धब्बा। बीमार पत्ते हटाकर फेंक दें (खाद में न डालें)। सिर्फ़ "
            "मिट्टी में पानी दें, पत्तों पर कभी नहीं। अगर कृषि कार्यालय सलाह दे तो "
            "ताँबे का छिड़काव मदद कर सकता है।"
        ),
        "Tomato___Early_blight": (
            "अगेती झुलसा (एक फफूँद)। नीचे के बीमार पत्ते हटाएँ। पत्ते सूखे रखें और "
            "पौधों को हवा दें। अगर कृषि कार्यालय सलाह दे तो मैंकोज़ेब जैसा फफूँदनाशक "
            "छिड़काव मदद कर सकता है। अगले मौसम में उसी जगह टमाटर न उगाएँ।"
        ),
        "Tomato___Late_blight": (
            "पछेती झुलसा — बहुत गंभीर। बीमार पौधे तुरंत हटाकर नष्ट कर दें। पत्ते गीले "
            "न रहने दें। जल्दी फफूँदनाशक छिड़कें और आज ही कृषि कार्यालय से पूछें। यह "
            "बीमारी गीले मौसम में तेज़ी से फैलती है।"
        ),
        "Tomato___Leaf_Mold": (
            "पत्ती फफूँद (एक फफूँद)। पौधों को हवा और धूप दें — उन्हें बहुत पास-पास न "
            "लगाएँ। मिट्टी में पानी दें, पत्तों पर नहीं। बीमार पत्ते हटाएँ।"
        ),
        "Tomato___Septoria_leaf_spot": (
            "सेप्टोरिया पत्ती धब्बा (एक फफूँद)। पौधे के नीचे से बीमार पत्ते हटाएँ। "
            "ज़मीन साफ़ रखें और मिट्टी पर सूखी घास (मल्च) डालें। ज़रूरत हो तो "
            "फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Tomato___healthy": (
            "आपके टमाटर का पत्ता स्वस्थ लगता है। मिट्टी में पानी देते रहें, धूप दें, "
            "और हर हफ़्ते पत्ते जाँचें।"
        ),
        "Potato___Early_blight": (
            "अगेती झुलसा (एक फफूँद)। नीचे के बीमार पत्ते हटाएँ। सिर्फ़ मिट्टी में "
            "पानी दें। अगर कृषि कार्यालय सलाह दे तो मैंकोज़ेब फफूँदनाशक छिड़काव मदद "
            "कर सकता है।"
        ),
        "Potato___Late_blight": (
            "पछेती झुलसा — आलू के लिए बहुत गंभीर। बीमार पौधे तुरंत हटाकर नष्ट कर दें। "
            "जल्दी फफूँदनाशक छिड़कें और आज ही कृषि कार्यालय से पूछें। यह बीमारी कुछ "
            "ही दिनों में पूरी फ़सल नष्ट कर सकती है।"
        ),
        "Potato___healthy": (
            "आपके आलू का पत्ता स्वस्थ लगता है। मिट्टी थोड़ी गीली रखें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
        "Corn_(maize)___Common_rust_": (
            "सामान्य रतुआ (एक फफूँद)। मौसम गरम और सूखा होते ही यह अक्सर रुक जाता है। "
            "बहुत बीमार पत्ते हटाएँ। अगले मौसम में रतुआ-रोधी बीज इस्तेमाल करें।"
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "उत्तरी पत्ती झुलसा (एक फफूँद)। बीमार पत्ते हटाएँ। अगले साल उसी खेत में "
            "मक्का न लगाएँ। अगले मौसम में प्रतिरोधी बीज मदद करता है।"
        ),
        "Corn_(maize)___healthy": (
            "आपके मक्के का पत्ता स्वस्थ लगता है। अच्छी तरह पानी दें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
        "Pepper,_bell___Bacterial_spot": (
            "जीवाणु धब्बा। बीमार पत्ते हटाकर फेंक दें (खाद में न डालें)। सिर्फ़ "
            "मिट्टी में पानी दें, पत्तों पर कभी नहीं। अगर कृषि कार्यालय सलाह दे तो "
            "ताँबे का छिड़काव मदद कर सकता है।"
        ),
        "Pepper,_bell___healthy": (
            "आपकी मिर्च का पत्ता स्वस्थ लगता है। मिट्टी में पानी देते रहें, धूप दें, "
            "और हर हफ़्ते पत्ते जाँचें।"
        ),
        "Wheat___Leaf_rust": (
            "पत्ती रतुआ / भूरा रतुआ (एक फफूँद)। पत्तों पर नारंगी-भूरे धब्बे। बहुत "
            "बीमार पत्ते हटाएँ और पत्ते गीले न रहने दें। अगर कृषि कार्यालय सलाह दे तो "
            "फफूँदनाशक छिड़काव मदद कर सकता है। अगले मौसम में रतुआ-रोधी गेहूँ की किस्म "
            "उगाएँ।"
        ),
        "Wheat___Yellow_rust": (
            "पीला रतुआ / धारीदार रतुआ (एक फफूँद) — गंभीर। पत्तों पर पीली धारियों वाले "
            "धब्बे। ठंडे, गीले मौसम में तेज़ी से फैलता है। जल्दी फफूँदनाशक छिड़कें और "
            "आज ही कृषि कार्यालय से पूछें।"
        ),
        "Wheat___Powdery_mildew": (
            "चूर्णी फफूँद (एक फफूँद)। पत्तों पर सफ़ेद चूर्ण जैसे धब्बे। पौधों को हवा "
            "और धूप दें — उन्हें बहुत पास-पास न लगाएँ। बीमार पत्ते हटाएँ। ज़रूरत हो "
            "तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Wheat___Septoria": (
            "सेप्टोरिया पत्ती धब्बा (एक फफूँद)। नीचे के पत्तों पर छोटे काले बिंदुओं "
            "वाले भूरे धब्बे। नीचे के बीमार पत्ते हटाएँ और ज़मीन साफ़ रखें। अगले मौसम "
            "में उसी खेत में गेहूँ न उगाएँ। अगर कृषि कार्यालय सलाह दे तो फफूँदनाशक "
            "छिड़काव मदद कर सकता है।"
        ),
        "Wheat___healthy": (
            "आपके गेहूँ का पत्ता स्वस्थ लगता है। ज़रूरत के हिसाब से पानी दें, धूप "
            "दें, और हर हफ़्ते पत्ते जाँचें।"
        ),
        "Rice___Bacterial_blight": (
            "जीवाणु पत्ती झुलसा। पत्ते सिरे से पीले होकर सूख जाते हैं। बीमार पत्ते "
            "हटाएँ। ज़्यादा नाइट्रोजन खाद न डालें। अगर कृषि कार्यालय सलाह दे तो ताँबे "
            "का छिड़काव मदद कर सकता है। खेत का पानी साफ़ रखें।"
        ),
        "Rice___Brown_spot": (
            "भूरा धब्बा (एक फफूँद)। पत्तों पर छोटे भूरे गोल धब्बे। स्वस्थ बीज और "
            "संतुलित खाद इस्तेमाल करें। बीमार पत्ते हटाएँ। अगर कृषि कार्यालय सलाह दे "
            "तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Rice___Leaf_blast": (
            "पत्ती झुलसा (एक फफूँद) — चावल के लिए बहुत गंभीर। पत्तों पर भूरे बीच वाले "
            "लंबे धब्बे। गीले मौसम में तेज़ी से फैलता है। जल्दी फफूँदनाशक छिड़कें और "
            "आज ही कृषि कार्यालय से पूछें। ज़्यादा नाइट्रोजन खाद न डालें।"
        ),
        "Rice___healthy": (
            "आपके चावल का पत्ता स्वस्थ लगता है। पानी का स्तर सही रखें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
        "Cotton___Leaf_curl": (
            "कपास पत्ती मरोड़ विषाणु, सफ़ेद मक्खी से फैलता है। पत्ते मुड़कर मोटे हो "
            "जाते हैं, पौधे छोटे रह जाते हैं। बीमार पौधे हटाएँ ताकि यह न फैले। सफ़ेद "
            "मक्खी नियंत्रित करें और अगली बार प्रतिरोधी बीज इस्तेमाल करें। कृषि "
            "कार्यालय से पूछें।"
        ),
        "Cotton___healthy": (
            "आपकी कपास का पत्ता स्वस्थ लगता है। अच्छी तरह पानी दें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
        "Banana___Sigatoka": (
            "सिगाटोका पत्ती धब्बा एक फफूँद है। पीली धारियाँ भूरे बीच वाले भूरे धब्बों "
            "में बदल जाती हैं। बहुत बीमार पत्ते हटाएँ। पौधों के बीच हवा आती-जाती "
            "रखें। अगर कृषि कार्यालय सलाह दे तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Banana___Xanthomonas": (
            "ज़ैंथोमोनास मुरझान एक जीवाणु रोग है और बहुत गंभीर है। पत्ते पीले होकर "
            "मुरझा जाते हैं, और पौधा मर सकता है। बीमार पौधे तुरंत हटाकर नष्ट कर दें। "
            "बिना साफ़ किए काटने के औज़ार पौधों के बीच साझा न करें। आज ही कृषि "
            "कार्यालय से पूछें।"
        ),
        "Banana___healthy": (
            "आपके केले का पत्ता स्वस्थ लगता है। अच्छी तरह पानी दें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
        "Mango___Anthracnose": (
            "एन्थ्रेक्नोज एक फफूँद है। पत्तों, फूलों और फलों पर काले धब्बे आ जाते "
            "हैं। बीमार पत्ते और गिरे फल हटाएँ। पेड़ को हवा और धूप के लिए खुला रखें। "
            "अगर कृषि कार्यालय सलाह दे तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Mango___Bacterial_Canker": (
            "जीवाणु कैंकर। पत्तों, टहनियों और फलों पर गहरे पानी जैसे धब्बे और दरारें। "
            "बीमार शाखाएँ काटकर नष्ट कर दें। गीले पेड़ों पर काम न करें। अगर कृषि "
            "कार्यालय सलाह दे तो ताँबे का छिड़काव मदद कर सकता है।"
        ),
        "Mango___Cutting_Weevil": (
            "कर्तन घुन एक कीट है। यह छोटी पत्तियाँ और टहनियाँ काटता है। गिरे पत्ते और "
            "कटी टहनियाँ इकट्ठा करके नष्ट कर दें। बाग़ साफ़ रखें। सही छिड़काव के बारे "
            "में कृषि कार्यालय से पूछें।"
        ),
        "Mango___Die_Back": (
            "डाई बैक एक फफूँद है। शाखाओं के सिरे ऊपर से नीचे सूखकर मर जाते हैं। सूखी "
            "शाखाएँ बीमार हिस्से से काफ़ी नीचे से काटकर नष्ट कर दें। पेड़ को पानी और "
            "भोजन देकर स्वस्थ रखें। ज़रूरत हो तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Mango___Gall_Midge": (
            "गॉल मिज एक छोटी मक्खी है। पत्तों और फूलों पर छोटी गाँठें (गॉल) बन जाती "
            "हैं। गाँठ वाले पत्ते हटाकर नष्ट कर दें। बाग़ साफ़ रखें। सही छिड़काव के "
            "बारे में कृषि कार्यालय से पूछें।"
        ),
        "Mango___Healthy": (
            "आपके आम का पत्ता स्वस्थ लगता है। पेड़ को अच्छी तरह पानी दें, धूप दें, और "
            "हर हफ़्ते पत्ते जाँचें।"
        ),
        "Mango___Powdery_Mildew": (
            "चूर्णी फफूँद एक फफूँद है। पत्तों और फूलों पर सफ़ेद चूर्ण जैसे धब्बे। फूल "
            "झड़ सकते हैं और फल नहीं लग सकते। पेड़ को हवा और धूप दें। अगर कृषि "
            "कार्यालय सलाह दे तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Mango___Sooty_Mould": (
            "कालिख फफूँद एक काला फफूँद है जो रस चूसने वाले कीटों की छोड़ी चिपचिपी "
            "बूँदों पर उगता है। इससे पत्तों पर काली परत बन जाती है। पहले कीट "
            "नियंत्रित करें, फिर पत्ते धोएँ। कृषि कार्यालय से पूछें।"
        ),
        "Orange___Haunglongbing_(Citrus_greening)": (
            "सिट्रस ग्रीनिंग (हुआंगलोंगबिंग) एक गंभीर जीवाणु रोग है जो एक छोटे कीट "
            "(साइलिड) से फैलता है। पत्ते धब्बों में पीले हो जाते हैं और फल छोटे और "
            "कड़वे रह जाते हैं। इसका कोई इलाज नहीं है। बहुत बीमार पेड़ हटाएँ ताकि यह "
            "न फैले, साइलिड कीट नियंत्रित करें, और सिर्फ़ स्वस्थ नर्सरी पेड़ लगाएँ। "
            "कृषि कार्यालय से पूछें।"
        ),
        "Sugarcane___Banded_Chlorosis": (
            "धारीदार हरिमाहीनता। पत्तों पर हल्की पीली धारियाँ बन जाती हैं। यह अक्सर "
            "मौसम के तनाव या पोषक तत्व की कमी से होता है, संक्रमण से नहीं। संतुलित "
            "खाद और पानी दें। अगर यह फैले तो कृषि कार्यालय से पूछें।"
        ),
        "Sugarcane___Brown_Rust": (
            "भूरा रतुआ एक फफूँद है। पत्तों पर छोटे नारंगी-भूरे धब्बे। गरम, गीले मौसम "
            "में फैलता है। बहुत बीमार पत्ते हटाएँ। अगर कृषि कार्यालय सलाह दे तो "
            "फफूँदनाशक छिड़काव मदद कर सकता है। अगले मौसम में प्रतिरोधी किस्म इस्तेमाल "
            "करें।"
        ),
        "Sugarcane___Brown_Spot": (
            "भूरा धब्बा एक फफूँद है। पत्तों पर छोटे भूरे गोल धब्बे। बहुत बीमार पत्ते "
            "हटाएँ। स्वस्थ बीज गन्ना इस्तेमाल करें और हर साल उसी खेत में गन्ना न "
            "लगाएँ। अगर कृषि कार्यालय सलाह दे तो फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Sugarcane___Grassy_Shoot": (
            "घासीय प्ररोह रोग। सामान्य गन्ने की बजाय बहुत सी पतली, घास जैसी कोंपलें "
            "निकलती हैं। इसका कोई छिड़काव इलाज नहीं है। बीमार पौधे तुरंत निकालकर नष्ट "
            "कर दें और स्वस्थ बीज गन्ना इस्तेमाल करें। कृषि कार्यालय से पूछें।"
        ),
        "Sugarcane___Healthy": (
            "आपके गन्ने का पत्ता स्वस्थ लगता है। अच्छी तरह पानी दें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
        "Sugarcane___Pokkah_Boeng": (
            "पोक्का बोएंग एक फफूँद है। छोटी पत्तियाँ मुड़कर टेढ़ी हो जाती हैं, और "
            "गन्ने का ऊपरी हिस्सा सड़ सकता है। बीमार ऊपरी हिस्से हटाएँ। ज़्यादा "
            "नाइट्रोजन खाद न डालें। अगर कृषि कार्यालय सलाह दे तो फफूँदनाशक छिड़काव "
            "मदद कर सकता है।"
        ),
        "Sugarcane___Sett_Rot": (
            "सेट सड़न एक फफूँद है। लगाया गया गन्ने का टुकड़ा (सेट) सड़ जाता है और "
            "अंकुर नहीं निकलता। स्वस्थ बीज गन्ना इस्तेमाल करें और रोपने से पहले सेट "
            "का उपचार करें, जैसा कृषि कार्यालय सलाह दे। पानी भरे खेतों में न लगाएँ।"
        ),
        "Sugarcane___Smut": (
            "स्मट (कंडुआ) एक फफूँद है। गन्ने के ऊपर से एक लंबी काली चाबुक जैसी चीज़ "
            "निकलती है। उसे तुरंत काटकर नष्ट कर दें — काली धूल फैलने न दें। स्वस्थ "
            "बीज गन्ना और प्रतिरोधी किस्म इस्तेमाल करें। कृषि कार्यालय से पूछें।"
        ),
        "Sugarcane___Viral_Disease": (
            "विषाणु रोग (मोज़ेक प्रकार)। पत्तों पर पीले-हरे मोज़ेक जैसे निशान और "
            "ठिठुरा विकास। इसका कोई छिड़काव इलाज नहीं है। बीमार पौधे हटाएँ और स्वस्थ, "
            "रोग-मुक्त बीज गन्ना इस्तेमाल करें। रस चूसने वाले कीट नियंत्रित करें। "
            "कृषि कार्यालय से पूछें।"
        ),
        "Sugarcane___Yellow_Leaf": (
            "पीला पत्ता रोग। पत्ते सिरे से पीले हो जाते हैं, पहले पुराने पत्ते। यह "
            "अक्सर विषाणु और माहू (एफिड) से जुड़ा होता है। बहुत बीमार पौधे हटाएँ और "
            "माहू नियंत्रित करें। कृषि कार्यालय से पूछें।"
        ),
        "Guava___Anthracnose": (
            "एन्थ्रेक्नोज (एक फफूँद)। पत्तों और फलों पर छोटे काले धब्बे। बीमार पत्ते "
            "और गिरे फल हटाएँ। पेड़ को हवा और धूप दें। अगर कृषि कार्यालय सलाह दे तो "
            "फफूँदनाशक छिड़काव मदद कर सकता है।"
        ),
        "Guava___Canker": (
            "कैंकर। पत्तों पर खुरदरी सतह वाले उभरे भूरे धब्बे। बीमार पत्ते हटाएँ। "
            "पेड़ को हवा और धूप दें। अगर कृषि कार्यालय सलाह दे तो ताँबे का छिड़काव "
            "मदद कर सकता है।"
        ),
        "Guava___Dot": (
            "पत्ती धब्बा। पत्तों पर छोटे गोल हरे-भूरे धब्बे। यह आमतौर पर हल्की बीमारी "
            "है। बीमार पत्ते हटाएँ, पेड़ को हवा और धूप दें, और पानी का निकास बेहतर "
            "करें ताकि पत्ते जल्दी सूखें।"
        ),
        "Guava___Rust": (
            "रतुआ। पत्तों पर नारंगी-लाल धब्बे। स्वस्थ पेड़ों पर यह आमतौर पर हल्का "
            "होता है। बीमार पत्ते हटाएँ, पेड़ को हवा और धूप दें, और पत्ते गीले न रहने "
            "दें।"
        ),
        "Guava___healthy": (
            "आपके अमरूद का पत्ता स्वस्थ लगता है। मिट्टी में पानी दें, धूप दें, और हर "
            "हफ़्ते पत्ते जाँचें।"
        ),
    },
    "bn": {
        "Tomato___Bacterial_spot": (
            "ব্যাকটেরিয়াজনিত দাগ। অসুস্থ পাতাগুলো ছিঁড়ে ফেলে দিন (কম্পোস্টে "
            "দেবেন না)। শুধু মাটিতে পানি দিন, পাতায় কখনো নয়। কৃষি অফিস পরামর্শ "
            "দিলে তামার স্প্রে সাহায্য করতে পারে।"
        ),
        "Tomato___Early_blight": (
            "আগাম ঝলসা (একটি ছত্রাক)। নিচের অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। পাতা "
            "শুকনো রাখুন এবং গাছগুলোতে বাতাস চলতে দিন। কৃষি অফিস পরামর্শ দিলে "
            "ম্যানকোজেবের মতো ছত্রাকনাশক স্প্রে সাহায্য করতে পারে। আগামী মৌসুমে "
            "একই জায়গায় টমেটো চাষ করবেন না।"
        ),
        "Tomato___Late_blight": (
            "নাবি ঝলসা — খুবই মারাত্মক। অসুস্থ গাছগুলো সঙ্গে সঙ্গে তুলে ধ্বংস করে "
            "ফেলুন। পাতা ভেজা থাকতে দেবেন না। দ্রুত ছত্রাকনাশক স্প্রে করুন এবং "
            "আজই কৃষি অফিসে জিজ্ঞেস করুন। এই রোগ ভেজা আবহাওয়ায় দ্রুত ছড়ায়।"
        ),
        "Tomato___Leaf_Mold": (
            "পাতার ছত্রাক (লিফ মোল্ড)। গাছগুলোতে বাতাস ও রোদ পৌঁছাতে দিন — খুব "
            "কাছাকাছি লাগাবেন না। মাটিতে পানি দিন, পাতায় নয়। অসুস্থ পাতাগুলো "
            "ছিঁড়ে ফেলুন।"
        ),
        "Tomato___Septoria_leaf_spot": (
            "সেপ্টোরিয়া পাতার দাগ (একটি ছত্রাক)। গাছের নিচের দিকের অসুস্থ "
            "পাতাগুলো ছিঁড়ে ফেলুন। মাটি পরিষ্কার রাখুন এবং মাটিতে শুকনো ঘাস "
            "(মালচ) দিন। প্রয়োজনে ছত্রাকনাশক স্প্রে সাহায্য করতে পারে।"
        ),
        "Tomato___healthy": (
            "আপনার টমেটো পাতা সুস্থ দেখাচ্ছে। মাটিতে পানি দিতে থাকুন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Potato___Early_blight": (
            "আগাম ঝলসা (একটি ছত্রাক)। নিচের অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। শুধু "
            "মাটিতে পানি দিন। কৃষি অফিস পরামর্শ দিলে ম্যানকোজেব ছত্রাকনাশক স্প্রে "
            "সাহায্য করতে পারে।"
        ),
        "Potato___Late_blight": (
            "নাবি ঝলসা — আলুর জন্য খুবই মারাত্মক। অসুস্থ গাছগুলো সঙ্গে সঙ্গে তুলে "
            "ধ্বংস করে ফেলুন। দ্রুত ছত্রাকনাশক স্প্রে করুন এবং আজই কৃষি অফিসে "
            "জিজ্ঞেস করুন। এই রোগ কয়েক দিনে পুরো ফসল নষ্ট করে দিতে পারে।"
        ),
        "Potato___healthy": (
            "আপনার আলুর পাতা সুস্থ দেখাচ্ছে। মাটি একটু ভেজা রাখুন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Corn_(maize)___Common_rust_": (
            "সাধারণ মরিচা রোগ (একটি ছত্রাক)। আবহাওয়া গরম ও শুকনো হলে এটি প্রায়ই "
            "থেমে যায়। খুব অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। আগামী মৌসুমে মরিচা "
            "প্রতিরোধী বীজ ব্যবহার করুন।"
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "উত্তর পাতা ঝলসা (একটি ছত্রাক)। অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। আগামী "
            "বছর একই মাঠে ভুট্টা লাগাবেন না। প্রতিরোধী বীজ আগামী মৌসুমে সাহায্য "
            "করে।"
        ),
        "Corn_(maize)___healthy": (
            "আপনার ভুট্টার পাতা সুস্থ দেখাচ্ছে। ভালো করে পানি দিন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Pepper,_bell___Bacterial_spot": (
            "ব্যাকটেরিয়াজনিত দাগ। অসুস্থ পাতাগুলো ছিঁড়ে ফেলে দিন (কম্পোস্টে "
            "দেবেন না)। শুধু মাটিতে পানি দিন, পাতায় কখনো নয়। কৃষি অফিস পরামর্শ "
            "দিলে তামার স্প্রে সাহায্য করতে পারে।"
        ),
        "Pepper,_bell___healthy": (
            "আপনার ক্যাপসিকামের পাতা সুস্থ দেখাচ্ছে। মাটিতে পানি দিতে থাকুন, রোদ "
            "দিন এবং প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Wheat___Leaf_rust": (
            "পাতার মরিচা / বাদামি মরিচা (একটি ছত্রাক)। পাতায় কমলা-বাদামি দাগ। "
            "খুব অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন এবং পাতা ভেজা থাকতে দেবেন না। কৃষি "
            "অফিস পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে পারে। আগামী মৌসুমে "
            "মরিচা প্রতিরোধী গমের জাত চাষ করুন।"
        ),
        "Wheat___Yellow_rust": (
            "হলুদ মরিচা / ডোরাকাটা মরিচা (একটি ছত্রাক) — মারাত্মক। পাতায় হলুদ "
            "ডোরাকাটা দাগ। ঠান্ডা ও ভেজা আবহাওয়ায় এটি দ্রুত ছড়ায়। দ্রুত "
            "ছত্রাকনাশক স্প্রে করুন এবং আজই কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Wheat___Powdery_mildew": (
            "গুঁড়ো ছত্রাক (পাউডারি মিলডিউ)। পাতায় সাদা গুঁড়োর মতো দাগ। "
            "গাছগুলোতে বাতাস ও রোদ পৌঁছাতে দিন — খুব কাছাকাছি লাগাবেন না। অসুস্থ "
            "পাতাগুলো ছিঁড়ে ফেলুন। প্রয়োজনে ছত্রাকনাশক স্প্রে সাহায্য করতে "
            "পারে।"
        ),
        "Wheat___Septoria": (
            "সেপ্টোরিয়া পাতার দাগ (একটি ছত্রাক)। নিচের পাতায় ছোট কালো বিন্দুসহ "
            "বাদামি দাগ। নিচের অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন এবং মাটি পরিষ্কার "
            "রাখুন। আগামী মৌসুমে একই মাঠে গম চাষ করবেন না। কৃষি অফিস পরামর্শ দিলে "
            "ছত্রাকনাশক স্প্রে সাহায্য করতে পারে।"
        ),
        "Wheat___healthy": (
            "আপনার গমের পাতা সুস্থ দেখাচ্ছে। প্রয়োজনমতো পানি দিন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Rice___Bacterial_blight": (
            "ব্যাকটেরিয়াজনিত পাতা ঝলসা। পাতা ডগা থেকে হলুদ হয়ে শুকিয়ে যায়। "
            "অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। বেশি নাইট্রোজেন সার দেবেন না। কৃষি "
            "অফিস পরামর্শ দিলে তামার স্প্রে সাহায্য করতে পারে। মাঠের পানি "
            "পরিষ্কার রাখুন।"
        ),
        "Rice___Brown_spot": (
            "বাদামি দাগ (একটি ছত্রাক)। পাতায় ছোট গোল বাদামি দাগ। সুস্থ বীজ ও "
            "সুষম সার ব্যবহার করুন। অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। কৃষি অফিস "
            "পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে পারে।"
        ),
        "Rice___Leaf_blast": (
            "পাতা ব্লাস্ট (একটি ছত্রাক) — ধানের জন্য খুবই মারাত্মক। পাতায় ধূসর "
            "মাঝখানসহ লম্বা দাগ। ভেজা আবহাওয়ায় এটি দ্রুত ছড়ায়। দ্রুত "
            "ছত্রাকনাশক স্প্রে করুন এবং আজই কৃষি অফিসে জিজ্ঞেস করুন। বেশি "
            "নাইট্রোজেন সার দেবেন না।"
        ),
        "Rice___healthy": (
            "আপনার ধানের পাতা সুস্থ দেখাচ্ছে। পানির মাত্রা ঠিক রাখুন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Cotton___Leaf_curl": (
            "তুলার পাতা কুঁকড়ানো ভাইরাস, সাদা মাছি দিয়ে ছড়ায়। পাতা কুঁকড়ে "
            "মোটা হয়ে যায়, গাছ ছোট থেকে যায়। অসুস্থ গাছগুলো তুলে ফেলুন যাতে না "
            "ছড়ায়। সাদা মাছি নিয়ন্ত্রণ করুন এবং পরের বার প্রতিরোধী বীজ ব্যবহার "
            "করুন। কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Cotton___healthy": (
            "আপনার তুলার পাতা সুস্থ দেখাচ্ছে। ভালো করে পানি দিন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Banana___Sigatoka": (
            "সিগাটোকা পাতার দাগ একটি ছত্রাক। হলুদ ডোরা বাদামি দাগে পরিণত হয়, "
            "মাঝখানে ধূসর। খুব অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। গাছের মধ্যে বাতাস "
            "চলতে দিন। কৃষি অফিস পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে "
            "পারে।"
        ),
        "Banana___Xanthomonas": (
            "জ্যান্থোমোনাস ঢলে যাওয়া রোগ একটি ব্যাকটেরিয়াজনিত রোগ এবং খুবই "
            "মারাত্মক। পাতা হলুদ হয়ে ঢলে যায় এবং গাছ মারা যেতে পারে। অসুস্থ "
            "গাছগুলো সঙ্গে সঙ্গে তুলে ধ্বংস করে ফেলুন। পরিষ্কার না করে কাটার "
            "যন্ত্র এক গাছ থেকে অন্য গাছে ব্যবহার করবেন না। আজই কৃষি অফিসে "
            "জিজ্ঞেস করুন।"
        ),
        "Banana___healthy": (
            "আপনার কলার পাতা সুস্থ দেখাচ্ছে। ভালো করে পানি দিন, রোদ দিন এবং প্রতি "
            "সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Mango___Anthracnose": (
            "অ্যানথ্রাকনোজ একটি ছত্রাক। পাতা, ফুল ও ফলে কালো দাগ দেখা যায়। "
            "অসুস্থ পাতা ও পড়ে যাওয়া ফল সরিয়ে ফেলুন। গাছে বাতাস ও রোদ পৌঁছাতে "
            "দিন। কৃষি অফিস পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে পারে।"
        ),
        "Mango___Bacterial_Canker": (
            "ব্যাকটেরিয়াজনিত ক্যাংকার। পাতা, ডাল ও ফলে গাঢ় পানিযুক্ত দাগ ও "
            "ফাটল। অসুস্থ ডালগুলো কেটে ধ্বংস করে ফেলুন। ভেজা গাছে কাজ করবেন না। "
            "কৃষি অফিস পরামর্শ দিলে তামার স্প্রে সাহায্য করতে পারে।"
        ),
        "Mango___Cutting_Weevil": (
            "কাটিং উইভিল একটি পোকা। এটি কচি পাতা ও কুঁড়ি কেটে ফেলে। পড়ে যাওয়া "
            "পাতা ও কাটা কুঁড়ি সংগ্রহ করে ধ্বংস করুন। বাগান পরিষ্কার রাখুন। সঠিক "
            "স্প্রে সম্পর্কে কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Mango___Die_Back": (
            "ডাই ব্যাক একটি ছত্রাক। ডালের ডগা উপর থেকে শুকিয়ে মরে যায়। শুকনো "
            "ডালগুলো অসুস্থ অংশের অনেক নিচে কেটে ধ্বংস করে ফেলুন। পানি ও খাবার "
            "দিয়ে গাছ সুস্থ রাখুন। প্রয়োজনে ছত্রাকনাশক স্প্রে সাহায্য করতে "
            "পারে।"
        ),
        "Mango___Gall_Midge": (
            "গল মিজ একটি ছোট মাছি। পাতা ও ফুলে ছোট গুটি (গল) হয়। গুটিযুক্ত "
            "পাতাগুলো ছিঁড়ে ধ্বংস করে ফেলুন। বাগান পরিষ্কার রাখুন। সঠিক স্প্রে "
            "সম্পর্কে কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Mango___Healthy": (
            "আপনার আমের পাতা সুস্থ দেখাচ্ছে। গাছে ভালো করে পানি দিন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Mango___Powdery_Mildew": (
            "গুঁড়ো ছত্রাক (পাউডারি মিলডিউ) একটি ছত্রাক। পাতা ও ফুলে সাদা গুঁড়োর "
            "মতো দাগ। ফুল ঝরে যেতে পারে এবং ফল ধরতে নাও পারে। গাছে বাতাস ও রোদ "
            "পৌঁছাতে দিন। কৃষি অফিস পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে "
            "পারে।"
        ),
        "Mango___Sooty_Mould": (
            "সুটি মোল্ড একটি কালো ছত্রাক যা রস চোষা পোকার ফেলে যাওয়া আঠালো "
            "ফোঁটার উপর জন্মায়। এটি পাতায় কালো আস্তরণ তৈরি করে। প্রথমে পোকাগুলো "
            "নিয়ন্ত্রণ করুন, তারপর পাতা ধুয়ে ফেলুন। কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Orange___Haunglongbing_(Citrus_greening)": (
            "সাইট্রাস গ্রিনিং (হুয়াংলংবিং) একটি মারাত্মক ব্যাকটেরিয়াজনিত রোগ যা "
            "একটি ছোট পোকা (সাইলিড) দিয়ে ছড়ায়। পাতা দাগে দাগে হলুদ হয়ে যায় "
            "এবং ফল ছোট ও তেতো থাকে। এর কোনো চিকিৎসা নেই। খুব অসুস্থ গাছগুলো তুলে "
            "ফেলুন যাতে না ছড়ায়, সাইলিড পোকা নিয়ন্ত্রণ করুন এবং শুধু সুস্থ "
            "নার্সারির গাছ লাগান। কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Sugarcane___Banded_Chlorosis": (
            "ডোরাকাটা ক্লোরোসিস। পাতায় ফ্যাকাশে হলুদ ডোরা হয়। এটি প্রায়ই "
            "আবহাওয়ার চাপ বা পুষ্টির সমস্যার কারণে হয়, সংক্রমণের কারণে নয়। "
            "সুষম সার ও পানি দিন। ছড়িয়ে পড়লে কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Sugarcane___Brown_Rust": (
            "বাদামি মরিচা একটি ছত্রাক। পাতায় ছোট কমলা-বাদামি দাগ। গরম ও ভেজা "
            "আবহাওয়ায় ছড়ায়। খুব অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন। কৃষি অফিস "
            "পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে পারে। আগামী মৌসুমে "
            "প্রতিরোধী জাত ব্যবহার করুন।"
        ),
        "Sugarcane___Brown_Spot": (
            "বাদামি দাগ একটি ছত্রাক। পাতায় ছোট গোল বাদামি দাগ। খুব অসুস্থ "
            "পাতাগুলো ছিঁড়ে ফেলুন। সুস্থ বীজ আখ ব্যবহার করুন এবং প্রতি বছর একই "
            "মাঠে আখ লাগাবেন না। কৃষি অফিস পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য "
            "করতে পারে।"
        ),
        "Sugarcane___Grassy_Shoot": (
            "ঘাসের মতো কুঁড়ি রোগ। সাধারণ আখের বদলে অনেক পাতলা, ঘাসের মতো কুঁড়ি "
            "গজায়। এর কোনো স্প্রে চিকিৎসা নেই। অসুস্থ গাছগুলো সঙ্গে সঙ্গে তুলে "
            "ধ্বংস করে ফেলুন এবং সুস্থ বীজ আখ ব্যবহার করুন। কৃষি অফিসে জিজ্ঞেস "
            "করুন।"
        ),
        "Sugarcane___Healthy": (
            "আপনার আখের পাতা সুস্থ দেখাচ্ছে। ভালো করে পানি দিন, রোদ দিন এবং প্রতি "
            "সপ্তাহে পাতাগুলো দেখুন।"
        ),
        "Sugarcane___Pokkah_Boeng": (
            "পোক্কা বোয়েং একটি ছত্রাক। কচি পাতা মোচড়ায় ও বাঁকে, এবং আখের ডগা "
            "পচে যেতে পারে। অসুস্থ ডগাগুলো ছিঁড়ে ফেলুন। বেশি নাইট্রোজেন সার "
            "দেবেন না। কৃষি অফিস পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে "
            "পারে।"
        ),
        "Sugarcane___Sett_Rot": (
            "চারা পচা রোগ একটি ছত্রাক। লাগানো আখের টুকরো (চারা) পচে যায় এবং "
            "গজায় না। সুস্থ বীজ আখ ব্যবহার করুন এবং কৃষি অফিসের পরামর্শ অনুযায়ী "
            "লাগানোর আগে চারাগুলো শোধন করুন। পানি জমে থাকা মাঠে লাগাবেন না।"
        ),
        "Sugarcane___Smut": (
            "স্মাট একটি ছত্রাক। আখের ডগা থেকে লম্বা কালো চাবুকের মতো অংশ বের হয়। "
            "সঙ্গে সঙ্গে কেটে ধ্বংস করে ফেলুন — কালো ধুলো ছড়াতে দেবেন না। সুস্থ "
            "বীজ আখ ও প্রতিরোধী জাত ব্যবহার করুন। কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Sugarcane___Viral_Disease": (
            "ভাইরাল রোগ (মোজাইক ধরনের)। পাতায় হলুদ-সবুজ মোজাইক নকশা এবং গাছের "
            "বৃদ্ধি কমে যায়। এর কোনো স্প্রে চিকিৎসা নেই। অসুস্থ গাছগুলো তুলে "
            "ফেলুন এবং সুস্থ, রোগমুক্ত বীজ আখ ব্যবহার করুন। রস চোষা পোকা "
            "নিয়ন্ত্রণ করুন। কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Sugarcane___Yellow_Leaf": (
            "হলুদ পাতা রোগ। পাতা ডগা থেকে হলুদ হয়ে যায়, প্রথমে পুরনো পাতাগুলো। "
            "এটি প্রায়ই ভাইরাস ও জাব পোকার সঙ্গে যুক্ত। খুব অসুস্থ গাছগুলো তুলে "
            "ফেলুন এবং জাব পোকা নিয়ন্ত্রণ করুন। কৃষি অফিসে জিজ্ঞেস করুন।"
        ),
        "Guava___Anthracnose": (
            "অ্যানথ্রাকনোজ (একটি ছত্রাক)। পাতা ও ফলে ছোট কালো দাগ। অসুস্থ পাতা ও "
            "পড়ে যাওয়া ফল সরিয়ে ফেলুন। গাছে বাতাস ও রোদ পৌঁছাতে দিন। কৃষি অফিস "
            "পরামর্শ দিলে ছত্রাকনাশক স্প্রে সাহায্য করতে পারে।"
        ),
        "Guava___Canker": (
            "ক্যাংকার। পাতায় খসখসে পৃষ্ঠসহ উঁচু বাদামি দাগ। অসুস্থ পাতাগুলো "
            "ছিঁড়ে ফেলুন। গাছে বাতাস ও রোদ পৌঁছাতে দিন। কৃষি অফিস পরামর্শ দিলে "
            "তামার স্প্রে সাহায্য করতে পারে।"
        ),
        "Guava___Dot": (
            "পাতার দাগ। পাতায় ছোট গোল সবুজ-ধূসর বিন্দু। এটি সাধারণত হালকা রোগ। "
            "অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন এবং গাছে বাতাস ও রোদ পৌঁছাতে দিন। "
            "নিষ্কাশন ভালো করুন যাতে পাতা দ্রুত শুকায়।"
        ),
        "Guava___Rust": (
            "মরিচা রোগ। পাতায় কমলা-লাল দাগ। সুস্থ গাছে এটি সাধারণত হালকা হয়। "
            "অসুস্থ পাতাগুলো ছিঁড়ে ফেলুন, গাছে বাতাস ও রোদ পৌঁছাতে দিন এবং পাতা "
            "ভেজা থাকতে দেবেন না।"
        ),
        "Guava___healthy": (
            "আপনার পেয়ারা পাতা সুস্থ দেখাচ্ছে। মাটিতে পানি দিন, রোদ দিন এবং "
            "প্রতি সপ্তাহে পাতাগুলো দেখুন।"
        ),
    },
    "es": {
        "Tomato___Bacterial_spot": (
            "Mancha bacteriana. Quite las hojas enfermas y tírelas (no las ponga "
            "en el compost). Riegue solo la tierra, nunca las hojas. Un rociado "
            "de cobre puede ayudar si su oficina de agricultura lo aconseja."
        ),
        "Tomato___Early_blight": (
            "Tizón temprano (un hongo). Quite las hojas enfermas de abajo. "
            "Mantenga las hojas secas y dé aire a las plantas. Un fungicida como "
            "el Mancozeb puede ayudar si su oficina de agricultura lo aconseja. "
            "No siembre tomate en el mismo lugar la próxima temporada."
        ),
        "Tomato___Late_blight": (
            "Tizón tardío — muy grave. Quite las plantas enfermas de inmediato y "
            "destrúyalas. No deje las hojas mojadas. Rocíe un fungicida "
            "rápidamente y pregunte hoy a su oficina de agricultura. Esta "
            "enfermedad se propaga rápido en clima húmedo."
        ),
        "Tomato___Leaf_Mold": (
            "Moho de la hoja (un hongo). Dé aire y luz solar a las plantas — no "
            "las siembre demasiado juntas. Riegue la tierra, no las hojas. Quite "
            "las hojas enfermas."
        ),
        "Tomato___Septoria_leaf_spot": (
            "Mancha foliar por Septoria (un hongo). Quite las hojas enfermas de "
            "la parte baja de la planta. Mantenga el suelo limpio y ponga pasto "
            "seco (mantillo) sobre la tierra. Un fungicida puede ayudar si hace "
            "falta."
        ),
        "Tomato___healthy": (
            "Su hoja de tomate se ve sana. Siga regando la tierra, déle luz solar "
            "y revise las hojas cada semana."
        ),
        "Potato___Early_blight": (
            "Tizón temprano (un hongo). Quite las hojas enfermas de abajo. Riegue "
            "solo la tierra. Un fungicida de Mancozeb puede ayudar si su oficina "
            "de agricultura lo aconseja."
        ),
        "Potato___Late_blight": (
            "Tizón tardío — muy grave para la papa. Quite y destruya las plantas "
            "enfermas de inmediato. Rocíe un fungicida rápidamente y pregunte hoy "
            "a su oficina de agricultura. Esta enfermedad puede destruir todo el "
            "cultivo en días."
        ),
        "Potato___healthy": (
            "Su hoja de papa se ve sana. Mantenga la tierra un poco húmeda, déle "
            "luz solar y revise las hojas cada semana."
        ),
        "Corn_(maize)___Common_rust_": (
            "Roya común (un hongo). A menudo se detiene cuando el clima se vuelve "
            "caliente y seco. Quite las hojas muy enfermas. La próxima temporada, "
            "use una semilla resistente a la roya."
        ),
        "Corn_(maize)___Northern_Leaf_Blight": (
            "Tizón foliar del norte (un hongo). Quite las hojas enfermas. No "
            "siembre maíz en el mismo campo el próximo año. Una semilla "
            "resistente ayuda la próxima temporada."
        ),
        "Corn_(maize)___healthy": (
            "Su hoja de maíz se ve sana. Riéguela bien, déle luz solar y revise "
            "las hojas cada semana."
        ),
        "Pepper,_bell___Bacterial_spot": (
            "Mancha bacteriana. Quite las hojas enfermas y tírelas (no las ponga "
            "en el compost). Riegue solo la tierra, nunca las hojas. Un rociado "
            "de cobre puede ayudar si su oficina de agricultura lo aconseja."
        ),
        "Pepper,_bell___healthy": (
            "Su hoja de pimiento se ve sana. Siga regando la tierra, déle luz "
            "solar y revise las hojas cada semana."
        ),
        "Wheat___Leaf_rust": (
            "Roya de la hoja / roya parda (un hongo). Manchas de color marrón "
            "anaranjado en las hojas. Quite las hojas muy enfermas y no deje las "
            "hojas mojadas. Un fungicida puede ayudar si su oficina de "
            "agricultura lo aconseja. Siembre una variedad de trigo resistente a "
            "la roya la próxima temporada."
        ),
        "Wheat___Yellow_rust": (
            "Roya amarilla / roya estriada (un hongo) — grave. Rayas amarillas de "
            "manchas en las hojas. Se propaga rápido en clima fresco y húmedo. "
            "Rocíe un fungicida rápidamente y pregunte hoy a su oficina de "
            "agricultura."
        ),
        "Wheat___Powdery_mildew": (
            "Mildiu polvoriento (un hongo). Manchas blancas como polvo en las "
            "hojas. Dé aire y luz solar a las plantas — no las siembre demasiado "
            "juntas. Quite las hojas enfermas. Un fungicida puede ayudar si hace "
            "falta."
        ),
        "Wheat___Septoria": (
            "Mancha foliar por Septoria (un hongo). Manchas marrones con pequeños "
            "puntos negros en las hojas bajas. Quite las hojas bajas enfermas y "
            "mantenga el suelo limpio. No siembre trigo en el mismo campo la "
            "próxima temporada. Un fungicida puede ayudar si su oficina de "
            "agricultura lo aconseja."
        ),
        "Wheat___healthy": (
            "Su hoja de trigo se ve sana. Riegue según sea necesario, déle luz "
            "solar y revise las hojas cada semana."
        ),
        "Rice___Bacterial_blight": (
            "Tizón bacteriano de la hoja. Las hojas se vuelven amarillas desde la "
            "punta y se secan. Quite las hojas enfermas. No use demasiado "
            "fertilizante nitrogenado. Un rociado de cobre puede ayudar si su "
            "oficina de agricultura lo aconseja. Mantenga limpia el agua del "
            "campo."
        ),
        "Rice___Brown_spot": (
            "Mancha marrón (un hongo). Pequeñas manchas marrones y redondas en "
            "las hojas. Use semilla sana y fertilizante equilibrado. Quite las "
            "hojas enfermas. Un fungicida puede ayudar si su oficina de "
            "agricultura lo aconseja."
        ),
        "Rice___Leaf_blast": (
            "Añublo de la hoja (un hongo) — muy grave para el arroz. Manchas "
            "largas con centros grises en las hojas. Se propaga rápido en clima "
            "húmedo. Rocíe un fungicida rápidamente y pregunte hoy a su oficina "
            "de agricultura. No use demasiado fertilizante nitrogenado."
        ),
        "Rice___healthy": (
            "Su hoja de arroz se ve sana. Mantenga el nivel de agua correcto, "
            "déle luz solar y revise las hojas cada semana."
        ),
        "Cotton___Leaf_curl": (
            "Virus del rizado de la hoja del algodón, propagado por la mosca "
            "blanca. Las hojas se rizan y se engrosan, las plantas quedan "
            "pequeñas. Quite las plantas enfermas para que no se propague. "
            "Controle la mosca blanca y use semilla resistente la próxima vez. "
            "Pregunte a su oficina de agricultura."
        ),
        "Cotton___healthy": (
            "Su hoja de algodón se ve sana. Riéguela bien, déle luz solar y "
            "revise las hojas cada semana."
        ),
        "Banana___Sigatoka": (
            "La mancha foliar Sigatoka es un hongo. Las rayas amarillas se "
            "convierten en manchas marrones con centros grises. Quite las hojas "
            "muy enfermas. Mantenga el aire circulando entre las plantas. Un "
            "fungicida puede ayudar si su oficina de agricultura lo aconseja."
        ),
        "Banana___Xanthomonas": (
            "La marchitez por Xanthomonas es una enfermedad bacteriana y muy "
            "grave. Las hojas se vuelven amarillas y se marchitan, y la planta "
            "puede morir. Quite y destruya las plantas enfermas de inmediato. No "
            "comparta las herramientas de corte entre plantas sin limpiarlas. "
            "Pregunte hoy a su oficina de agricultura."
        ),
        "Banana___healthy": (
            "Su hoja de plátano se ve sana. Riéguela bien, déle luz solar y "
            "revise las hojas cada semana."
        ),
        "Mango___Anthracnose": (
            "La antracnosis es un hongo. Aparecen manchas negras en las hojas, "
            "las flores y la fruta. Quite las hojas enfermas y la fruta caída. "
            "Mantenga el árbol abierto al aire y a la luz solar. Un fungicida "
            "puede ayudar si su oficina de agricultura lo aconseja."
        ),
        "Mango___Bacterial_Canker": (
            "Cancro bacteriano. Manchas oscuras y acuosas y grietas en las hojas, "
            "los tallos y la fruta. Corte las ramas enfermas y destrúyalas. No "
            "trabaje en árboles mojados. Un rociado de cobre puede ayudar si su "
            "oficina de agricultura lo aconseja."
        ),
        "Mango___Cutting_Weevil": (
            "El gorgojo cortador es un insecto. Corta las hojas y los brotes "
            "jóvenes. Recoja y destruya las hojas caídas y los brotes cortados. "
            "Mantenga limpio el huerto. Pregunte a su oficina de agricultura por "
            "el rociado adecuado."
        ),
        "Mango___Die_Back": (
            "La muerte regresiva es un hongo. Las puntas de las ramas se secan y "
            "mueren desde arriba hacia abajo. Corte las ramas secas bien por "
            "debajo de la parte enferma y destrúyalas. Mantenga el árbol sano con "
            "agua y alimento. Un fungicida puede ayudar si hace falta."
        ),
        "Mango___Gall_Midge": (
            "La mosca de las agallas es una mosca pequeña. Crecen pequeños bultos "
            "(agallas) en las hojas y las flores. Quite las hojas con agallas y "
            "destrúyalas. Mantenga limpio el huerto. Pregunte a su oficina de "
            "agricultura por el rociado adecuado."
        ),
        "Mango___Healthy": (
            "Su hoja de mango se ve sana. Riegue bien el árbol, déle luz solar y "
            "revise las hojas cada semana."
        ),
        "Mango___Powdery_Mildew": (
            "El mildiu polvoriento es un hongo. Manchas blancas como polvo en las "
            "hojas y las flores. Las flores pueden caer y la fruta puede no "
            "cuajar. Dé aire y luz solar al árbol. Un fungicida puede ayudar si "
            "su oficina de agricultura lo aconseja."
        ),
        "Mango___Sooty_Mould": (
            "La fumagina es un hongo negro que crece sobre las gotas pegajosas "
            "que dejan los insectos chupadores de savia. Forma una capa negra en "
            "las hojas. Controle primero los insectos y luego lave las hojas. "
            "Pregunte a su oficina de agricultura."
        ),
        "Orange___Haunglongbing_(Citrus_greening)": (
            "El enverdecimiento de los cítricos (Huanglongbing) es una enfermedad "
            "bacteriana grave propagada por un insecto pequeño (psílido). Las "
            "hojas se vuelven amarillas en parches y la fruta queda pequeña y "
            "amarga. No tiene cura. Quite los árboles muy enfermos para que no se "
            "propague, controle el insecto psílido y plante solo árboles sanos de "
            "vivero. Pregunte a su oficina de agricultura."
        ),
        "Sugarcane___Banded_Chlorosis": (
            "Clorosis bandeada. Crecen bandas de color amarillo pálido en las "
            "hojas. A menudo es causada por el estrés del clima o un problema de "
            "nutrientes, no por una infección. Dé fertilizante equilibrado y "
            "agua. Pregunte a su oficina de agricultura si se propaga."
        ),
        "Sugarcane___Brown_Rust": (
            "La roya marrón es un hongo. Pequeñas manchas de color marrón "
            "anaranjado en las hojas. Se propaga en clima cálido y húmedo. Quite "
            "las hojas muy enfermas. Un fungicida puede ayudar si su oficina de "
            "agricultura lo aconseja. Use una variedad resistente la próxima "
            "temporada."
        ),
        "Sugarcane___Brown_Spot": (
            "La mancha marrón es un hongo. Pequeñas manchas marrones y redondas "
            "en las hojas. Quite las hojas muy enfermas. Use caña de semilla sana "
            "y no plante caña en el mismo campo cada año. Un fungicida puede "
            "ayudar si su oficina de agricultura lo aconseja."
        ),
        "Sugarcane___Grassy_Shoot": (
            "La enfermedad del brote herbáceo. Crecen muchos brotes delgados, "
            "como hierba, en lugar de una caña normal. No hay cura con rociado. "
            "Quite y destruya las plantas enfermas de inmediato y use caña de "
            "semilla sana. Pregunte a su oficina de agricultura."
        ),
        "Sugarcane___Healthy": (
            "Su hoja de caña de azúcar se ve sana. Riéguela bien, déle luz solar "
            "y revise las hojas cada semana."
        ),
        "Sugarcane___Pokkah_Boeng": (
            "El pokkah boeng es un hongo. Las hojas jóvenes se retuercen y se "
            "doblan, y la parte superior de la caña puede pudrirse. Quite las "
            "puntas enfermas. No use demasiado fertilizante nitrogenado. Un "
            "fungicida puede ayudar si su oficina de agricultura lo aconseja."
        ),
        "Sugarcane___Sett_Rot": (
            "La pudrición del esqueje es un hongo. El trozo de caña plantado "
            "(esqueje) se pudre y no brota. Use caña de semilla sana y trate los "
            "esquejes antes de plantarlos, como le aconseje su oficina de "
            "agricultura. No plante en campos encharcados."
        ),
        "Sugarcane___Smut": (
            "El carbón es un hongo. Crece un látigo negro y largo desde la parte "
            "superior de la caña. Córtelo de inmediato y destrúyalo — no deje que "
            "el polvo negro se propague. Use caña de semilla sana y una variedad "
            "resistente. Pregunte a su oficina de agricultura."
        ),
        "Sugarcane___Viral_Disease": (
            "Enfermedad viral (tipo mosaico). Patrones de mosaico de color "
            "amarillo verdoso en las hojas y crecimiento atrofiado. No hay cura "
            "con rociado. Quite las plantas enfermas y use caña de semilla sana y "
            "libre de enfermedades. Controle los insectos chupadores de savia. "
            "Pregunte a su oficina de agricultura."
        ),
        "Sugarcane___Yellow_Leaf": (
            "La enfermedad de la hoja amarilla. Las hojas se vuelven amarillas "
            "desde la punta, empezando por las hojas más viejas. A menudo está "
            "relacionada con un virus y los pulgones. Quite las plantas muy "
            "enfermas y controle los pulgones. Pregunte a su oficina de "
            "agricultura."
        ),
        "Guava___Anthracnose": (
            "La antracnosis (un hongo). Pequeñas manchas negras en las hojas y la "
            "fruta. Quite las hojas enfermas y la fruta caída. Dé aire y luz "
            "solar al árbol. Un fungicida puede ayudar si su oficina de "
            "agricultura lo aconseja."
        ),
        "Guava___Canker": (
            "El cancro. Manchas marrones elevadas con superficie rugosa en las "
            "hojas. Quite las hojas enfermas. Dé aire y luz solar al árbol. Un "
            "rociado de cobre puede ayudar si su oficina de agricultura lo "
            "aconseja."
        ),
        "Guava___Dot": (
            "Mancha foliar. Pequeños puntos redondos de color verde grisáceo en "
            "las hojas. Por lo general es una enfermedad leve. Quite las hojas "
            "enfermas y dé aire y luz solar al árbol. Mejore el drenaje para que "
            "las hojas se sequen rápido."
        ),
        "Guava___Rust": (
            "La roya. Manchas de color rojo anaranjado en las hojas. Por lo "
            "general es leve en árboles sanos. Quite las hojas enfermas, dé aire "
            "y luz solar al árbol y no deje las hojas mojadas."
        ),
        "Guava___healthy": (
            "Su hoja de guayaba se ve sana. Riegue la tierra, déle luz solar y "
            "revise las hojas cada semana."
        ),
    },
}


# ---------------------------------------------------------------------------
# Helpers (English fallback if a translation is ever missing)
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Medicine dosage (dawa ki khurak) — v3
# Doses come ONLY from official Pakistan guidance: PARC Handbook 2018,
# the AARI Faisalabad disease chart, and Syngenta Pakistan product labels.
# Generic chemical names only, never a brand. Where no official dose was
# found, the line says to ask the local agriculture office instead.
# Healthy classes have NO dosage entry (no spray needed).
# ---------------------------------------------------------------------------
DOSAGE_EN = {
    "Banana___Sigatoka": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Banana___Xanthomonas": 'There is no chemical cure for this disease. Cut and remove the sick stem at soil level, clean your cutting tools with fire or disinfectant before every cut, and remove the male bud with a forked stick. Use clean, disease-free planting material. Ask your agriculture office.',
    "Corn_(maize)___Common_rust_": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Corn_(maize)___Northern_Leaf_Blight": "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').",
    "Cotton___Leaf_curl": 'There is no chemical cure for this virus. Control whiteflies (the insect that spreads it), remove weeds and sick plants, and use resistant varieties. Ask your agriculture office.',
    "Guava___Anthracnose": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Guava___Canker": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Guava___Dot": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Guava___Rust": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Mango___Anthracnose": 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.',
    "Mango___Bacterial_Canker": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Mango___Cutting_Weevil": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Mango___Die_Back": 'No spray dose verified — only an old trial exists. Prune about 3 inches below the infected part and apply copper sprays. Ask your agriculture office before spraying.',
    "Mango___Gall_Midge": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Mango___Powdery_Mildew": 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).',
    "Mango___Sooty_Mould": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Orange___Haunglongbing_(Citrus_greening)": 'There is no cure for citrus greening. Control the psyllid insect that spreads it, plant only healthy nursery trees, and remove badly sick trees. Ask your agriculture office.',
    "Pepper,_bell___Bacterial_spot": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Potato___Early_blight": 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.',
    "Potato___Late_blight": 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.',
    "Rice___Bacterial_blight": 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).',
    "Rice___Brown_spot": 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).',
    "Rice___Leaf_blast": 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.',
    "Sugarcane___Banded_Chlorosis": 'This is cold injury, not a disease — no spray is needed. The pale bands do not seriously harm the plant.',
    "Sugarcane___Brown_Rust": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Sugarcane___Brown_Spot": 'No official dose checked yet for this disease — ask your local agriculture office before spraying.',
    "Sugarcane___Grassy_Shoot": 'There is no chemical cure for this disease. Dip setts in hot water at 52°C for 18 minutes before sowing, use healthy disease-free seed, and pull out and burn sick clumps. Do not keep the ratoon of a sick crop. Ask your agriculture office.',
    "Sugarcane___Pokkah_Boeng": 'No foliar spray dose verified. Before sowing, dip setts in hot water at 52°C for 18 minutes and use healthy setts. For the chemical sett dip, ask your agriculture office for the current registered product — old chemicals may no longer be registered.',
    "Sugarcane___Sett_Rot": 'Before sowing, dip setts in hot water at 52°C for 18 minutes and use healthy setts from disease-free fields. For the chemical sett dip, ask your agriculture office for the current registered product.',
    "Sugarcane___Smut": 'Before sowing, dip setts in hot water at 52°C for 18 minutes and use healthy setts. Plant smut-resistant varieties, pull out sick clumps regularly, and do not ratoon a sick crop. For the chemical sett dip, ask your agriculture office for the current registered product.',
    "Sugarcane___Viral_Disease": 'There is no chemical cure for virus diseases. Use healthy, virus-free seed, grow resistant varieties, pull out sick plants, and control the aphids that spread the virus. Ask your agriculture office.',
    "Sugarcane___Yellow_Leaf": 'There is no chemical cure for this virus disease. Use disease-free seed and resistant varieties, control aphids, and strip old dry leaves. Ask your agriculture office.',
    "Tomato___Bacterial_spot": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Tomato___Early_blight": 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).',
    "Tomato___Late_blight": 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.',
    "Tomato___Leaf_Mold": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Tomato___Septoria_leaf_spot": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Wheat___Leaf_rust": 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.',
    "Wheat___Powdery_mildew": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Wheat___Septoria": 'No official Pakistan dose found for this disease — ask your local agriculture office before spraying.',
    "Wheat___Yellow_rust": 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).',
}

DOSAGE_UR = {
    "Banana___Sigatoka": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Banana___Xanthomonas": 'اس بیماری کا کوئی کیمیائی علاج نہیں ہے۔ بیمار تنے کو زمین کی سطح سے کاٹ کر نکال دیں، ہر کٹ سے پہلے اوزار کو آگ یا جراثیم کش سے صاف کریں، اور نر کلی کو لکڑی سے نکالیں۔ صاف اور بیماری سے پاک پودے لگائیں۔ زراعت دفتر سے پوچھیں۔',
    "Corn_(maize)___Common_rust_": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Corn_(maize)___Northern_Leaf_Blight": "سپرے: کلوروتھالونل 2–2.5 گرام فی لیٹر پانی (PARC ہینڈ بک 2018، 'مکئی لیف بلائٹ' کے طور پر درج)۔",
    "Cotton___Leaf_curl": 'اس وائرس کا کوئی کیمیائی علاج نہیں ہے۔ سفید مکھی (پھیلانے والا کیڑا) کو کنٹرول کریں، جڑی بوٹیاں اور بیمار پودے نکال دیں، اور مزاحمتی اقسام استعمال کریں۔ زراعت دفتر سے پوچھیں۔',
    "Guava___Anthracnose": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Guava___Canker": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Guava___Dot": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Guava___Rust": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Mango___Anthracnose": 'سپرے: کاپر آکسی کلورائڈ 50% ڈببلیو جی، 120 گرام فی 100 لیٹر پانی (پاکستان میں رجسٹرڈ لیبل CIR-196311/2021)۔ آخری سپرے کے 10 دن بعد پھل توڑیں۔',
    "Mango___Bacterial_Canker": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Mango___Cutting_Weevil": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Mango___Die_Back": 'سپرے کی کوئی تصدیق شدہ خوراک نہیں ملی — صرف پرانا تجربہ ہے۔ متاثرہ حصے سے تقریباً 3 انچ نیچے سے کاٹ دیں اور کاپر سپرے کریں۔ سپرے سے پہلے زراعت دفتر سے پوچھیں۔',
    "Mango___Gall_Midge": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Mango___Powdery_Mildew": 'سپرے: سلفر 80% ڈببلیو ڈی جی، 1.875 سے 2.50 کلو گرام فی ہیکٹر، 750 سے 1000 لیٹر پانی میں (پاکستان میں رجسٹرڈ لیبل)۔',
    "Mango___Sooty_Mould": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Orange___Haunglongbing_(Citrus_greening)": 'سٹرس گریننگ کا کوئی علاج نہیں ہے۔ سائلا کیڑے (پھیلانے والا کیڑا) کو کنٹرول کریں، صرف صحت مند نرسری پودے لگائیں، اور بہت بیمار درخت نکال دیں۔ زراعت دفتر سے پوچھیں۔',
    "Pepper,_bell___Bacterial_spot": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Potato___Early_blight": 'سپرے: پروپینیب 500 گرام فی ایکڑ (PARC ہینڈ بک 2018)۔ یا میٹیرام + پائراکلوسٹروبن 300 گرام فی ایکڑ، یا ڈائیفینوکونازول 120–160 ملی لیٹر فی ایکڑ۔',
    "Potato___Late_blight": 'سپرے: اپروویلی کارب + پروپینیب 500 گرام فی ایکڑ (PARC ہینڈ بک 2018)۔ یا مینکوزیب + سائموکسانل 600 گرام فی ایکڑ، کلوروتھالونل + میٹالیکسل 250 گرام فی ایکڑ، یا مینکوزیب 800 گرام فی ایکڑ۔',
    "Rice___Bacterial_blight": 'سپرے: کاپر آکسی کلورائیڈ 250 گرام فی ایکڑ (AARI فیصل آباد بیماری چارٹ)۔',
    "Rice___Brown_spot": 'سپرے: سلفر 1,000 گرام فی ایکڑ (پیکٹ کی ہدایات)۔ یا ڈائیفینوکونازول + پروپیکونازول 120 گرام فی ایکڑ (PARC ہینڈ بک 2018)۔',
    "Rice___Leaf_blast": 'سپرے: ٹرائی سائیکلازول 120 گرام فی ایکڑ (PARC ہینڈ بک 2018)۔ یا ٹیبوکونازول + ٹرائیفلوکسی سٹروبن 65 گرام فی ایکڑ، یا ڈائیفینوکونازول 125 ملی لیٹر فی ایکڑ۔',
    "Sugarcane___Banded_Chlorosis": 'یہ بیماری نہیں، سردی سے نقصان ہے — سپرے کی ضرورت نہیں۔ ہلکے دھبے پودے کو زیادہ نقصان نہیں پہنچاتے۔',
    "Sugarcane___Brown_Rust": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Sugarcane___Brown_Spot": 'اس بیماری کی سرکاری خوراک ابھی چیک نہیں کی گئی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Sugarcane___Grassy_Shoot": 'اس بیماری کا کوئی کیمیائی علاج نہیں ہے۔ بیج لگانے سے پہلے گنے کو 52 ڈگری سینٹی گریڈ گرم پانی میں 18 منٹ بھگوئیں، صحت مند اور بیماری سے پاک بیج استعمال کریں، اور بیمار گچھوں کو نکال کر جلا دیں۔ بیمار فصل کی دوسری فصل نہ رکھیں۔ زراعت دفتر سے پوچھیں۔',
    "Sugarcane___Pokkah_Boeng": 'پتوں پر سپرے کی کوئی تصدیق شدہ خوراک نہیں ملی۔ بیج لگانے سے پہلے گنے کو 52 ڈگری سینٹی گریڈ گرم پانی میں 18 منٹ بھگوئیں اور صحت مند بیج استعمال کریں۔ کیمیائی ڈبونے کے لیے زراعت دفتر سے موجودہ رجسٹرڈ دوا پوچھیں — پرانی دوائیں اب رجسٹرڈ نہ ہوں۔',
    "Sugarcane___Sett_Rot": 'بیج لگانے سے پہلے گنے کو 52 ڈگری سینٹی گریڈ گرم پانی میں 18 منٹ بھگوئیں اور بیماری سے پاک کھیتوں سے صحت مند بیج استعمال کریں۔ کیمیائی ڈبونے کے لیے زراعت دفتر سے موجودہ رجسٹرڈ دوا پوچھیں۔',
    "Sugarcane___Smut": 'بیج لگانے سے پہلے گنے کو 52 ڈگری سینٹی گریڈ گرم پانی میں 18 منٹ بھگوئیں اور صحت مند بیج استعمال کریں۔ سمٹ سے بچاؤ والی اقسام لگائیں، بیمار گچھوں کو باقعدگی سے نکالیں، اور بیمار فصل کی دوسری فصل نہ رکھیں۔ کیمیائی ڈبونے کے لیے زراعت دفتر سے موجودہ رجسٹرڈ دوا پوچھیں۔',
    "Sugarcane___Viral_Disease": 'وائرس کی بیماریوں کا کوئی کیمیائی علاج نہیں ہے۔ صحت مند اور وائرس سے پاک بیج استعمال کریں، بچاؤ والی اقسام لگائیں، بیمار پودے نکالیں، اور وائرس پھیلانے والے تیلوں کو قابو کریں۔ زراعت دفتر سے پوچھیں۔',
    "Sugarcane___Yellow_Leaf": 'اس وائرس کی بیماری کا کوئی کیمیائی علاج نہیں ہے۔ بیماری سے پاک بیج اور بچاؤ والی اقسام استعمال کریں، تیلوں کو قابو کریں، اور پرانے خشک پتے اتار دیں۔ زراعت دفتر سے پوچھیں۔',
    "Tomato___Bacterial_spot": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Tomato___Early_blight": 'سپرے: پروپینیب 500 گرام فی ایکڑ (PARC ہینڈ بک 2018)۔ یا ڈائیفینوکونازول 160 ملی لیٹر فی ایکڑ، یا 0.5 ملی لیٹر فی لیٹر پانی (پیکٹ کی ہدایات)۔',
    "Tomato___Late_blight": 'سپرے: اپروویلی کارب + پروپینیب 500 گرام فی ایکڑ (PARC ہینڈ بک 2018)۔ یا مینکوزیب + سائموکسانل 600 گرام فی ایکڑ، یا کلوروتھالونل + میٹالیکسل 250 گرام فی ایکڑ۔',
    "Tomato___Leaf_Mold": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Tomato___Septoria_leaf_spot": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Wheat___Leaf_rust": 'سپرے: پروپیکونازول 200 ملی لیٹر فی ایکڑ (PARC ہینڈ بک 2018)۔ یا ٹرائیڈیمفون 400 گرام فی ایکڑ۔',
    "Wheat___Powdery_mildew": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Wheat___Septoria": 'اس بیماری کے لیے پاکستان کی کوئی سرکاری خوراک نہیں ملی — سپرے سے پہلے اپنے مقامی زراعت دفتر سے پوچھیں۔',
    "Wheat___Yellow_rust": 'سپرے: ٹیبوکونازول 120 ملی لیٹر فی ایکڑ (PARC ہینڈ بک 2018)۔',
}

DOSAGE_I18N = {
    "en": DOSAGE_EN,
    "ur": DOSAGE_UR,
    "ko": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Tomato___Leaf_Mold': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Tomato___Septoria_leaf_spot': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Corn_(maize)___Common_rust': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Corn_(maize)___Common_rust_': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Pepper,_bell___Bacterial_spot': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Wheat___Powdery_mildew': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Wheat___Septoria': '이 병에 대한 파키스탄 공식 권장량이 없습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Mango___Cutting_Weevil': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Mango___Die_Back': '검증된 살포량이 없습니다. 감염 부위 아래 약 7cm를 잘라내고 구리 살균제를 살포하세요. 살포 전에 지역 농업 사무소에 문의하세요.', 'Mango___Gall_Midge': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Banana___Sigatoka': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Guava___Anthracnose': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Guava___Canker': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Guava___Dot': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Guava___Rust': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Banana___Xanthomonas': '이 병에는 치료제가 없습니다. 병든 줄기를 땅 표면에서 잘라 제거하고, 자를 때마다 도구를 불이나 소독제로 소독하며, 수꽃은 포크 모양 막대로 제거하세요. 깨끗하고 병 없는 심기 재료를 사용하세요. 농업 사무소에 문의하세요.', 'Sugarcane___Banded_Chlorosis': '이것은 병이 아니라 추위로 인한 손상입니다. 살포가 필요 없습니다. 옴은 띠는 식물에 큰 해를 주지 않습니다.', 'Sugarcane___Brown_Spot': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Sugarcane___Brown_Rust': '이 병에 대한 공식 권장량을 아직 확인하지 않았습니다. 살포 전에 지역 농업 사무소에 문의하세요.', 'Sugarcane___Grassy_Shoot': '이 병에는 치료제가 없습니다. 파종 전에 절편을 52°C의 뜨거운 물에 18분간 담그고, 건강한 무병 종자를 사용하며, 병든 포기들을 뽑아 태우세요. 병든 작물의 그루터기는 두지 마세요. 농업 사무소에 문의하세요.', 'Sugarcane___Pokkah_Boeng': '잎 살포량은 검증되지 않았습니다. 파종 전에 절편을 52°C의 뜨거운 물에 18분간 담그고 건강한 절편을 사용하세요. 화학 침지제는 현재 등록된 제품을 농업 사무소에 문의하세요. 오래된 약제는 더 이상 등록되지 않았을 수 있습니다.', 'Sugarcane___Sett_Rot': '파종 전에 절편을 52°C의 뜨거운 물에 18분간 담그고, 병 없는 밭에서 얻은 건강한 절편을 사용하세요. 화학 침지제는 현재 등록된 제품을 농업 사무소에 문의하세요.', 'Sugarcane___Smut': '파종 전에 절편을 52°C의 뜨거운 물에 18분간 담그고 건강한 절편을 사용하세요. 깬부기병 저항성 품종을 심고, 병든 포기를 정기적으로 뽑아내고, 병든 작물의 그루터기는 두지 마세요. 화학 침지제는 현재 등록된 제품을 농업 사무소에 문의하세요.', 'Sugarcane___Viral_Disease': '바이러스병에는 화학 치료제가 없습니다. 건강하고 바이러스 없는 종자를 사용하고, 저항성 품종을 재배하며, 병든 식물을 뽑아내고, 바이러스를 옮기는 진딧이를 방제하세요. 농업 사무소에 문의하세요.', 'Sugarcane___Yellow_Leaf': '이 바이러스병에는 화학 치료제가 없습니다. 무병 종자와 저항성 품종을 사용하고, 진딧이를 방제하며, 마른 잎을 떼어내세요. 농업 사무소에 문의하세요.', 'Cotton___Leaf_curl': '이 바이러스에는 치료제가 없습니다. 매개충(가루이)을 방제하고, 잡초와 병든 식물을 제거하며, 저항성 품종을 사용하세요. 농업 사무소에 문의하세요.', 'Orange___Haunglongbing_(Citrus_greening)': '감귤 녹화병에는 치료제가 없습니다. 매개충(감귤나무이)을 방제하고, 건강한 묘목만 심으며, 심하게 병든 나무는 제거하세요. 농업 사무소에 문의하세요.'},
    "zh": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Tomato___Leaf_Mold': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Tomato___Septoria_leaf_spot': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Corn_(maize)___Common_rust': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Corn_(maize)___Common_rust_': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Pepper,_bell___Bacterial_spot': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Wheat___Powdery_mildew': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Wheat___Septoria': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Cutting_Weevil': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Die_Back': '尚未核实喷药剂量——仅有旧试验。请在感染部位下方约7厘米处修剪，并喷洒铜制剂。喷药前请咨询当地农业部门。', 'Mango___Gall_Midge': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Banana___Sigatoka': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Anthracnose': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Canker': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Dot': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Rust': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Banana___Xanthomonas': '这种病没有化学治疗方法。请在地面处切除并移除病茎，每次切割前用火或消毒剂清洁工具，用叉形木棍去除雄花芽。使用干净无病的种植材料。请咨询当地农业部门。', 'Sugarcane___Banded_Chlorosis': '这是冻害，不是病害——无需喷药。浅色条纹不会严重损害植株。', 'Sugarcane___Brown_Spot': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Sugarcane___Brown_Rust': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Sugarcane___Grassy_Shoot': '这种病没有化学治疗方法。播种前将种茎浸泡在52°C热水中18分钟，使用健康无病的种子，拔除并烧毁病丛。不要保留病株的宿根。请咨询当地农业部门。', 'Sugarcane___Pokkah_Boeng': '尚未核实叶面喷药剂量。播种前将种茎浸泡在52°C热水中18分钟，并使用健康种茎。化学浸种请向当地农业部门咨询当前登记的产品——旧药可能已不再登记。', 'Sugarcane___Sett_Rot': '播种前将种茎浸泡在52°C热水中18分钟，并使用来自无病田块的健康种茎。化学浸种请向当地农业部门咨询当前登记的产品。', 'Sugarcane___Smut': '播种前将种茎浸泡在52°C热水中18分钟，并使用健康种茎。种植抗黑穗病品种，定期拔除病丛，不要保留病株的宿根。化学浸种请向当地农业部门咨询当前登记的产品。', 'Sugarcane___Viral_Disease': '病毒病没有化学治疗方法。请使用健康无病毒的种子，种植抗病品种，拔除病株，并防治传播病毒的蚜虫。请咨询当地农业部门。', 'Sugarcane___Yellow_Leaf': '这种病毒病没有化学治疗方法。请使用无病种子和抗病品种，防治蚜虫，并剥除老干叶。请咨询当地农业部门。', 'Cotton___Leaf_curl': '这种病毒没有化学治疗方法。请防治传播它的粉虱，清除杂草和病株，并使用抗病品种。请咨询当地农业部门。', 'Orange___Haunglongbing_(Citrus_greening)': '柑橘黄龙病无法治愈。请防治传播它的木虱，只种植健康的苗木，并移除严重病树。请咨询当地农业部门。'},
    "hi": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Tomato___Leaf_Mold': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Tomato___Septoria_leaf_spot': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Corn_(maize)___Common_rust': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Corn_(maize)___Common_rust_': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Pepper,_bell___Bacterial_spot': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Wheat___Powdery_mildew': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Wheat___Septoria': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Cutting_Weevil': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Die_Back': 'छिड़काव की कोई खुराक जाँची नहीं गई है — सिर्फ़ एक पुराना परीक्षण है। संक्रमित हिस्से से लगभग 7 सेमी नीचे से छँटाई करें और ताँबे का छिड़काव करें। छिड़काव से पहले स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Gall_Midge': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Banana___Sigatoka': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Anthracnose': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Canker': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Dot': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Rust': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Banana___Xanthomonas': 'इस बीमारी का कोई रासायनिक इलाज नहीं है। बीमार तना ज़मीन के स्तर पर काटकर हटाएँ, हर कटाई से पहले काटने के औज़ार आग या कीटाणुनाशक से साफ़ करें, और नर कली को काँटेदार छड़ी से हटाएँ। साफ़, रोग-मुक्त रोपण सामग्री इस्तेमाल करें। कृषि कार्यालय से पूछें।', 'Sugarcane___Banded_Chlorosis': 'यह ठंड से नुकसान है, बीमारी नहीं — छिड़काव की ज़रूरत नहीं। हल्की धारियाँ पौधे को गंभीर नुकसान नहीं पहुँचातीं।', 'Sugarcane___Brown_Spot': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Sugarcane___Brown_Rust': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Sugarcane___Grassy_Shoot': 'इस बीमारी का कोई रासायनिक इलाज नहीं है। रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ, स्वस्थ रोग-मुक्त बीज इस्तेमाल करें, और बीमार झुंड उखाड़कर जला दें। बीमार फ़सल की जड़ें न रखें। कृषि कार्यालय से पूछें।', 'Sugarcane___Pokkah_Boeng': 'पत्ती छिड़काव की कोई खुराक जाँची नहीं गई है। रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ और स्वस्थ टुकड़े इस्तेमाल करें। टुकड़ों के रासायनिक उपचार के लिए कृषि कार्यालय से अभी पंजीकृत उत्पाद के बारे में पूछें — पुराने उत्पाद अब पंजीकृत नहीं हो सकते।', 'Sugarcane___Sett_Rot': 'रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ और रोग-मुक्त खेतों से स्वस्थ टुकड़े इस्तेमाल करें। टुकड़ों के रासायनिक उपचार के लिए कृषि कार्यालय से अभी पंजीकृत उत्पाद के बारे में पूछें।', 'Sugarcane___Smut': 'रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ और स्वस्थ टुकड़े इस्तेमाल करें। कंडुआ-रोधी किस्में लगाएँ, बीमार झुंड नियमित रूप से उखाड़ें, और बीमार फ़सल की जड़ें न रखें। टुकड़ों के रासायनिक उपचार के लिए कृषि कार्यालय से अभी पंजीकृत उत्पाद के बारे में पूछें।', 'Sugarcane___Viral_Disease': 'विषाणु रोगों का कोई रासायनिक इलाज नहीं है। स्वस्थ, विषाणु-मुक्त बीज इस्तेमाल करें, प्रतिरोधी किस्में उगाएँ, बीमार पौधे हटाएँ, और विषाणु फैलाने वाले माहू नियंत्रित करें। कृषि कार्यालय से पूछें।', 'Sugarcane___Yellow_Leaf': 'इस विषाणु रोग का कोई रासायनिक इलाज नहीं है। रोग-मुक्त बीज और प्रतिरोधी किस्में इस्तेमाल करें, माहू नियंत्रित करें, और पुराने सूखे पत्ते हटाएँ। कृषि कार्यालय से पूछें।', 'Cotton___Leaf_curl': 'इस विषाणु का कोई रासायनिक इलाज नहीं है। सफ़ेद मक्खी (फैलाने वाला कीट) नियंत्रित करें, खरपतवार और बीमार पौधे हटाएँ, और प्रतिरोधी किस्में इस्तेमाल करें। कृषि कार्यालय से पूछें।', 'Orange___Haunglongbing_(Citrus_greening)': 'सिट्रस ग्रीनिंग का कोई इलाज नहीं है। फैलाने वाले साइलिड कीट नियंत्रित करें, सिर्फ़ स्वस्थ पेड़ लगाएँ, और बहुत बीमार पेड़ हटाएँ। कृषि कार्यालय से पूछें।'},
    "bn": {'Banana___Sigatoka': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Banana___Xanthomonas': 'এই রোগের কোনো রাসায়নিক চিকিৎসা নেই। অসুস্থ কাণ্ড মাটির স্তরে কেটে সরিয়ে ফেলুন, প্রতিটি কাটার আগে কাটার যন্ত্র আগুন বা জীবাণুনাশক দিয়ে পরিষ্কার করুন এবং কাঁটাযুক্ত লাঠি দিয়ে পুরুষ কুঁড়ি সরিয়ে ফেলুন। পরিষ্কার, রোগমুক্ত রোপণ উপাদান ব্যবহার করুন। কৃষি অফিসে জিজ্ঞেস করুন।', 'Corn_(maize)___Common_rust_': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Cotton___Leaf_curl': 'এই ভাইরাসের কোনো রাসায়নিক চিকিৎসা নেই। সাদা মাছি (যে পোকা এটি ছড়ায়) নিয়ন্ত্রণ করুন, আগাছা ও অসুস্থ গাছ সরিয়ে ফেলুন এবং প্রতিরোধী জাত ব্যবহার করুন। কৃষি অফিসে জিজ্ঞেস করুন।', 'Guava___Anthracnose': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Guava___Canker': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Guava___Dot': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Guava___Rust': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Mango___Cutting_Weevil': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Mango___Die_Back': 'স্প্রের কোনো ডোজ যাচাই করা হয়নি — শুধু একটি পুরনো পরীক্ষা আছে। আক্রান্ত অংশের প্রায় ৩ ইঞ্চি নিচে ছাঁটাই করুন এবং তামার স্প্রে দিন। ছিটানোর আগে কৃষি অফিসে জিজ্ঞেস করুন।', 'Mango___Gall_Midge': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Orange___Haunglongbing_(Citrus_greening)': 'সাইট্রাস গ্রিনিংয়ের কোনো চিকিৎসা নেই। যে সাইলিড পোকা এটি ছড়ায় তা নিয়ন্ত্রণ করুন, শুধু সুস্থ নার্সারির গাছ লাগান এবং খুব অসুস্থ গাছগুলো তুলে ফেলুন। কৃষি অফিসে জিজ্ঞেস করুন।', 'Pepper,_bell___Bacterial_spot': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Sugarcane___Banded_Chlorosis': 'এটি ঠান্ডায় ক্ষতি, রোগ নয় — স্প্রের প্রয়োজন নেই। ফ্যাকাশে ডোরাগুলো গাছের মারাত্মক ক্ষতি করে না।', 'Sugarcane___Brown_Rust': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Sugarcane___Brown_Spot': 'এই রোগের জন্য এখনো কোনো সরকারি ডোজ যাচাই করা হয়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Sugarcane___Grassy_Shoot': 'এই রোগের কোনো রাসায়নিক চিকিৎসা নেই। বোনার আগে চারাগুলো ৫২°সে গরম পানিতে ১৮ মিনিট ভিজিয়ে রাখুন, সুস্থ রোগমুক্ত বীজ ব্যবহার করুন এবং অসুস্থ ঝোপ উপড়ে পুড়িয়ে ফেলুন। অসুস্থ ফসলের মূল রাখবেন না। কৃষি অফিসে জিজ্ঞেস করুন।', 'Sugarcane___Pokkah_Boeng': 'পাতায় স্প্রের কোনো ডোজ যাচাই করা হয়নি। বোনার আগে চারাগুলো ৫২°সে গরম পানিতে ১৮ মিনিট ভিজিয়ে রাখুন এবং সুস্থ চারা ব্যবহার করুন। চারার রাসায়নিক শোধনের জন্য কৃষি অফিসে বর্তমানে নিবন্ধিত পণ্য সম্পর্কে জিজ্ঞেস করুন — পুরনো রাসায়নিক আর নিবন্ধিত নাও থাকতে পারে।', 'Sugarcane___Sett_Rot': 'বোনার আগে চারাগুলো ৫২°সে গরম পানিতে ১৮ মিনিট ভিজিয়ে রাখুন এবং রোগমুক্ত মাঠ থেকে সুস্থ চারা ব্যবহার করুন। চারার রাসায়নিক শোধনের জন্য কৃষি অফিসে বর্তমানে নিবন্ধিত পণ্য সম্পর্কে জিজ্ঞেস করুন।', 'Sugarcane___Smut': 'বোনার আগে চারাগুলো ৫২°সে গরম পানিতে ১৮ মিনিট ভিজিয়ে রাখুন এবং সুস্থ চারা ব্যবহার করুন। স্মাট প্রতিরোধী জাত লাগান, অসুস্থ ঝোপ নিয়মিত উপড়ে ফেলুন এবং অসুস্থ ফসলের মূল রাখবেন না। চারার রাসায়নিক শোধনের জন্য কৃষি অফিসে বর্তমানে নিবন্ধিত পণ্য সম্পর্কে জিজ্ঞেস করুন।', 'Sugarcane___Viral_Disease': 'ভাইরাস রোগের কোনো রাসায়নিক চিকিৎসা নেই। সুস্থ, ভাইরাসমুক্ত বীজ ব্যবহার করুন, প্রতিরোধী জাত চাষ করুন, অসুস্থ গাছগুলো তুলে ফেলুন এবং ভাইরাস ছড়ানো জাব পোকা নিয়ন্ত্রণ করুন। কৃষি অফিসে জিজ্ঞেস করুন।', 'Sugarcane___Yellow_Leaf': 'এই ভাইরাস রোগের কোনো রাসায়নিক চিকিৎসা নেই। রোগমুক্ত বীজ ও প্রতিরোধী জাত ব্যবহার করুন, জাব পোকা নিয়ন্ত্রণ করুন এবং পুরনো শুকনো পাতাগুলো ছিঁড়ে ফেলুন। কৃষি অফিসে জিজ্ঞেস করুন।', 'Tomato___Bacterial_spot': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Tomato___Leaf_Mold': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Tomato___Septoria_leaf_spot': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Corn_(maize)___Common_rust': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Powdery_mildew': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Wheat___Septoria': 'এই রোগের জন্য পাকিস্তানের কোনো সরকারি ডোজ পাওয়া যায়নি — ছিটানোর আগে আপনার স্থানীয় কৃষি অফিসে জিজ্ঞেস করুন।', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).'},
    "es": {'Banana___Sigatoka': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Banana___Xanthomonas': 'No hay cura química para esta enfermedad. Corte y retire el tallo enfermo al nivel del suelo, limpie sus herramientas de corte con fuego o desinfectante antes de cada corte, y retire el brote masculino con un palo bifurcado. Use material de plantación limpio y libre de enfermedades. Pregunte a su oficina de agricultura.', 'Corn_(maize)___Common_rust_': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Cotton___Leaf_curl': 'No hay cura química para este virus. Controle la mosca blanca (el insecto que lo propaga), quite las malas hierbas y las plantas enfermas, y use variedades resistentes. Pregunte a su oficina de agricultura.', 'Guava___Anthracnose': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Guava___Canker': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Guava___Dot': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Guava___Rust': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Mango___Cutting_Weevil': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Mango___Die_Back': 'No se ha verificado ninguna dosis de rociado — solo existe un ensayo antiguo. Pode unas 3 pulgadas por debajo de la parte infectada y aplique rociados de cobre. Pregunte a su oficina de agricultura antes de rociar.', 'Mango___Gall_Midge': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Orange___Haunglongbing_(Citrus_greening)': 'No hay cura para el enverdecimiento de los cítricos. Controle el insecto psílido que lo propaga, plante solo árboles sanos de vivero y quite los árboles muy enfermos. Pregunte a su oficina de agricultura.', 'Pepper,_bell___Bacterial_spot': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Sugarcane___Banded_Chlorosis': 'Esto es un daño por frío, no una enfermedad — no es necesario rociar. Las bandas pálidas no dañan gravemente la planta.', 'Sugarcane___Brown_Rust': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Sugarcane___Brown_Spot': 'Aún no se ha verificado ninguna dosis oficial para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Sugarcane___Grassy_Shoot': 'No hay cura química para esta enfermedad. Sumerja los esquejes en agua caliente a 52 °C durante 18 minutos antes de sembrar, use semilla sana y libre de enfermedades, y arranque y queme los macollos enfermos. No conserve el retoño de un cultivo enfermo. Pregunte a su oficina de agricultura.', 'Sugarcane___Pokkah_Boeng': 'No se ha verificado ninguna dosis de rociado foliar. Antes de sembrar, sumerja los esquejes en agua caliente a 52 °C durante 18 minutos y use esquejes sanos. Para el tratamiento químico de los esquejes, pregunte a su oficina de agricultura por el producto registrado actualmente — es posible que los productos antiguos ya no estén registrados.', 'Sugarcane___Sett_Rot': 'Antes de sembrar, sumerja los esquejes en agua caliente a 52 °C durante 18 minutos y use esquejes sanos de campos libres de enfermedades. Para el tratamiento químico de los esquejes, pregunte a su oficina de agricultura por el producto registrado actualmente.', 'Sugarcane___Smut': 'Antes de sembrar, sumerja los esquejes en agua caliente a 52 °C durante 18 minutos y use esquejes sanos. Plante variedades resistentes al carbón, arranque los macollos enfermos con regularidad y no conserve el retoño de un cultivo enfermo. Para el tratamiento químico de los esquejes, pregunte a su oficina de agricultura por el producto registrado actualmente.', 'Sugarcane___Viral_Disease': 'No hay cura química para las enfermedades virales. Use semilla sana y libre de virus, cultive variedades resistentes, arranque las plantas enfermas y controle los pulgones que propagan el virus. Pregunte a su oficina de agricultura.', 'Sugarcane___Yellow_Leaf': 'No hay cura química para esta enfermedad viral. Use semilla libre de enfermedades y variedades resistentes, controle los pulgones y quite las hojas viejas y secas. Pregunte a su oficina de agricultura.', 'Tomato___Bacterial_spot': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Tomato___Leaf_Mold': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Tomato___Septoria_leaf_spot': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Corn_(maize)___Common_rust': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Powdery_mildew': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Wheat___Septoria': 'No se encontró ninguna dosis oficial de Pakistán para esta enfermedad — pregunte a su oficina local de agricultura antes de rociar.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).'},
}

SAFETY_TEXT = {
    "en": 'Safety: wear gloves and a mask, do not spray in strong wind or before rain, keep children and animals away. Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "hi": 'सुरक्षा: दस्ताने और मास्क पहनें, तेज़ हवा में या बारिश से पहले छिड़काव न करें, बच्चों और जानवरों को दूर रखें। Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "bn": 'নিরাপত্তা: গ্লাভস ও মাস্ক পরুন, প্রবল বাতাসে বা বৃষ্টির আগে ছিটাবেন না, শিশু ও পশুদের দূরে রাখুন। Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "es": 'Seguridad: use guantes y mascarilla, no rocíe con viento fuerte o antes de la lluvia, mantenga alejados a los niños y a los animales. Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "ko": '안전: 장갑과 마스크를 착용하고, 강한 바람이나 비가 오기 전에는 뿌리지 마세요. 어린이와 동물을 멀리 두세요. Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "ur": 'احتیاط: دستانے اور ماسک پہنیں، تیز ہوا میں یا بارش سے پہلے سپرے نہ کریں، بچوں اور جانوروں کو دور رکھیں۔ خوراکیں PARC ہینڈ بک 2018 / AARI چارٹ / پاکستان پیکٹ لیبل سے لی گئی ہیں — اگر آپ کے پیکٹ پر خوراک مختلف لکھی ہو تو پیکٹ کی ہدایات اور اپنے مقامی زراعت دفتر کی بات مانیں۔',
    "zh": '安全：请戴手套和口罩，大风或雨前不要喷药，让儿童和动物远离。Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
}


def get_ui_text(lang):
    """UI strings for a language code; English if unknown."""
    return UI_TEXT.get(lang, UI_TEXT["en"])


def get_display_name(lang, class_key):
    """Translated display name for one class; English if missing."""
    return DISPLAY_NAME_I18N.get(lang, DISPLAY_NAME_I18N["en"]).get(
        class_key, DISPLAY_NAME.get(class_key, class_key)
    )


def get_advice(lang, class_key):
    """Translated advice for one class; English if missing.

    A dosage line is appended for disease classes (never for healthy
    classes). Doses come only from official Pakistan guidance (PARC
    Handbook 2018, AARI Faisalabad chart and papers, Mango Research
    Institute Multan, Pakistan product labels). Where no chemical cure
    exists, the line gives the official management instead (Bioversity /
    CGIAR for banana wilt, AARI for sugarcane viruses).
    Where no official dose was found, the line says to ask the local
    agriculture office instead. A safety line is appended with every dose.
    """
    base = ADVICE_I18N.get(lang, ADVICE_I18N["en"]).get(
        class_key, ADVICE.get(class_key, "")
    )
    dose = DOSAGE_I18N.get(lang, DOSAGE_I18N["en"]).get(class_key)
    if not dose:
        return base
    safety = SAFETY_TEXT.get(lang, SAFETY_TEXT["en"])
    return base + "\n\n" + dose + "\n" + safety
