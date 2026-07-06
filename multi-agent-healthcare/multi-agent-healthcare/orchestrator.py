"""
orchestrator.py
----------------
Coordinates the agent pipeline. This is intentionally a simple sequential
+ conditional-branch orchestrator so the flow is easy to read and extend:

    Intake -> SymptomAnalysis -> Triage -> (Emergency | Specialist -> Scheduling)

Swap this for a graph-based orchestrator (e.g. LangGraph) if the pipeline
grows branches or needs loops/retries.
"""

from agents import (
    IntakeAgent,
    SymptomAnalysisAgent,
    TriageAgent,
    EmergencyAdvisoryAgent,
    SpecialistReferralAgent,
    SchedulingAgent,
)


class HealthcareOrchestrator:
    def __init__(self):
        self.intake_agent = IntakeAgent()
        self.symptom_agent = SymptomAnalysisAgent()
        self.triage_agent = TriageAgent()
        self.emergency_agent = EmergencyAdvisoryAgent()
        self.specialist_agent = SpecialistReferralAgent()
        self.scheduling_agent = SchedulingAgent()

    def run(self, patient_name: str, age: int, complaint: str) -> dict:
        context = {
            "patient_name": patient_name,
            "age": age,
            "complaint": complaint,
        }

        print("\n=== Multi-Agent Healthcare Pipeline ===")

        context = self.intake_agent.run(context)
        context = self.symptom_agent.run(context)
        context = self.triage_agent.run(context)

        if context["route"] == "emergency":
            context = self.emergency_agent.run(context)
        else:
            context = self.specialist_agent.run(context)
            context = self.scheduling_agent.run(context)

        print("=== Pipeline complete ===\n")
        return context
