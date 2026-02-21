"""
Personalization Mapper — Maps company signals to personalization strategies.
"""

import logging

logger = logging.getLogger(__name__)


class PersonalizationMapper:
    """Maps intelligence signals to personalization opportunities."""

    def map_personalization(self, domain: str, signals: dict) -> dict:
        """Map signals to personalization strategies for outreach."""
        company_name = domain.split(".")[0].capitalize()

        personalization = {
            "company_name": company_name,
            "talking_points": [],
            "ice_breakers": [],
            "value_props": [],
            "avoid_topics": [],
        }

        # Growth-based personalization
        for signal in signals.get("growth_signals", []):
            personalization["talking_points"].append(
                f"Congratulate on: {signal.get('signal', '')}"
            )

        # Tech-based personalization
        for signal in signals.get("tech_signals", []):
            personalization["value_props"].append(
                f"Align with their tech: {signal.get('signal', '')}"
            )

        # Market-based ice breakers
        for signal in signals.get("market_signals", []):
            personalization["ice_breakers"].append(
                f"Reference: {signal.get('signal', '')}"
            )

        # Avoid risk signals
        for signal in signals.get("risk_signals", []):
            personalization["avoid_topics"].append(signal.get("signal", ""))

        logger.info("Mapped %d personalization points for %s", 
            len(personalization["talking_points"]) + len(personalization["value_props"]),
            domain,
        )

        return personalization
