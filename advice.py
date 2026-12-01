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
    "ko": "한국어 (Korean)",
    "it": "Italiano (Italian)",
    "de": "Deutsch (German)",
    "zh": "中文 (Chinese - Simplified)",
    "hi": "हिन्दी (Hindi)",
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
    "it": {
        "title": "Fasal Doctor - Controllo delle malattie delle colture",
        "subtitle": "Scatta una foto chiara di UNA foglia (pomodoro, patata, mais, peperone, grano, riso, cotone, arancia, mango, banana, canna da zucchero o guava) e caricala. L'app ti dirà la malattia e un consiglio semplice.",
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
        "how_to_title": "\U0001f4d6 Come usare questa app",
        "how_to": (
            "**1. Scegli UNA foglia malata** \u2014 pomodoro, patata, mais, peperone, grano, riso, cotone, arancia, mango, banana, canna da zucchero o guava.\n"
            "**2. Scatta una foto chiara** della foglia alla luce del giorno, da "
            "vicino, con tutta la foglia nella foto.\n"
            "**3. Tocca Carica** e scegli la foto.\n"
            "**4. Leggi il risultato** \u2014 l'app ti dice la malattia, quanto \u00e8 "
            "sicura e cosa fare."
        ),
        "how_to_tips": (
            "\U0001f4a1 Consigli: una sola foglia per foto, non tutta la pianta. Scatta "
            "la foto alla luce del giorno. Per il grano, fotografa una singola "
            "foglia da vicino \u2014 le foto del campo da lontano non funzionano bene."
        ),
        "about": (
            "Gratis per gli agricoltori \u2022 Controlla 52 malattie in 12 colture \u2022 "
            "Creata da Eizaz Sajid"
        ),
    },
    "de": {
        "title": "Fasal Doctor - Prüfung auf Pflanzenkrankheiten",
        "subtitle": "Machen Sie ein klares Foto von EINEM Blatt (Tomate, Kartoffel, Mais, Paprika, Weizen, Reis, Baumwolle, Orange, Mango, Banane, Zuckerrohr oder Guave) und laden Sie es hoch. Die App nennt Ihnen die Krankheit und einen einfachen Rat.",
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
        "how_to_title": "\U0001f4d6 So benutzen Sie diese App",
        "how_to": (
            "**1. W\u00e4hlen Sie EIN krankes Blatt** \u2014 Tomate, Kartoffel, Mais, Paprika, Weizen, Reis, Baumwolle, Orange, Mango, Bananen, Zuckerrohr oder Guave.\n"
            "**2. Machen Sie ein klares Foto** des Blattes bei Tageslicht, aus "
            "der N\u00e4he, mit dem ganzen Blatt im Bild.\n"
            "**3. Tippen Sie auf Hochladen** und w\u00e4hlen Sie das Foto.\n"
            "**4. Lesen Sie das Ergebnis** \u2014 die App nennt die Krankheit, wie "
            "sicher sie ist und was zu tun ist."
        ),
        "how_to_tips": (
            "\U0001f4a1 Tipps: ein Blatt pro Foto, nicht die ganze Pflanze. "
            "Fotografieren Sie bei Tageslicht. F\u00fcr Weizen: ein einzelnes Blatt "
            "aus der N\u00e4he fotografieren \u2014 Feldaufnahmen aus der Ferne "
            "funktionieren nicht gut."
        ),
        "about": (
            "Kostenlos f\u00fcr Landwirte \u2022 Pr\u00fcft 52 Krankheiten in 12 Kulturen \u2022 "
            "Erstellt von Eizaz Sajid"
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


    "Banana___Sigatoka": 'Banana - Sigatoka (Banana - Sigatoka)',
    "Banana___Xanthomonas": 'Banana - Appassimento batterico (Banana - Xanthomonas Wilt)',
    "Banana___healthy": 'Banana - Sana (Banana - Healthy)',
    "Mango___Anthracnose": 'Mango - Antracnosi (Mango - Anthracnose)',
    "Mango___Bacterial_Canker": 'Mango - Cancro batterico (Mango - Bacterial Canker)',
    "Mango___Cutting_Weevil": 'Mango - Punteruolo (Mango - Cutting Weevil)',
    "Mango___Die_Back": 'Mango - Disseccamento (Mango - Die Back)',
    "Mango___Gall_Midge": 'Mango - Moscerino delle galle (Mango - Gall Midge)',
    "Mango___Healthy": 'Mango - Sana (Mango - Healthy)',
    "Mango___Powdery_Mildew": 'Mango - Oidio (Mango - Powdery Mildew)',
    "Mango___Sooty_Mould": 'Mango - Fumaggine (Mango - Sooty Mould)',
    "Orange___Haunglongbing_(Citrus_greening)": 'Arancia - Greening degli agrumi (Orange - Citrus Greening)',
    "Sugarcane___Banded_Chlorosis": 'Canna da zucchero - Clorosi a bande (Sugarcane - Banded Chlorosis)',
    "Sugarcane___Brown_Rust": 'Canna da zucchero - Ruggine bruna (Sugarcane - Brown Rust)',
    "Sugarcane___Brown_Spot": 'Canna da zucchero - Macchia bruna (Sugarcane - Brown Spot)',
    "Sugarcane___Grassy_Shoot": 'Canna da zucchero - Germoglio erboso (Sugarcane - Grassy Shoot)',
    "Sugarcane___Healthy": 'Canna da zucchero - Sana (Sugarcane - Healthy)',
    "Sugarcane___Pokkah_Boeng": 'Canna da zucchero - Pokkah boeng (Sugarcane - Pokkah Boeng)',
    "Sugarcane___Sett_Rot": 'Canna da zucchero - Marciume del seme (Sugarcane - Sett Rot)',
    "Sugarcane___Smut": 'Canna da zucchero - Carbone (Sugarcane - Smut)',
    "Sugarcane___Viral_Disease": 'Canna da zucchero - Malattia virale (Sugarcane - Viral Disease)',
    "Sugarcane___Yellow_Leaf": 'Canna da zucchero - Ingiallimento fogliare (Sugarcane - Yellow Leaf)',
    "Guava___Anthracnose": 'Guava - Antracnosi',
    "Guava___Canker": 'Guava - Cancro',
    "Guava___Dot": 'Guava - Macchie',
    "Guava___Rust": 'Guava - Ruggine',
    "Guava___healthy": 'Guava - Sana',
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


    "Banana___Sigatoka": 'Banane - Sigatoka (Banana - Sigatoka)',
    "Banana___Xanthomonas": 'Banane - Bakterienwelke (Banana - Xanthomonas Wilt)',
    "Banana___healthy": 'Banane - Gesund (Banana - Healthy)',
    "Mango___Anthracnose": 'Mango - Anthraknose (Mango - Anthracnose)',
    "Mango___Bacterial_Canker": 'Mango - Bakterienkrebs (Mango - Bacterial Canker)',
    "Mango___Cutting_Weevil": 'Mango - Rüsselkäfer (Mango - Cutting Weevil)',
    "Mango___Die_Back": 'Mango - Zweigsterben (Mango - Die Back)',
    "Mango___Gall_Midge": 'Mango - Gallmücke (Mango - Gall Midge)',
    "Mango___Healthy": 'Mango - Gesund (Mango - Healthy)',
    "Mango___Powdery_Mildew": 'Mango - Mehltau (Mango - Powdery Mildew)',
    "Mango___Sooty_Mould": 'Mango - Rußtau (Mango - Sooty Mould)',
    "Orange___Haunglongbing_(Citrus_greening)": 'Orange - Citrus-Greening (Orange - Citrus Greening)',
    "Sugarcane___Banded_Chlorosis": 'Zuckerrohr - Bänderchlorose (Sugarcane - Banded Chlorosis)',
    "Sugarcane___Brown_Rust": 'Zuckerrohr - Braunrost (Sugarcane - Brown Rust)',
    "Sugarcane___Brown_Spot": 'Zuckerrohr - Braunfleckenkrankheit (Sugarcane - Brown Spot)',
    "Sugarcane___Grassy_Shoot": 'Zuckerrohr - Grasstriebkrankheit (Sugarcane - Grassy Shoot)',
    "Sugarcane___Healthy": 'Zuckerrohr - Gesund (Sugarcane - Healthy)',
    "Sugarcane___Pokkah_Boeng": 'Zuckerrohr - Pokkah Boeng (Sugarcane - Pokkah Boeng)',
    "Sugarcane___Sett_Rot": 'Zuckerrohr - Setzlingsfäule (Sugarcane - Sett Rot)',
    "Sugarcane___Smut": 'Zuckerrohr - Brand (Sugarcane - Smut)',
    "Sugarcane___Viral_Disease": 'Zuckerrohr - Viruskrankheit (Sugarcane - Viral Disease)',
    "Sugarcane___Yellow_Leaf": 'Zuckerrohr - Gelbblattkrankheit (Sugarcane - Yellow Leaf)',
    "Guava___Anthracnose": 'Guave - Anthracnose',
    "Guava___Canker": 'Guave - Krebs',
    "Guava___Dot": 'Guave - Flecken',
    "Guava___Rust": 'Guave - Rost',
    "Guava___healthy": 'Guave - Gesund',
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
            "la mosca bianca e la prossima volta usa semi resistenti. Chiedi all'ufficio agricolo."
        ),
        "Cotton___healthy": (
            "La tua foglia di cotone sembra sana. Annaffiala bene, dalle sole e "
            "controlla le foglie ogni settimana."
        ),


    "Banana___Sigatoka": (
        "Sigatoka (un fungo). Striature gialle che diventano macchie brune con centro "
        "grigio. Rimuovi le foglie molto malate. Lascia circolare l'aria. Uno spray "
        "fungicida può aiutare se lo consiglia l'ufficio agricolo."
    ),
    "Banana___Xanthomonas": (
        "Appassimento batterico — molto grave. Le foglie ingialliscono e appassiscono "
        "e la pianta può morire. Rimuovi e distruggi subito le piante malate. Non "
        "condividere gli attrezzi tra piante senza pulirli. Chiedi oggi stesso "
        "all'ufficio agricolo."
    ),
    "Banana___healthy": (
        "La tua foglia di banana sembra sana. Annaffia bene, dai luce del sole e "
        "controlla le foglie ogni settimana."
    ),
    "Mango___Anthracnose": (
        "Antracnosi (un fungo). Macchie nere su foglie, fiori e frutti. Rimuovi le "
        "foglie malate e i frutti caduti. Lascia circolare l'aria. Uno spray "
        "fungicida può aiutare se lo consiglia l'ufficio agricolo."
    ),
    "Mango___Bacterial_Canker": (
        "Cancro batterico. Macchie scure e crepe su foglie, rami e frutti. Taglia i "
        "rami malati e distruggili. Non lavorare sugli alberi bagnati. Uno spray a "
        "base di rame può aiutare se lo consiglia l'ufficio agricolo."
    ),
    "Mango___Cutting_Weevil": (
        "Punteruolo (un insetto). Taglia le foglie giovani e i germogli. Raccogli e "
        "distruggi le foglie cadute e i germogli tagliati. Tieni pulito il frutteto. "
        "Chiedi all'ufficio agricolo quale spray usare."
    ),
    "Mango___Die_Back": (
        "Disseccamento (un fungo). Le punte dei rami si seccano dall'alto verso il "
        "basso. Taglia i rami secchi ben sotto la parte malata e distruggili. "
        "Mantieni l'albero sano con acqua e nutrimento. Uno spray fungicida può "
        "aiutare se necessario."
    ),
    "Mango___Gall_Midge": (
        "Moscerino delle galle (una piccola mosca). Piccole escrescenze su foglie e "
        "fiori. Rimuovi le foglie con le galle e distruggile. Tieni pulito il "
        "frutteto. Chiedi all'ufficio agricolo quale spray usare."
    ),
    "Mango___Healthy": (
        "La tua foglia di mango sembra sana. Annaffia bene, dai luce del sole e "
        "controlla le foglie ogni settimana."
    ),
    "Mango___Powdery_Mildew": (
        "Oidio (un fungo). Macchie bianche e polverose su foglie e fiori. I fiori "
        "possono cadere e i frutti non allegare. Dai aria e sole. Uno spray fungicida "
        "può aiutare se lo consiglia l'ufficio agricolo."
    ),
    "Mango___Sooty_Mould": (
        "Fumaggine (un fungo nero che cresce sulla melata degli insetti). "
        "Rivestimento nero sulle foglie. Controlla prima gli insetti succhiatori, poi "
        "lava le foglie. Chiedi all'ufficio agricolo."
    ),
    "Orange___Haunglongbing_(Citrus_greening)": (
        "Greening degli agrumi (huanglongbing) — una grave malattia batterica diffusa "
        "da un piccolo insetto (psilla). Le foglie ingialliscono a chiazze e i frutti "
        "restano piccoli e amari. Non esiste una cura. Rimuovi gli alberi molto "
        "malati, controlla la psilla e pianta solo alberi sani da vivaio. Chiedi "
        "all'ufficio agricolo."
    ),
    "Sugarcane___Banded_Chlorosis": (
        "Clorosi a bande. Bande giallo pallido sulle foglie. Spesso è causata da "
        "stress climatico o carenze nutritive, non da un'infezione. Dai fertilizzante "
        "equilibrato e acqua. Se si diffonde, chiedi all'ufficio agricolo."
    ),
    "Sugarcane___Brown_Rust": (
        "Ruggine bruna (un fungo). Piccole macchie arancioni-brune sulle foglie. Si "
        "diffonde con il caldo e l'umidità. Rimuovi le foglie molto malate. Uno spray "
        "fungicida può aiutare se lo consiglia l'ufficio agricolo. La prossima "
        "stagione usa una varietà resistente."
    ),
    "Sugarcane___Brown_Spot": (
        "Macchia bruna (un fungo). Piccole macchie brune rotonde sulle foglie. "
        "Rimuovi le foglie molto malate. Usa semi sani e non piantare la canna ogni "
        "anno nello stesso campo. Uno spray fungicida può aiutare se lo consiglia "
        "l'ufficio agricolo."
    ),
    "Sugarcane___Grassy_Shoot": (
        "Germoglio erboso. Crescono molti sottili germogli simili all'erba invece di "
        "una canna normale. Non esiste uno spray curativo. Rimuovi e distruggi subito "
        "le piante malate e usa semi sani. Chiedi all'ufficio agricolo."
    ),
    "Sugarcane___Healthy": (
        "La tua foglia di canna da zucchero sembra sana. Annaffia bene, dai luce del "
        "sole e controlla le foglie ogni settimana."
    ),
    "Sugarcane___Pokkah_Boeng": (
        "Pokkah boeng (un fungo). Le foglie giovani si attorcigliano e la parte "
        "superiore della canna può marcire. Rimuovi le parti superiori malate. Non "
        "usare troppo fertilizzante azotato. Uno spray fungicida può aiutare se lo "
        "consiglia l'ufficio agricolo."
    ),
    "Sugarcane___Sett_Rot": (
        "Marciume del seme (un fungo). Il pezzo di canna piantato marcisce e non "
        "germoglia. Usa semi sani e trattali prima della semina, come consiglia "
        "l'ufficio agricolo. Non piantare in campi allagati."
    ),
    "Sugarcane___Smut": (
        "Carbone (un fungo). Una lunga frusta nera cresce dalla cima della canna. "
        "Tagliala subito e distruggila — non lasciare che la polvere nera si "
        "diffonda. Usa semi sani e una varietà resistente. Chiedi all'ufficio "
        "agricolo."
    ),
    "Sugarcane___Viral_Disease": (
        "Malattia virale (tipo mosaico). Motivi giallo-verdi a mosaico sulle foglie e "
        "crescita stentata. Non esiste uno spray curativo. Rimuovi le piante malate e "
        "usa semi sani e privi di malattie. Controlla gli insetti succhiatori. Chiedi "
        "all'ufficio agricolo."
    ),
    "Sugarcane___Yellow_Leaf": (
        "Ingiallimento fogliare. Le foglie ingialliscono dalla punta, a partire dalle "
        "più vecchie. Spesso è legato a un virus e agli afidi. Rimuovi le piante "
        "molto malate e controlla gli afidi. Chiedi all'ufficio agricolo."
    ),
    "Guava___Anthracnose": (
        "Antracnosi (un fungo). Piccole macchie nere sulle foglie e sui frutti. Rimuovi le foglie malate e i frutti caduti. Dai aria e sole all'albero. Uno spray fungicida può aiutare se l'ufficio agricolo lo consiglia."
    ),
    "Guava___Canker": (
        "Cancro. Macchie marroni sollevate e ruvide sulle foglie. Rimuovi le foglie malate. Dai aria e sole all'albero. Uno spray a base di rame può aiutare se l'ufficio agricolo lo consiglia."
    ),
    "Guava___Dot": (
        "Macchie sulle foglie. Piccoli punti rotondi verde-grigi sulle foglie. Di solito è una malattia lieve. Rimuovi le foglie malate, dai aria e sole all'albero e migliora il drenaggio così le foglie si asciugano in fretta."
    ),
    "Guava___Rust": (
        "Ruggine. Macchie arancioni-rosse sulle foglie. Di solito è lieve sugli alberi sani. Rimuovi le foglie malate, dai aria e sole all'albero e non lasciare le foglie bagnate."
    ),
    "Guava___healthy": (
        "La tua foglia di guava sembra sana. Annaffia il terreno, dalle sole e controlla le foglie ogni settimana."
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
            "Mal resistentes Saatgut. Fragen Sie Ihr Landwirtschaftsamt."
        ),
        "Cotton___healthy": (
            "Ihr Baumwollblatt sieht gesund aus. Gießen Sie es gut, geben Sie ihm "
            "Sonnenlicht und prüfen Sie die Blätter jede Woche."
        ),


    "Banana___Sigatoka": (
        "Sigatoka-Blattfleckenkrankheit (ein Pilz). Gelbe Streifen werden zu braunen "
        "Flecken mit grauer Mitte. Stark befallene Blätter entfernen. Für "
        "Luftzirkulation sorgen. Ein Fungizid kann helfen, wenn das "
        "Landwirtschaftsamt es empfiehlt."
    ),
    "Banana___Xanthomonas": (
        "Bakterienwelke — sehr ernst. Blätter vergilben und welken, die Pflanze kann "
        "sterben. Kranke Pflanzen sofort entfernen und vernichten. Werkzeuge nicht "
        "ohne Reinigung zwischen Pflanzen teilen. Fragen Sie heute noch das "
        "Landwirtschaftsamt."
    ),
    "Banana___healthy": (
        "Ihr Bananenblatt sieht gesund aus. Gut wässern, Sonnenlicht geben und die "
        "Blätter jede Woche kontrollieren."
    ),
    "Mango___Anthracnose": (
        "Anthraknose (ein Pilz). Schwarze Flecken auf Blättern, Blüten und Früchten. "
        "Kranke Blätter und gefallene Früchte entfernen. Für Luftzirkulation sorgen. "
        "Ein Fungizid kann helfen, wenn das Landwirtschaftsamt es empfiehlt."
    ),
    "Mango___Bacterial_Canker": (
        "Bakterienkrebs. Dunkle wässrige Flecken und Risse auf Blättern, Zweigen und "
        "Früchten. Kranke Zweige abschneiden und vernichten. Nicht an nassen Bäumen "
        "arbeiten. Ein Kupferspray kann helfen, wenn das Landwirtschaftsamt es "
        "empfiehlt."
    ),
    "Mango___Cutting_Weevil": (
        "Rüsselkäfer (ein Insekt). Er schneidet junge Blätter und Triebe ab. "
        "Gefallene Blätter und abgeschnittene Triebe einsammeln und vernichten. "
        "Obstgarten sauber halten. Fragen Sie das Landwirtschaftsamt nach dem "
        "richtigen Spray."
    ),
    "Mango___Die_Back": (
        "Zweigsterben (ein Pilz). Die Zweigspitzen trocknen von oben nach unten aus. "
        "Trockene Zweige weit unterhalb der kranken Stelle abschneiden und "
        "vernichten. Baum mit Wasser und Nahrung gesund halten. Bei Bedarf kann ein "
        "Fungizid helfen."
    ),
    "Mango___Gall_Midge": (
        "Gallmücke (eine kleine Fliege). Kleine Gallen auf Blättern und Blüten. "
        "Befallene Blätter entfernen und vernichten. Obstgarten sauber halten. Fragen "
        "Sie das Landwirtschaftsamt nach dem richtigen Spray."
    ),
    "Mango___Healthy": (
        "Ihr Mangoblatt sieht gesund aus. Gut wässern, Sonnenlicht geben und die "
        "Blätter jede Woche kontrollieren."
    ),
    "Mango___Powdery_Mildew": (
        "Mehltau (ein Pilz). Weiße pudrige Flecken auf Blättern und Blüten. Blüten "
        "können abfallen und Früchte nicht ansetzen. Für Luft und Sonne sorgen. Ein "
        "Fungizid kann helfen, wenn das Landwirtschaftsamt es empfiehlt."
    ),
    "Mango___Sooty_Mould": (
        "Rußtau (ein schwarzer Pilz, der auf dem Honigtau von Insekten wächst). "
        "Schwarzer Belag auf den Blättern. Zuerst die saugenden Insekten bekämpfen, "
        "dann die Blätter waschen. Fragen Sie das Landwirtschaftsamt."
    ),
    "Orange___Haunglongbing_(Citrus_greening)": (
        "Citrus-Greening (Huanglongbing) — eine schwere bakterielle Krankheit, die "
        "von einem kleinen Insekt (Psyllide) übertragen wird. Blätter vergilben "
        "fleckig, Früchte bleiben klein und bitter. Es gibt kein Heilmittel. Stark "
        "befallene Bäume entfernen, die Psyllide bekämpfen und nur gesunde Bäume "
        "pflanzen. Fragen Sie das Landwirtschaftsamt."
    ),
    "Sugarcane___Banded_Chlorosis": (
        "Bänderchlorose. Blassgelbe Bänder auf den Blättern. Oft durch Wetterstress "
        "oder Nährstoffmangel verursacht, keine Infektion. Ausgewogen düngen und "
        "wässern. Bei Ausbreitung das Landwirtschaftsamt fragen."
    ),
    "Sugarcane___Brown_Rust": (
        "Braunrost (ein Pilz). Kleine orangebraune Flecken auf den Blättern. "
        "Verbreitet sich bei warmem, feuchtem Wetter. Stark befallene Blätter "
        "entfernen. Ein Fungizid kann helfen, wenn das Landwirtschaftsamt es "
        "empfiehlt. Nächste Saison eine resistente Sorte verwenden."
    ),
    "Sugarcane___Brown_Spot": (
        "Braunfleckenkrankheit (ein Pilz). Kleine braune runde Flecken auf den "
        "Blättern. Stark befallene Blätter entfernen. Gesundes Pflanzgut verwenden "
        "und nicht jedes Jahr auf demselben Feld anbauen. Ein Fungizid kann helfen, "
        "wenn das Landwirtschaftsamt es empfiehlt."
    ),
    "Sugarcane___Grassy_Shoot": (
        "Grasstriebkrankheit. Viele dünne, grasartige Triebe wachsen statt eines "
        "normalen Halms. Es gibt kein heilendes Spray. Kranke Pflanzen sofort "
        "entfernen und vernichten, gesundes Pflanzgut verwenden. Fragen Sie das "
        "Landwirtschaftsamt."
    ),
    "Sugarcane___Healthy": (
        "Ihr Zuckerrohrblatt sieht gesund aus. Gut wässern, Sonnenlicht geben und die "
        "Blätter jede Woche kontrollieren."
    ),
    "Sugarcane___Pokkah_Boeng": (
        "Pokkah Boeng (ein Pilz). Junge Blätter verdrehen sich, die Spitze des Halms "
        "kann faulen. Kranke Spitzen entfernen. Nicht zu viel Stickstoffdünger "
        "verwenden. Ein Fungizid kann helfen, wenn das Landwirtschaftsamt es "
        "empfiehlt."
    ),
    "Sugarcane___Sett_Rot": (
        "Setzlingsfäule (ein Pilz). Das gepflanzte Stück fault und treibt nicht aus. "
        "Gesundes Pflanzgut verwenden und vor dem Pflanzen behandeln, wie das "
        "Landwirtschaftsamt rät. Nicht in vernässten Feldern pflanzen."
    ),
    "Sugarcane___Smut": (
        "Brand (ein Pilz). Eine lange schwarze Peitsche wächst aus der Spitze des "
        "Halms. Sofort abschneiden und vernichten — den schwarzen Staub nicht "
        "verbreiten lassen. Gesundes Pflanzgut und eine resistente Sorte verwenden. "
        "Fragen Sie das Landwirtschaftsamt."
    ),
    "Sugarcane___Viral_Disease": (
        "Viruskrankheit (Mosaik-Typ). Gelb-grüne Mosaikmuster auf den Blättern und "
        "gehemmtes Wachstum. Es gibt kein heilendes Spray. Kranke Pflanzen entfernen "
        "und gesundes, krankheitsfreies Pflanzgut verwenden. Saugende Insekten "
        "bekämpfen. Fragen Sie das Landwirtschaftsamt."
    ),
    "Sugarcane___Yellow_Leaf": (
        "Gelbblattkrankheit. Blätter vergilben von der Spitze her, beginnend mit den "
        "älteren Blättern. Oft mit einem Virus und Blattläusen verbunden. Stark "
        "befallene Pflanzen entfernen und Blattläuse bekämpfen. Fragen Sie das "
        "Landwirtschaftsamt."
    ),
    "Guava___Anthracnose": (
        "Anthracnose (ein Pilz). Kleine schwarze Flecken auf Blättern und Früchten. Entfernen Sie kranke Blätter und gefallenes Obst. Geben Sie dem Baum Luft und Sonne. Ein Fungizid-Spray kann helfen, wenn Ihr Landwirtschaftsamt es empfiehlt."
    ),
    "Guava___Canker": (
        "Krebs. Erhabene braune Flecken mit rauer Oberfläche auf den Blättern. Entfernen Sie kranke Blätter. Geben Sie dem Baum Luft und Sonne. Ein Kupferspray kann helfen, wenn Ihr Landwirtschaftsamt es empfiehlt."
    ),
    "Guava___Dot": (
        "Blattflecken. Kleine runde grün-graue Punkte auf den Blättern. Meist eine milde Krankheit. Entfernen Sie kranke Blätter, geben Sie dem Baum Luft und Sonne und verbessern Sie die Drainage, damit die Blätter schnell trocknen."
    ),
    "Guava___Rust": (
        "Rost. Orange-rote Flecken auf den Blättern. Bei gesunden Bäumen meist mild. Entfernen Sie kranke Blätter, geben Sie dem Baum Luft und Sonne und lassen Sie die Blätter nicht nass."
    ),
    "Guava___healthy": (
        "Ihr Guavenblatt sieht gesund aus. Gießen Sie den Boden, geben Sie ihm Sonne und prüfen Sie die Blätter jede Woche."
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
    "it": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Tomato___Leaf_Mold': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Tomato___Septoria_leaf_spot': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Corn_(maize)___Common_rust': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Corn_(maize)___Common_rust_': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Pepper,_bell___Bacterial_spot': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Wheat___Powdery_mildew': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Wheat___Septoria': "Non è stata trovata una dose ufficiale pakistana per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Mango___Cutting_Weevil': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Mango___Die_Back': "Non è stata verificata una dose di spruzzo — solo una vecchia prova. Pota circa 7 cm sotto la parte infetta e applica spray a base di rame. Chiedi all'ufficio agricolo prima di spruzzare.", 'Mango___Gall_Midge': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Banana___Sigatoka': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Guava___Anthracnose': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Guava___Canker': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Guava___Dot': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Guava___Rust': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Banana___Xanthomonas': "Non esiste una cura chimica per questa malattia. Taglia e rimuovi il fusto malato a livello del suolo, disinfetta gli attrezzi con il fuoco o un disinfettante prima di ogni taglio e rimuovi il bocciolo maschile con un bastone forcuto. Usa materiale di piantagione sano e privo di malattie. Chiedi all'ufficio agricolo.", 'Sugarcane___Banded_Chlorosis': 'Questo è un danno da freddo, non una malattia — non serve spruzzare. Le bande chiare non danneggiano seriamente la pianta.', 'Sugarcane___Brown_Spot': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Sugarcane___Brown_Rust': "Non è stata ancora verificata una dose ufficiale per questa malattia — chiedi all'ufficio agricolo locale prima di spruzzare.", 'Sugarcane___Grassy_Shoot': "Non esiste una cura chimica per questa malattia. Prima della semina, immergi le talee in acqua calda a 52°C per 18 minuti, usa seme sano e privo di malattie, estirpa e brucia i cespi malati. Non tenere il ricaccio di una coltura malata. Chiedi all'ufficio agricolo.", 'Sugarcane___Pokkah_Boeng': "Non è stata verificata una dose fogliare. Prima della semina, immergi le talee in acqua calda a 52°C per 18 minuti e usa talee sane. Per il trattamento chimico delle talee, chiedi all'ufficio agricolo il prodotto attualmente registrato — i vecchi prodotti potrebbero non essere più registrati.", 'Sugarcane___Sett_Rot': "Prima della semina, immergi le talee in acqua calda a 52°C per 18 minuti e usa talee sane da campi privi di malattie. Per il trattamento chimico delle talee, chiedi all'ufficio agricolo il prodotto attualmente registrato.", 'Sugarcane___Smut': "Prima della semina, immergi le talee in acqua calda a 52°C per 18 minuti e usa talee sane. Pianta varietà resistenti al carbone, estirpa regolarmente i cespi malati e non tenere il ricaccio di una coltura malata. Per il trattamento chimico delle talee, chiedi all'ufficio agricolo il prodotto attualmente registrato.", 'Sugarcane___Viral_Disease': "Non esiste una cura chimica per le malattie da virus. Usa seme sano e privo di virus, coltiva varietà resistenti, estirpa le piante malate e controlla gli afidi che diffondono il virus. Chiedi all'ufficio agricolo.", 'Sugarcane___Yellow_Leaf': "Non esiste una cura chimica per questa malattia da virus. Usa seme privo di malattie e varietà resistenti, controlla gli afidi e togli le foglie vecchie e secche. Chiedi all'ufficio agricolo.", 'Cotton___Leaf_curl': "Non esiste una cura chimica per questo virus. Controlla la mosca bianca (l'insetto che lo diffonde), elimina le erbacce e le piante malate e usa varietà resistenti. Chiedi all'ufficio agricolo.", 'Orange___Haunglongbing_(Citrus_greening)': "Non esiste una cura per il greening degli agrumi. Controlla la psilla (l'insetto che lo diffonde), pianta solo alberi sani da vivaio e rimuovi gli alberi molto malati. Chiedi all'ufficio agricolo."},
    "de": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Tomato___Leaf_Mold': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Tomato___Septoria_leaf_spot': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Corn_(maize)___Common_rust': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Corn_(maize)___Common_rust_': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Pepper,_bell___Bacterial_spot': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Wheat___Powdery_mildew': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Wheat___Septoria': 'Für diese Krankheit wurde keine offizielle pakistanische Dosis gefunden — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Mango___Cutting_Weevil': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Mango___Die_Back': 'Keine Sprühdosis verifiziert — nur ein alter Versuch. Schneiden Sie etwa 7 cm unterhalb der befallenen Stelle ab und sprühen Sie Kupfer. Fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Mango___Gall_Midge': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Banana___Sigatoka': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Guava___Anthracnose': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Guava___Canker': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Guava___Dot': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Guava___Rust': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Banana___Xanthomonas': 'Es gibt kein chemisches Heilmittel gegen diese Krankheit. Schneiden und entfernen Sie den kranken Stamm auf Bodenhöhe, desinfizieren Sie die Werkzeuge vor jedem Schnitt mit Feuer oder Desinfektionsmittel und entfernen Sie die männliche Blüte mit einem gegabelten Stock. Verwenden Sie gesundes, krankheitsfreies Pflanzmaterial. Fragen Sie Ihr Landwirtschaftsamt.', 'Sugarcane___Banded_Chlorosis': 'Dies ist ein Kälteschaden, keine Krankheit — kein Sprühen nötig. Die blassen Streifen schaden der Pflanze nicht ernsthaft.', 'Sugarcane___Brown_Spot': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Sugarcane___Brown_Rust': 'Für diese Krankheit wurde noch keine offizielle Dosis geprüft — fragen Sie vor dem Sprühen Ihr Landwirtschaftsamt.', 'Sugarcane___Grassy_Shoot': 'Es gibt kein chemisches Heilmittel gegen diese Krankheit. Tauchen Sie die Stecklinge vor der Aussaat 18 Minuten in heißes Wasser von 52°C, verwenden Sie gesundes, krankheitsfreies Saatgut und reißen Sie kranke Horste aus und verbrennen Sie sie. Lassen Sie keinen Nachwuchs einer kranken Kultur stehen. Fragen Sie Ihr Landwirtschaftsamt.', 'Sugarcane___Pokkah_Boeng': 'Keine Blatt-Sprühdosis verifiziert. Tauchen Sie die Stecklinge vor der Aussaat 18 Minuten in heißes Wasser von 52°C und verwenden Sie gesunde Stecklinge. Fragen Sie für die chemische Stecklingsbehandlung Ihr Landwirtschaftsamt nach dem derzeit zugelassenen Produkt — alte Mittel sind möglicherweise nicht mehr zugelassen.', 'Sugarcane___Sett_Rot': 'Tauchen Sie die Stecklinge vor der Aussaat 18 Minuten in heißes Wasser von 52°C und verwenden Sie gesunde Stecklinge aus krankheitsfreien Feldern. Fragen Sie für die chemische Stecklingsbehandlung Ihr Landwirtschaftsamt nach dem derzeit zugelassenen Produkt.', 'Sugarcane___Smut': 'Tauchen Sie die Stecklinge vor der Aussaat 18 Minuten in heißes Wasser von 52°C und verwenden Sie gesunde Stecklinge. Pflanzen Sie brandresistente Sorten, reißen Sie kranke Horste regelmäßig aus und lassen Sie keinen Nachwuchs einer kranken Kultur stehen. Fragen Sie für die chemische Stecklingsbehandlung Ihr Landwirtschaftsamt nach dem derzeit zugelassenen Produkt.', 'Sugarcane___Viral_Disease': 'Es gibt kein chemisches Heilmittel gegen Viruskrankheiten. Verwenden Sie gesundes, virusfreies Saatgut, bauen Sie resistente Sorten an, reißen Sie kranke Pflanzen aus und bekämpfen Sie die Blattläuse, die das Virus übertragen. Fragen Sie Ihr Landwirtschaftsamt.', 'Sugarcane___Yellow_Leaf': 'Es gibt kein chemisches Heilmittel gegen diese Viruskrankheit. Verwenden Sie krankheitsfreies Saatgut und resistente Sorten, bekämpfen Sie Blattläuse und entfernen Sie alte, trockene Blätter. Fragen Sie Ihr Landwirtschaftsamt.', 'Cotton___Leaf_curl': 'Es gibt kein chemisches Heilmittel gegen dieses Virus. Bekämpfen Sie die Weiße Fliege (das übertragende Insekt), entfernen Sie Unkraut und kranke Pflanzen und verwenden Sie resistente Sorten. Fragen Sie Ihr Landwirtschaftsamt.', 'Orange___Haunglongbing_(Citrus_greening)': 'Es gibt kein Heilmittel gegen Citrus-Greening. Bekämpfen Sie die Psyllide (das übertragende Insekt), pflanzen Sie nur gesunde Bäume und entfernen Sie stark befallene Bäume. Fragen Sie Ihr Landwirtschaftsamt.'},
    "zh": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Tomato___Leaf_Mold': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Tomato___Septoria_leaf_spot': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Corn_(maize)___Common_rust': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Corn_(maize)___Common_rust_': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Pepper,_bell___Bacterial_spot': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Wheat___Powdery_mildew': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Wheat___Septoria': '未找到针对该病害的巴基斯坦官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Cutting_Weevil': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Die_Back': '尚未核实喷药剂量——仅有旧试验。请在感染部位下方约7厘米处修剪，并喷洒铜制剂。喷药前请咨询当地农业部门。', 'Mango___Gall_Midge': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Banana___Sigatoka': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Anthracnose': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Canker': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Dot': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Guava___Rust': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Banana___Xanthomonas': '这种病没有化学治疗方法。请在地面处切除并移除病茎，每次切割前用火或消毒剂清洁工具，用叉形木棍去除雄花芽。使用干净无病的种植材料。请咨询当地农业部门。', 'Sugarcane___Banded_Chlorosis': '这是冻害，不是病害——无需喷药。浅色条纹不会严重损害植株。', 'Sugarcane___Brown_Spot': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Sugarcane___Brown_Rust': '尚未核实针对该病害的官方用药剂量——喷药前请咨询当地农业部门。', 'Sugarcane___Grassy_Shoot': '这种病没有化学治疗方法。播种前将种茎浸泡在52°C热水中18分钟，使用健康无病的种子，拔除并烧毁病丛。不要保留病株的宿根。请咨询当地农业部门。', 'Sugarcane___Pokkah_Boeng': '尚未核实叶面喷药剂量。播种前将种茎浸泡在52°C热水中18分钟，并使用健康种茎。化学浸种请向当地农业部门咨询当前登记的产品——旧药可能已不再登记。', 'Sugarcane___Sett_Rot': '播种前将种茎浸泡在52°C热水中18分钟，并使用来自无病田块的健康种茎。化学浸种请向当地农业部门咨询当前登记的产品。', 'Sugarcane___Smut': '播种前将种茎浸泡在52°C热水中18分钟，并使用健康种茎。种植抗黑穗病品种，定期拔除病丛，不要保留病株的宿根。化学浸种请向当地农业部门咨询当前登记的产品。', 'Sugarcane___Viral_Disease': '病毒病没有化学治疗方法。请使用健康无病毒的种子，种植抗病品种，拔除病株，并防治传播病毒的蚜虫。请咨询当地农业部门。', 'Sugarcane___Yellow_Leaf': '这种病毒病没有化学治疗方法。请使用无病种子和抗病品种，防治蚜虫，并剥除老干叶。请咨询当地农业部门。', 'Cotton___Leaf_curl': '这种病毒没有化学治疗方法。请防治传播它的粉虱，清除杂草和病株，并使用抗病品种。请咨询当地农业部门。', 'Orange___Haunglongbing_(Citrus_greening)': '柑橘黄龙病无法治愈。请防治传播它的木虱，只种植健康的苗木，并移除严重病树。请咨询当地农业部门。'},
    "hi": {'Tomato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: difenoconazole 160 ml per acre, or 0.5 ml per litre of water (product label).', 'Tomato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, or chlorothalonil + metalaxyl 250 g per acre.', 'Potato___Early_blight': 'Spray: Propineb 500 g per acre (PARC Handbook 2018). Also: metiram + pyraclostrobin 300 g per acre, or difenoconazole 120–160 ml per acre.', 'Potato___Late_blight': 'Spray: Iprovalicarb + propineb 500 g per acre (PARC Handbook 2018). Also: mancozeb + cymoxanil 600 g per acre, chlorothalonil + metalaxyl 250 g per acre, or mancozeb 800 g per acre.', 'Corn_(maize)___Northern_Leaf_Blight': "Spray: Chlorothalonil 2–2.5 g per litre of water (PARC Handbook 2018, listed as 'Maize Leaf Blight').", 'Wheat___Leaf_rust': 'Spray: Propiconazole 200 ml per acre (PARC Handbook 2018). Also: triadimefon 400 g per acre.', 'Wheat___Yellow_rust': 'Spray: Tebuconazole 120 ml per acre (PARC Handbook 2018).', 'Rice___Bacterial_blight': 'Spray: Copper oxychloride 250 g per acre (AARI Faisalabad disease chart).', 'Rice___Brown_spot': 'Spray: Sulphur 1,000 g per acre (product label). Also: difenoconazole + propiconazole 120 g per acre (PARC Handbook 2018).', 'Rice___Leaf_blast': 'Spray: Tricyclazole 120 g per acre (PARC Handbook 2018). Also: tebuconazole + trifloxystrobin 65 g per acre, or difenoconazole 125 ml per acre.', 'Tomato___Bacterial_spot': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Tomato___Leaf_Mold': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Tomato___Septoria_leaf_spot': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Corn_(maize)___Common_rust': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Corn_(maize)___Common_rust_': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Pepper,_bell___Bacterial_spot': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Wheat___Powdery_mildew': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Wheat___Septoria': 'इस बीमारी के लिए पाकिस्तान की कोई आधिकारिक खुराक नहीं मिली — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Anthracnose': 'Spray: Copper oxychloride 50% WG, 120 g per 100 litres of water (Pakistan-registered label CIR-196311/2021). Wait 10 days after the last spray before picking fruit.', 'Mango___Bacterial_Canker': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Cutting_Weevil': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Die_Back': 'छिड़काव की कोई खुराक जाँची नहीं गई है — सिर्फ़ एक पुराना परीक्षण है। संक्रमित हिस्से से लगभग 7 सेमी नीचे से छँटाई करें और ताँबे का छिड़काव करें। छिड़काव से पहले स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Gall_Midge': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Mango___Powdery_Mildew': 'Spray: Sulphur 80% WDG, 1.875–2.50 kg per hectare in 750–1000 litres of water (Pakistan-registered label).', 'Mango___Sooty_Mould': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Banana___Sigatoka': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Anthracnose': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Canker': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Dot': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Guava___Rust': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Banana___Xanthomonas': 'इस बीमारी का कोई रासायनिक इलाज नहीं है। बीमार तना ज़मीन के स्तर पर काटकर हटाएँ, हर कटाई से पहले काटने के औज़ार आग या कीटाणुनाशक से साफ़ करें, और नर कली को काँटेदार छड़ी से हटाएँ। साफ़, रोग-मुक्त रोपण सामग्री इस्तेमाल करें। कृषि कार्यालय से पूछें।', 'Sugarcane___Banded_Chlorosis': 'यह ठंड से नुकसान है, बीमारी नहीं — छिड़काव की ज़रूरत नहीं। हल्की धारियाँ पौधे को गंभीर नुकसान नहीं पहुँचातीं।', 'Sugarcane___Brown_Spot': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Sugarcane___Brown_Rust': 'इस बीमारी के लिए अभी तक कोई आधिकारिक खुराक जाँची नहीं गई है — छिड़काव से पहले अपने स्थानीय कृषि कार्यालय से पूछें।', 'Sugarcane___Grassy_Shoot': 'इस बीमारी का कोई रासायनिक इलाज नहीं है। रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ, स्वस्थ रोग-मुक्त बीज इस्तेमाल करें, और बीमार झुंड उखाड़कर जला दें। बीमार फ़सल की जड़ें न रखें। कृषि कार्यालय से पूछें।', 'Sugarcane___Pokkah_Boeng': 'पत्ती छिड़काव की कोई खुराक जाँची नहीं गई है। रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ और स्वस्थ टुकड़े इस्तेमाल करें। टुकड़ों के रासायनिक उपचार के लिए कृषि कार्यालय से अभी पंजीकृत उत्पाद के बारे में पूछें — पुराने उत्पाद अब पंजीकृत नहीं हो सकते।', 'Sugarcane___Sett_Rot': 'रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ और रोग-मुक्त खेतों से स्वस्थ टुकड़े इस्तेमाल करें। टुकड़ों के रासायनिक उपचार के लिए कृषि कार्यालय से अभी पंजीकृत उत्पाद के बारे में पूछें।', 'Sugarcane___Smut': 'रोपने से पहले गन्ने के टुकड़ों को 52°C गरम पानी में 18 मिनट भिगोएँ और स्वस्थ टुकड़े इस्तेमाल करें। कंडुआ-रोधी किस्में लगाएँ, बीमार झुंड नियमित रूप से उखाड़ें, और बीमार फ़सल की जड़ें न रखें। टुकड़ों के रासायनिक उपचार के लिए कृषि कार्यालय से अभी पंजीकृत उत्पाद के बारे में पूछें।', 'Sugarcane___Viral_Disease': 'विषाणु रोगों का कोई रासायनिक इलाज नहीं है। स्वस्थ, विषाणु-मुक्त बीज इस्तेमाल करें, प्रतिरोधी किस्में उगाएँ, बीमार पौधे हटाएँ, और विषाणु फैलाने वाले माहू नियंत्रित करें। कृषि कार्यालय से पूछें।', 'Sugarcane___Yellow_Leaf': 'इस विषाणु रोग का कोई रासायनिक इलाज नहीं है। रोग-मुक्त बीज और प्रतिरोधी किस्में इस्तेमाल करें, माहू नियंत्रित करें, और पुराने सूखे पत्ते हटाएँ। कृषि कार्यालय से पूछें।', 'Cotton___Leaf_curl': 'इस विषाणु का कोई रासायनिक इलाज नहीं है। सफ़ेद मक्खी (फैलाने वाला कीट) नियंत्रित करें, खरपतवार और बीमार पौधे हटाएँ, और प्रतिरोधी किस्में इस्तेमाल करें। कृषि कार्यालय से पूछें।', 'Orange___Haunglongbing_(Citrus_greening)': 'सिट्रस ग्रीनिंग का कोई इलाज नहीं है। फैलाने वाले साइलिड कीट नियंत्रित करें, सिर्फ़ स्वस्थ पेड़ लगाएँ, और बहुत बीमार पेड़ हटाएँ। कृषि कार्यालय से पूछें।'},
}

SAFETY_TEXT = {
    "de": 'Sicherheit: Handschuhe und Maske tragen, nicht bei starkem Wind oder vor Regen sprühen, Kinder und Tiere fernhalten. Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "en": 'Safety: wear gloves and a mask, do not spray in strong wind or before rain, keep children and animals away. Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "hi": 'सुरक्षा: दस्ताने और मास्क पहनें, तेज़ हवा में या बारिश से पहले छिड़काव न करें, बच्चों और जानवरों को दूर रखें। Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
    "it": 'Sicurezza: indossa guanti e mascherina, non spruzzare con vento forte o prima della pioggia, tieni lontani bambini e animali. Doses are from PARC Handbook 2018 / AARI chart / Pakistan product labels — if the pack you hold says a different dose, follow the pack label and your local agriculture office.',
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
