"""
Scoring Rules — Individual scoring functions for each signal category.
"""

import logging

logger = logging.getLogger(__name__)


class ScoringRules:
    """Defines scoring rules for each intelligence module."""

    def score_website(self, signals: dict) -> float:
        """Score website intelligence signals (0-100)."""
        score = 30.0  # Base score for having a website

        growth = signals.get("growth_indicators", [])
        score += min(len(growth) * 8, 30)

        tech = signals.get("technology_signals", [])
        score += min(len(tech) * 5, 25)

        content = signals.get("content_analysis", {})
        if content.get("headings_count", 0) > 5:
            score += 5.0
        if content.get("paragraphs_count", 0) > 10:
            score += 5.0
        if content.get("tech_stack_size", 0) > 3:
            score += 5.0

        return min(score, 100)

    def score_news(self, signals: dict) -> float:
        """Score news intelligence signals (0-100)."""
        score = 20.0  # Base score

        articles = signals.get("signals", [])
        score += min(len(articles) * 5, 25)

        sentiment = signals.get("sentiment_summary", {})
        positive = sentiment.get("positive", 0)
        negative = sentiment.get("negative", 0)
        score += positive * 10
        score -= negative * 5

        categories = signals.get("categories", {})
        if categories.get("funding", 0) > 0:
            score += 15
        if categories.get("expansion", 0) > 0:
            score += 10
        if categories.get("partnership", 0) > 0:
            score += 10

        return min(max(score, 0), 100)

    def score_hiring(self, signals: dict) -> float:
        """Score hiring intelligence signals (0-100)."""
        job_signals = signals.get("job_signals", signals)
        score = 20.0  # Base score

        total = job_signals.get("total_openings", 0)
        score += min(total * 5, 25)

        velocity = job_signals.get("hiring_velocity", "low")
        velocity_bonus = {"high": 20, "moderate": 10, "low": 0}
        score += velocity_bonus.get(velocity, 0)

        key_signals = job_signals.get("key_signals", [])
        score += min(len(key_signals) * 8, 25)

        return min(score, 100)

    def score_tech(self, signals: dict) -> float:
        """Score technology maturity signals (0-100)."""
        tech_stack = signals.get("tech_stack", {})
        infra = signals.get("infra_maturity", {})
        score = 20.0  # Base score

        maturity = infra.get("maturity_level", "basic")
        maturity_bonus = {"advanced": 30, "intermediate": 20, "basic": 5}
        score += maturity_bonus.get(maturity, 0)

        stack = tech_stack.get("stack", {})
        score += min(len(stack) * 8, 30)

        primary = tech_stack.get("primary_technologies", [])
        score += min(len(primary) * 3, 20)

        return min(score, 100)
