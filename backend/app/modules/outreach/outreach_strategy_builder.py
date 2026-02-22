"""
Outreach Strategy Builder — Builds complete outreach strategies from signals and LLM output.
"""

import logging

logger = logging.getLogger(__name__)


class OutreachStrategyBuilder:
    """Builds comprehensive outreach strategies."""

    def build_strategy(self, domain: str, signals: dict, outreach_plan: dict, competitive_data: dict = None) -> dict:
        """Build a complete outreach strategy combining signals and LLM output."""
        company_name = domain.split(".")[0].capitalize()
        competitive_data = competitive_data or {}

        strategy = {
            "company": company_name,
            "domain": domain,
            "approach": outreach_plan.get("approach", "Value-first consultative approach"),
            "timing": outreach_plan.get("timing", "Within 1-2 weeks"),
            "channels": outreach_plan.get("channels", ["Email", "LinkedIn"]),
            "talking_points": outreach_plan.get("talking_points", []),
            "sequence": outreach_plan.get("sequence", []),
            "email_drafts": outreach_plan.get("email_drafts", []),
            "personalization_notes": outreach_plan.get("personalization_notes", []),
            "competitive_gaps": competitive_data.get("capability_gaps", []),
            "signal_hooks": self._extract_signal_hooks(signals),
        }

        logger.info("Built outreach strategy for %s", domain)
        return strategy

    def _extract_signal_hooks(self, signals: dict) -> list[str]:
        """Extract conversation hooks from signals."""
        hooks = []

        for signal in signals.get("growth_signals", [])[:2]:
            hooks.append(f"Growth: {signal.get('signal', '')}")

        for signal in signals.get("tech_signals", [])[:2]:
            hooks.append(f"Technology: {signal.get('signal', '')}")

        for signal in signals.get("market_signals", [])[:1]:
            hooks.append(f"Market: {signal.get('signal', '')}")

        return hooks
