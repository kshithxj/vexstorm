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
        domain: str = "",
        website_signals: dict = None,
        news_signals: dict = None,
        hiring_signals: dict = None,
        synthesized: dict = None,
        competitive_data: dict = None,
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

        # Apply synthesis attributes (no longer adds to score to ensure determinism)
        synthesis_bonus = 0.0
        
        # Apply competitive attributes (strict deterministic calculation)
        competitive_bonus = self.rules.score_competitive(competitive_data)
        
        company_overview = synthesized.get("company_overview", {})
        
        # Apply company scale penalty to aggressively down-vote Large/Enterprise firms
        scale_penalty = self.rules.score_company_size_penalty(company_overview)
        
        # Add bonuses and penalties to the total, cap at 100, floor at 0
        total = max(min(total + competitive_bonus + scale_penalty, 100.0), 0.0)

        # Tech giant penalty: clamp score extremely low for non-target massive companies
        is_global_tech_giant = company_overview.get("is_global_tech_giant", False)
        
        # Hardcoded fallback list for massive domains
        GIANT_DOMAINS = ["amazon.com", "google.com", "microsoft.com", "apple.com", "meta.com", "facebook.com", "netflix.com", "salesforce.com", "oracle.com", "ibm.com", "sap.com"]
        if any(gd in domain.lower() for gd in GIANT_DOMAINS):
            is_global_tech_giant = True

        if is_global_tech_giant:
            total = min(total, 15.0)
            logger.info("Applied global tech giant penalty to score for domain: %s", domain)
        else:
            total = min(total, 100)

        result = {
            "total_score": round(total, 1),
            "grade": self._score_to_grade(total),
            "breakdown": {
                "website_signals": round(website_score, 1),
                "news_signals": round(news_score, 1),
                "hiring_signals": round(hiring_score, 1),
                "tech_signals": round(tech_score, 1),
                "synthesis_bonus": round(synthesis_bonus, 1),
                "competitive_bonus": round(competitive_bonus, 1),
                "scale_penalty": round(scale_penalty, 1),
            },
            "is_global_tech_giant": is_global_tech_giant,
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
