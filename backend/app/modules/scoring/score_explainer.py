"""
Score Explainer — Generates human-readable explanations of lead scores.
"""

import logging

logger = logging.getLogger(__name__)


class ScoreExplainer:
    """Generates human-readable score explanations."""

    def explain(self, score_result: dict) -> str:
        """Generate a narrative explanation of the lead score."""
        total = score_result.get("total_score", 0)
        grade = score_result.get("grade", "C")
        breakdown = score_result.get("breakdown", {})

        parts = [f"This company received a lead score of {total}/100 (Grade: {grade})."]

        # Find strongest and weakest areas
        if breakdown:
            sorted_areas = sorted(
                [(k, v) for k, v in breakdown.items() if k != "synthesis_bonus"],
                key=lambda x: x[1],
                reverse=True,
            )

            if sorted_areas:
                strongest = sorted_areas[0]
                parts.append(
                    f"The strongest signal area is {strongest[0].replace('_', ' ')} "
                    f"(score: {strongest[1]})."
                )

                if len(sorted_areas) > 1:
                    weakest = sorted_areas[-1]
                    parts.append(
                        f"The area with most room for growth is "
                        f"{weakest[0].replace('_', ' ')} (score: {weakest[1]})."
                    )

        # Giant tech company check
        is_giant = score_result.get("is_global_tech_giant", False)
        if is_giant:
            parts.append("This company is a massive global tech giant and falls far outside our target SMB market.")
        elif total >= 75:
            parts.append("This is a HIGH PRIORITY lead — recommend immediate outreach.")
        elif total >= 50:
            parts.append("This is a MODERATE PRIORITY lead — worth pursuing with a tailored approach.")
        elif total >= 30:
            parts.append("This is a LOWER PRIORITY lead — consider nurturing before active outreach.")
        else:
            parts.append("This lead shows limited signals — recommend monitoring for future changes.")

        explanation = " ".join(parts)
        logger.info("Score explanation generated (%d chars)", len(explanation))
        return explanation
