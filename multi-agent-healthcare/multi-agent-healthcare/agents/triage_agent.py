"""
triage_agent.py
---------------
Assigns an urgency level based on the structured symptom list and decides
which branch of the pipeline runs next (emergency advisory vs. routine
specialist referral).
"""

from .base_agent import BaseAgent

RED_FLAGS = {"chestPain", "shortnessOfBreath"}


class TriageAgent(BaseAgent):
    name = "TriageAgent"
    role = "Assigns urgency and routes the case"

    def run(self, context: dict) -> dict:
        symptoms = set(context.get("symptoms", []))

        if symptoms & RED_FLAGS:
            urgency = "high"
            route = "emergency"
        elif len(symptoms) >= 4 or {"fever", "fatigue"}.issubset(symptoms):
            urgency = "medium"
            route = "specialist"
        else:
            urgency = "low"
            route = "specialist"

        context["urgency"] = urgency
        context["route"] = route

        self.log(f"Urgency assessed as '{urgency}' — routing to '{route}' branch.")
        return context
