import json
import os
from pathlib import Path

import torch
from transformers import BertForSequenceClassification, BertTokenizer

from .dst import DialogManager
from .fallback import detect_fallback, resolve_intent
from .normalizer import normalize_slang

HERE = Path(__file__).parent
MODEL_PATH = os.getenv("MODEL_PATH", "pixelbitter/indobert7030")


class ChatBot:
    def __init__(self):
        answers = HERE / "answer.json"
        if not answers.exists():
            raise FileNotFoundError(f"Taruh answer.json di {HERE}")
        self.dialog = DialogManager(answers)
        labels = json.loads((HERE / "labels.json").read_text(encoding="utf-8"))
        self.labels = {int(k): v for k, v in labels["id2label"].items()}
        self.tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
        self.model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
        self.model.eval()

    def predict(self, text):
        inputs = self.tokenizer(normalize_slang(text), return_tensors="pt",
                                truncation=True, max_length=128)
        with torch.no_grad():
            probs = self.model(**inputs).logits.softmax(dim=1)[0]
        idx = int(probs.argmax())
        return self.labels.get(idx, "intent_tidak_dikenal"), float(probs[idx])

    def reply(self, session_id, text):
        normalized = normalize_slang(text)
        last = self.dialog.get_last_intent(session_id)
        intent, model_intent, confidence, source = None, None, None, "konteks"

        # Lanjutan percakapan soal biaya
        if last == "biaya":
            if "coding" in normalized:
                intent = "biaya_coding"
            elif "desain" in normalized or "design" in normalized:
                intent = "biaya_design"
            elif any(k in normalized for k in ["hisensei", "inggris", "mtk", "matematika", "bimbel"]):
                intent = "biaya_hisensei"

        if intent is None:
            model_intent, confidence = self.predict(text)
            intent = resolve_intent(text, model_intent)
            if detect_fallback(text):
                source = "fallback"
            elif intent != model_intent:
                source = "aturan kata kunci"
            else:
                source = "model"

        self.dialog.update_state(session_id, intent)
        return {
            "reply": self.dialog.get_response(intent),
            "normalized": normalized,
            "model_intent": model_intent,
            "confidence": confidence,
            "intent": intent,
            "source": source,
            "previous_intent": last,
        }
