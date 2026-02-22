"""
Reasoning LLM — Generates reasoning traces and PURSUE/MONITOR/PASS verdict.
"""

import json
import logging
from app.modules.ai_layer.llm_client import LLMClient
from app.modules.ai_layer.prompt_templates import REASONING_SYSTEM, REASONING_USER
from app.service_catalog import get_service_catalog_text

logger = logging.getLogger(__name__)


class ReasoningLLM:
    """Generates explainable reasoning traces and a verdict for the analysis."""

    def __init__(self):
        self.llm = LLMClient()

    async def generate_reasoning(
        self,
        domain: str,
        signals: dict,
        score: dict,
        service_matches: list[dict] = None,
        company_name: str = None,
        competitive_data: dict = None,
    ) -> dict:
        """Generate a reasoning trace and verdict.

        Returns:
            Dict with 'reasoning_steps', 'verdict', and 'overall_assessment'.
        """
        # Inject competitive gaps into signals for the prompt
        if competitive_data:
            signals["competitive_positioning"] = competitive_data
        prompt = REASONING_USER.format(
            domain=domain,
            services=get_service_catalog_text(),
            signals=json.dumps(signals, indent=2, default=str),
            score=json.dumps(score, indent=2, default=str),
            service_matches=json.dumps(service_matches or [], indent=2, default=str),
        )

        response = await self.llm.generate_json(
            system_prompt=REASONING_SYSTEM,
            user_prompt=prompt,
        )

        try:
            result = json.loads(response)
            logger.info(
                "Generated reasoning for %s: verdict=%s",
                domain,
                result.get("verdict", {}).get("decision", "unknown"),
            )
            return result
        except json.JSONDecodeError:
            logger.warning("Failed to parse reasoning JSON, using fallback")
            return self._build_fallback(signals, score)

    def _build_fallback(self, signals: dict, score: dict) -> dict:
        """Build fallback reasoning and verdict."""
        total_score = score.get("total_score", 0)

        # Determine verdict from score
        if total_score >= 65:
            decision = "PURSUE"
        elif total_score >= 40:
            decision = "MONITOR"
        else:
            decision = "PASS"

        reasoning_steps = []
        for signal_type in ["growth_signals", "tech_signals", "market_signals"]:
            for signal in signals.get(signal_type, [])[:3]:
                reasoning_steps.append({
                    "signal": signal.get("signal", "Unknown signal"),
                    "source": signal_type.replace("_", " ").title(),
                    "confidence": signal.get("strength", "medium"),
                    "score_impact": 5.0,
                    "reasoning": f"This signal indicates positive {signal_type.split('_')[0]} activity relevant to DataVex services.",
                })

        return {
            "reasoning_steps": reasoning_steps,
            "verdict": {
                "decision": decision,
                "confidence": "medium",
                "justification": f"Based on a lead score of {total_score}/100, this company shows {'strong' if total_score >= 65 else 'moderate' if total_score >= 40 else 'limited'} alignment with DataVex services.",
                "why_now": signals.get("why_now", "Multiple signals indicate current technology investment activity."),
                "risk_factors": ["Analysis based on limited signals — verify with deeper research."],
            },
            "overall_assessment": f"Lead score: {total_score}/100. Decision: {decision}.",
        }
