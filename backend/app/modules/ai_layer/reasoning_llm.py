"""
Reasoning LLM — Generates reasoning traces explaining score contributions.
"""

import json
import logging
from app.modules.ai_layer.llm_client import LLMClient
from app.modules.ai_layer.prompt_templates import REASONING_SYSTEM, REASONING_USER

logger = logging.getLogger(__name__)


class ReasoningLLM:
    """Generates explainable reasoning traces for the analysis."""

    def __init__(self):
        self.llm = LLMClient()

    async def generate_reasoning(
        self,
        domain: str,
        signals: dict,
        score: dict,
    ) -> list[dict]:
        """Generate a reasoning trace explaining the analysis."""
        prompt = REASONING_USER.format(
            domain=domain,
            signals=json.dumps(signals, indent=2, default=str),
            score=json.dumps(score, indent=2, default=str),
        )

        response = await self.llm.generate_json(
            system_prompt=REASONING_SYSTEM,
            user_prompt=prompt,
        )

        try:
            result = json.loads(response)
            reasoning_steps = result.get("reasoning_steps", [])
            logger.info("Generated %d reasoning steps for %s", len(reasoning_steps), domain)
            return reasoning_steps
        except json.JSONDecodeError:
            logger.warning("Failed to parse reasoning JSON, using fallback")
            return self._build_fallback_reasoning(signals, score)

    def _build_fallback_reasoning(self, signals: dict, score: dict) -> list[dict]:
        """Build fallback reasoning steps."""
        steps = []
        for signal_type in ["growth_signals", "tech_signals", "market_signals"]:
            for signal in signals.get(signal_type, [])[:3]:
                steps.append({
                    "signal": signal.get("signal", "Unknown signal"),
                    "source": signal_type.replace("_", " ").title(),
                    "confidence": signal.get("strength", "medium"),
                    "score_impact": 5.0,
                    "reasoning": f"This signal indicates positive {signal_type.split('_')[0]} activity.",
                })
        return steps
