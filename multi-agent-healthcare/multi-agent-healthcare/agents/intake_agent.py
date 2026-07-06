"""
intake_agent.py
---------------
First agent in the pipeline. Takes the patient's raw free-text complaint
and basic details, and normalizes them into a structured record that
downstream agents can rely on.
"""

from .base_agent import BaseAgent


class IntakeAgent(BaseAgent):
    name = "IntakeAgent"
    role = "Collects and structures patient information"

    def run(self, context: dict) -> dict:
        self.log(f"Recording intake for {context.get('patient_name', 'patient')}...")

        context["intake"] = {
            "patient_name": context.get("patient_name", "Unknown"),
            "age": context.get("age"),
            "chief_complaint": context.get("complaint", "").strip(),
        }

        self.log(f"Chief complaint recorded: \"{context['intake']['chief_complaint']}\"")
        return context
