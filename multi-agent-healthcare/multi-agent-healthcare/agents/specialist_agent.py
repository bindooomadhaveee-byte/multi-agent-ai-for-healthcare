"""
specialist_agent.py
--------------------
Runs for low/medium urgency cases. Maps the symptom set to a suggested
type of specialist using simple category rules.
"""

from .base_agent import BaseAgent

SPECIALIST_MAP = [
    ({"soreThroat", "cough"}, "ENT / General Physician"),
    ({"rash"}, "Dermatologist"),
    ({"jointPain"}, "Rheumatologist"),
    ({"headache", "dizziness"}, "Neurologist"),
    ({"nausea", "lossOfAppetite"}, "Gastroenterologist"),
]

DEFAULT_SPECIALIST = "General Physician"


class SpecialistReferralAgent(BaseAgent):
    name = "SpecialistReferralAgent"
    role = "Suggests the right kind of specialist"

    def run(self, context: dict) -> dict:
        symptoms = set(context.get("symptoms", []))

        specialist = DEFAULT_SPECIALIST
        for symptom_set, name in SPECIALIST_MAP:
            if symptoms & symptom_set:
                specialist = name
                break

        context["specialist"] = specialist
        self.log(f"Recommended specialist: {specialist}")
        return context
