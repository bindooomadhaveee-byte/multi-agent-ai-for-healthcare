"""
base_agent.py
-------------
Shared interface every agent implements, plus an optional hook for calling
a real LLM (Claude) instead of the built-in rule-based logic.

To go from "rule-based demo" to "real multi-agent AI":
  1. `pip install anthropic`
  2. Set the ANTHROPIC_API_KEY environment variable
  3. Each agent's `run()` method already checks `self.llm_available` and
     will call `self.call_llm(prompt)` when a key is present — extend the
     prompt used in each agent to taste.
"""

import os
import json

try:
    import anthropic
    _ANTHROPIC_IMPORTED = True
except ImportError:
    _ANTHROPIC_IMPORTED = False


class BaseAgent:
    """Every agent in the system implements `run(context) -> context`."""

    name = "base_agent"
    role = "Generic agent"

    def __init__(self):
        self.llm_available = _ANTHROPIC_IMPORTED and bool(os.environ.get("ANTHROPIC_API_KEY"))
        if self.llm_available:
            self._client = anthropic.Anthropic()

    def call_llm(self, prompt: str, system: str = "", max_tokens: int = 400) -> str:
        """Call Claude for agents that have opted into real LLM reasoning."""
        if not self.llm_available:
            raise RuntimeError(
                f"{self.name}: no ANTHROPIC_API_KEY set — running in rule-based mode instead."
            )
        response = self._client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(block.text for block in response.content if block.type == "text")

    def run(self, context: dict) -> dict:
        """Override in subclasses. Must return the (possibly updated) context."""
        raise NotImplementedError

    def log(self, message: str):
        print(f"  [{self.name}] {message}")
