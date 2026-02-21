"""
Lead Scoring Engine — Calculates lead scores from intelligence signals.
"""

import logging
from app.config import settings
from app.modules.scoring.scoring_rules import ScoringRules

logger = logging.getLogger(__name__)


class LeadScoringEngine:
    """Calculates lead scores from multiple signal sources."""

    def __init__(self):
        self.rules = ScoringRules()
        self.weights = {
            "website": settings.WEIGHT_WEBSITE_SIGNALS,
            "news": settings.WEIGHT_NEWS_SIGNALS,
            "hiring": settings.WEIGHT_HIRING_SIGNALS,
            "tech": settings.WEIGHT_TECH_SIGNALS,
        }

    def calculate_score(
        self,
        website_signals: dict,
        news_signals: dict,
        hiring_signals: dict,
        synthesized: dict,
    ) -> dict:
        """Calculate overall lead score from all signal sources."""

        # Individual module scores
        website_score = self.rules.score_website(website_signals)
        news_score = self.rules.score_news(news_signals)
        hiring_score = self.rules.score_hiring(hiring_signals)
        tech_score = self.rules.score_tech(hiring_signals)

        # Weighted total
        total = (
            website_score * self.weights["website"]
            + news_score * self.weights["news"]
            + hiring_score * self.weights["hiring"]
            + tech_score * self.weights["tech"]
        )

        # Apply synthesis bonus
        synthesis_bonus = self._synthesis_bonus(synthesized)
        total = min(total + synthesis_bonus, 100)

        result = {
            "total_score": round(total, 1),
            "grade": self._score_to_grade(total),
            "breakdown": {
                "website_signals": round(website_score, 1),
                "news_signals": round(news_score, 1),
                "hiring_signals": round(hiring_score, 1),
                "tech_signals": round(tech_score, 1),
                "synthesis_bonus": round(synthesis_bonus, 1),
            },
            "weights": self.weights,
        }

        logger.info("Lead score: %.1f (%s)", total, result["grade"])
        return result

    def _score_to_grade(self, score: float) -> str:
        """Convert numerical score to letter grade."""
        if score >= 85:
            return "A+"
        elif score >= 75:
            return "A"
        elif score >= 65:
            return "B+"
        elif score >= 55:
            return "B"
        elif score >= 45:
            return "C+"
        elif score >= 35:
            return "C"
        elif score >= 25:
            return "D"
        else:
            return "F"

    def _synthesis_bonus(self, synthesized: dict) -> float:
        """Calculate bonus score from synthesized signals quality."""
        bonus = 0.0
        if synthesized.get("why_now"):
            bonus += 3.0
        growth = synthesized.get("growth_signals", [])
        if len(growth) >= 3:
            bonus += 5.0
        elif len(growth) >= 1:
            bonus += 2.0
        return bonus
