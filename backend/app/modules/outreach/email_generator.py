"""
Email Generator — Generates personalized email content for outreach.
"""

import logging

logger = logging.getLogger(__name__)


class EmailGenerator:
    """Generates personalized outreach emails."""

    def generate_initial_email(self, company_name: str, signals: dict, services: list[str]) -> dict:
        """Generate an initial outreach email."""
        service_text = ", ".join(services[:2]) if services else "technology consulting"
        top_signal = ""
        comp_gaps = signals.get("competitive_gaps", [])
        competitor_hook = ""
        if comp_gaps and len(comp_gaps) > 0:
            competitor_hook = f" While reviewing your market positioning, I noticed some capability gaps compared to competitors — specifically around {comp_gaps[0].lower().strip()}."

        subject = f"Helping {company_name} accelerate its technology goals"
        body = (
            f"Hi,\n\n"
            f"I've been following {company_name}'s recent progress"
            f"{f' — particularly around {top_signal.lower()}' if top_signal else ''}. "
            f"It's impressive to see the momentum.{competitor_hook}\n\n"
            f"We specialize in {service_text} and have helped companies at a similar stage "
            f"accelerate their technical roadmap while maintaining quality.\n\n"
            f"Would you be open to a brief 15-minute conversation to explore if there's a fit?\n\n"
            f"Best regards"
        )

        return {"subject": subject, "body": body, "tone": "professional"}

    def generate_followup_email(self, company_name: str, signals: dict) -> dict:
        """Generate a follow-up email."""
        tech = signals.get("tech_signals", [])
        tech_mention = tech[0].get("signal", "") if tech else ""

        comp_gaps = signals.get("competitive_gaps", [])
        gap_mention = ""
        if len(comp_gaps) > 1:
            gap_mention = f" Closing the gap in {comp_gaps[1].lower().strip()} could give you a significant edge."

        subject = f"Quick follow-up — {company_name}"
        body = (
            f"Hi,\n\n"
            f"I wanted to follow up on my previous note. "
            f"I noticed {company_name} is "
            f"{'investing in ' + tech_mention.lower() if tech_mention else 'growing its technical capabilities'}.{gap_mention}\n\n"
            f"We've recently helped a similar company reduce deployment time by 60%.\n\n"
            f"Happy to share a quick case study if helpful. No pressure at all.\n\n"
            f"Best regards"
        )

        return {"subject": subject, "body": body, "tone": "friendly"}
