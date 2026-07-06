# Multi-Agent AI for Healthcare (base project)

A minimal, readable multi-agent pipeline for a healthcare triage use case.
Each agent has one job and passes a shared `context` dict to the next.
Runs out of the box with rule-based logic — no API key required — and
upgrades to real Claude-backed reasoning if you add one.

## Architecture

```
   ┌────────────┐   ┌──────────────────────┐   ┌──────────────┐
   │ IntakeAgent│ → │ SymptomAnalysisAgent │ → │ TriageAgent  │
   └────────────┘   └──────────────────────┘   └──────┬───────┘
                                                        │
                                     ┌──────────────────┴───────────────────┐
                                     │                                      │
                              urgency = high                       urgency = low/medium
                                     │                                      │
                         ┌───────────▼────────────┐          ┌─────────────▼─────────────┐
                         │ EmergencyAdvisoryAgent  │          │ SpecialistReferralAgent   │
                         └─────────────────────────┘          └─────────────┬─────────────┘
                                                                            │
                                                              ┌─────────────▼─────────────┐
                                                              │     SchedulingAgent        │
                                                              └────────────────────────────┘
```

- **IntakeAgent** — structures the patient's name, age, and raw complaint
- **SymptomAnalysisAgent** — extracts a structured symptom list (keyword matching by default, Claude if `ANTHROPIC_API_KEY` is set)
- **TriageAgent** — assigns urgency (low / medium / high) and decides the route
- **EmergencyAdvisoryAgent** — runs only for high-urgency red-flag cases (chest pain, shortness of breath)
- **SpecialistReferralAgent** — maps symptoms to a specialist type for routine cases
- **SchedulingAgent** — mocks booking the next available appointment

`orchestrator.py` wires these together and handles the conditional branch
between the emergency path and the routine referral-and-scheduling path.

## Running it

```bash
pip install -r requirements.txt   # optional, only needed for real LLM mode
python main.py
```

Example session:
```
Describe how you're feeling: I've had a bad cough and sore throat for two days
Your name (optional): Priya
Your age (optional): 29

=== Multi-Agent Healthcare Pipeline ===
  [IntakeAgent] Recording intake for Priya...
  [IntakeAgent] Chief complaint recorded: "I've had a bad cough and sore throat for two days"
  [SymptomAnalysisAgent] Structured symptoms: ['cough', 'soreThroat']
  [TriageAgent] Urgency assessed as 'low' — routing to 'specialist' branch.
  [SpecialistReferralAgent] Recommended specialist: ENT / General Physician
  [SchedulingAgent] Scheduled ENT / General Physician appointment for Saturday, Jul 11 at 10:30 AM.
=== Pipeline complete ===

----- SUMMARY -----
Urgency:   low
Referral:  ENT / General Physician
Appointment: Saturday, Jul 11 at 10:30 AM
Advice:    Booked with a ENT / General Physician for Saturday, Jul 11 at 10:30 AM. Rest, stay hydrated, and monitor your symptoms until then.
--------------------
```

## Turning on real LLM reasoning

By default every agent runs on plain Python rules — transparent and free
to run. To let `SymptomAnalysisAgent` (or any other agent you extend) call
Claude instead:

```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
python main.py
```

`agents/base_agent.py` exposes a `call_llm(prompt, system)` helper that
every agent inherits — use it inside any agent's `run()` method to swap
in real model reasoning for that step alone, without touching the rest
of the pipeline.

## Extending the project
- **New agents** — subclass `BaseAgent`, implement `run(context)`, wire it into `orchestrator.py`
- **Persistence** — save each `context` result to a database or file to build a patient history
- **API layer** — wrap `HealthcareOrchestrator.run()` in a Flask/FastAPI endpoint to call it from a web front end (like the Pulse dashboard from the companion project)
- **Parallel agents** — if two agents don't depend on each other's output (e.g. symptom analysis and a separate insurance-eligibility check), run them concurrently with `asyncio` or threads instead of sequentially

## Disclaimer
This is a demo/starter architecture for learning multi-agent design patterns.
It does not provide medical diagnoses and is not a substitute for professional care.
