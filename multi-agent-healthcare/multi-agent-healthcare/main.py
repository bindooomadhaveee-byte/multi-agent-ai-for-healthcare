"""
main.py
-------
Simple CLI to exercise the multi-agent healthcare pipeline.

Usage:
    python main.py

Optional — for real LLM-backed symptom extraction instead of keyword
matching, set an API key first:
    export ANTHROPIC_API_KEY="sk-ant-..."
    python main.py
"""

from orchestrator import HealthcareOrchestrator


def main():
    print("Multi-Agent AI for Healthcare — base project")
    print("Describe your symptoms and the agent pipeline will triage, ")
    print("refer, and schedule care. Type 'quit' to exit.\n")

    orchestrator = HealthcareOrchestrator()

    while True:
        complaint = input("Describe how you're feeling: ").strip()
        if complaint.lower() in {"quit", "exit"}:
            print("Goodbye — take care.")
            break
        if not complaint:
            continue

        name = input("Your name (optional): ").strip() or "Patient"
        age_raw = input("Your age (optional): ").strip()
        age = int(age_raw) if age_raw.isdigit() else None

        result = orchestrator.run(name, age, complaint)

        print("----- SUMMARY -----")
        print(f"Urgency:   {result.get('urgency')}")
        if result.get("route") == "specialist":
            print(f"Referral:  {result.get('specialist')}")
            print(f"Appointment: {result.get('appointment', {}).get('when')}")
        print(f"Advice:    {result.get('final_advice')}")
        print("--------------------\n")


if __name__ == "__main__":
    main()
