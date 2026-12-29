import re

# Fallback keyword detection
FALLBACK_KEYWORDS = ["bingung", "ga ngerti", "tidak tahu", "tidak paham", "namamu", "siapa"]

FALLBACK_OUTOFSCOPE = ["buatkan", "selesaikan", "rumus"]

# Rule mapping keyword ke intent override
INTENT_KEYWORDS = {
    "pembayaran": ["kredit", "bayar"],
}

def detect_fallback(user_text: str):
    lower_text = user_text.lower()

    # 1. Fallback jika mengandung kata bantu atau membingungkan
    if any(k in lower_text for k in FALLBACK_KEYWORDS):
        return "umum"
    
    if any(k in lower_text for k in FALLBACK_OUTOFSCOPE):
        return "outofscope"

    # 2. Fallback jika input terlalu pendek
    if len(lower_text.strip().split()) < 2:
        return "outofscope"

    return None

def rule_based_intent_override(user_text: str, model_intent: str):
    lower_text = user_text.lower()
    
    # 3. Cek apakah ada keyword yang cocok dengan intent tertentu
    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            # exact match atau kata turunan
            if re.search(rf"\b{kw}\w*\b", lower_text):
                if intent != model_intent:
                    return intent  # override dengan rule

    return model_intent

def resolve_intent(user_text: str, model_intent: str):
    """
    Final resolver: menerima input dan hasil dari model,
    lalu mengembalikan intent akhir setelah heuristik.
    """
    fallback = detect_fallback(user_text)
    if fallback:
        return fallback

    final_intent = rule_based_intent_override(user_text, model_intent)
    return final_intent



