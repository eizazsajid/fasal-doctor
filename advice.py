"""Simple plain-English advice for each Fasal Doctor class.

The advice is general first-aid for the crop. It is NOT a prescription:
farmers must confirm with their local agriculture office before spraying
any chemical.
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
}
