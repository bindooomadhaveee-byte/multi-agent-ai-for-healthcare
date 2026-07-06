"""
symptom_agent.py
----------------
Parses the free-text chief complaint into a structured list of known
symptoms. Uses simple keyword matching by default; if ANTHROPIC_API_KEY
is set, delegates extraction to Claude instead for far more robust parsing.
"""

import json
import re

from .base_agent import BaseAgent

KNOWN_SYMPTOMS = {
    "fever": ["fever", "high temperature", "temperature"],
    "cough": ["cough", "coughing"],
    "headache": ["headache", "migraine"],
    "fatigue": ["fatigue", "tired", "exhausted", "low energy"],
    "soreThroat": ["sore throat", "throat pain"],
    "nausea": ["nausea", "nauseous", "vomit"],
    "shortnessOfBreath": ["shortness of breath", "breathless", "can't breathe", "hard to breathe"],
    "chestPain": ["chest pain", "chest tightness", "chest pressure"],
    "dizziness": ["dizzy", "dizziness", "lightheaded"],
    "rash": ["rash", "hives", "skin irritation"],
    "jointPain": ["joint pain", "joints ache", "arthritis"],
    "lossOfAppetite": ["loss of appetite", "not hungry", "no appetite"],
}

SYSTEM_PROMPT = (
    "You are a clinical symptom extraction assistant. Given a patient's free-text "
    "complaint, return ONLY a JSON array of symptom keys from this fixed set: "
    + ", ".join(KNOWN_SYMPTOMS.keys())
    + ". No prose, no markdown fences, just the JSON array."
)


class SymptomAnalysisAgent(BaseAgent):
    name = "SymptomAnalysisAgent"
    role = "Extracts structured symptoms from the patient's own words"

    def run(self, context: dict) -> dict:
        complaint = context["intake"]["chief_complaint"]

        if self.llm_available:
            try:
                raw = self.call_llm(complaint, system=SYSTEM_PROMPT)
                symptoms = json.loads(raw)
                self.log("Extracted symptoms via Claude.")
            except Exception as e:
                self.log(f"LLM extraction failed ({e}), falling back to keyword matching.")
                symptoms = self._keyword_match(complaint)
        else:
            symptoms = self._keyword_match(complaint)

        context["symptoms"] = symptoms
        self.log(f"Structured symptoms: {symptoms or '[]'}")
        return context

    @staticmethod
    def _keyword_match(text: str):
        text_lower = text.lower()
        found = []
        for key, phrases in KNOWN_SYMPTOMS.items():
            if any(re.search(re.escape(p), text_lower) for p in phrases):
                found.append(key)
        return found
