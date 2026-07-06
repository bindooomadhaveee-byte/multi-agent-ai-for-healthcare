"""
scheduler_agent.py
-------------------
Runs after a specialist has been chosen. Mocks finding the next available
appointment slot. Swap `_find_slot` for a real calendar/EHR API call in
production.
"""

from datetime import datetime, timedelta

from .base_agent import BaseAgent


class SchedulingAgent(BaseAgent):
    name = "SchedulingAgent"
    role = "Books the next available appointment"

    def run(self, context: dict) -> dict:
        specialist = context.get("specialist", "General Physician")
        urgency = context.get("urgency", "low")

        slot = self._find_slot(urgency)
        context["appointment"] = {
            "specialist": specialist,
            "when": slot.strftime("%A, %b %d at %I:%M %p"),
        }
        context["final_advice"] = (
            f"Booked with a {specialist} for {context['appointment']['when']}. "
            "Rest, stay hydrated, and monitor your symptoms until then."
        )

        self.log(f"Scheduled {specialist} appointment for {context['appointment']['when']}.")
        return context

    @staticmethod
    def _find_slot(urgency: str) -> datetime:
        days_out = {"low": 5, "medium": 2}.get(urgency, 5)
        slot = datetime.now() + timedelta(days=days_out)
        return slot.replace(hour=10, minute=30, second=0, microsecond=0)
