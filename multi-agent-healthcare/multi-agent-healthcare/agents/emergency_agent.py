"""
emergency_agent.py
------------------
Runs only when TriageAgent flags a case as high urgency. Gives immediate,
direct guidance rather than a routine referral.
"""

from .base_agent import BaseAgent


class EmergencyAdvisoryAgent(BaseAgent):
    name = "EmergencyAdvisoryAgent"
    role = "Gives immediate guidance for high-urgency cases"

    def run(self, context: dict) -> dict:
        context["final_advice"] = (
            "Red-flag symptoms detected (chest pain and/or shortness of breath). "
            "Seek in-person medical care immediately, or contact emergency services "
            "if symptoms worsen. Do not wait for a scheduled appointment."
        )
        self.log("Issued emergency advisory.")
        return context
