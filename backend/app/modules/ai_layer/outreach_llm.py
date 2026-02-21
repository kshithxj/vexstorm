"""
Outreach LLM — Generates personalized outreach plans targeting a specific decision-maker.
"""

import json
import logging
from app.modules.ai_layer.llm_client import LLMClient
from app.modules.ai_layer.prompt_templates import OUTREACH_SYSTEM, OUTREACH_USER
from app.service_catalog import get_service_catalog_text

logger = logging.getLogger(__name__)


class OutreachLLM:
    """Generates personalized outreach strategies targeting specific decision-makers."""

    def __init__(self):
        self.llm = LLMClient()

    async def generate_outreach(
        self,
        domain: str,
        signals: dict,
        score: dict,
        decision_maker: dict = None,
        service_matches: list[dict] = None,
    ) -> dict:
        """Generate a personalized outreach plan.

        Args:
            domain: Company domain.
            signals: Synthesized intelligence signals.
            score: Lead score with verdict.
            decision_maker: Target person dict with name/title.
            service_matches: Matched DataVex services.
        """
        dm_text = "No specific decision-maker identified. Generate outreach for a likely CTO or VP Engineering."
        if decision_maker:
            dm_text = f"Name: {decision_maker.get('name', 'Unknown')}\nTitle: {decision_maker.get('title', 'Unknown')}\nSource: {decision_maker.get('source', 'website')}"

        prompt = OUTREACH_USER.format(
            domain=domain,
            decision_maker=dm_text,
            services=get_service_catalog_text(),
            signals=json.dumps(signals, indent=2, default=str),
            score=json.dumps(score, indent=2, default=str),
            service_matches=json.dumps(service_matches or [], indent=2, default=str),
        )

        response = await self.llm.generate_json(
            system_prompt=OUTREACH_SYSTEM,
            user_prompt=prompt,
        )

        try:
            result = json.loads(response)
            logger.info("Outreach plan generated for %s", domain)
            return result
        except json.JSONDecodeError:
            logger.warning("Failed to parse outreach JSON, using fallback")
            return self._build_fallback(domain, decision_maker, service_matches)

    def _build_fallback(
        self, domain: str, decision_maker: dict = None, service_matches: list[dict] = None,
    ) -> dict:
        """Build a fallback outreach plan."""
        company_name = domain.split(".")[0].capitalize()
        dm_name = decision_maker.get("name", "there") if decision_maker else "there"
        dm_title = decision_maker.get("title", "") if decision_maker else ""

        top_service = "technology services"
        if service_matches:
            top_service = service_matches[0].get("service", "technology services")

        return {
            "target_decision_maker": {
                "name": dm_name,
                "title": dm_title,
                "why_this_person": f"Identified as the key technology decision-maker at {company_name}.",
            },
            "approach": "Consultative value-first approach",
            "timing": "Reach out within the next 1-2 weeks while growth signals are strong",
            "channels": ["Email", "LinkedIn"],
            "talking_points": [
                f"Acknowledge {company_name}'s recent growth trajectory",
                "Reference specific technology investments detected",
                f"Connect DataVex's {top_service} to their needs",
            ],
            "email_drafts": [
                {
                    "type": "initial",
                    "subject": f"Helping {company_name} scale its technology infrastructure",
                    "body": (
                        f"Hi {dm_name},\n\n"
                        f"I noticed {company_name} is making exciting moves in technology and growth. "
                        f"We at DataVex specialize in {top_service} and have helped similar companies "
                        f"accelerate their technical roadmap.\n\n"
                        f"Would you be open to a brief conversation about how we might support your team?\n\n"
                        f"Best regards"
                    ),
                    "tone": "professional",
                },
                {
                    "type": "follow_up",
                    "subject": f"Quick follow-up — {company_name} + DataVex",
                    "body": (
                        f"Hi {dm_name},\n\n"
                        f"Just following up on my earlier note. I've been following {company_name}'s "
                        f"growth and believe there's a strong fit with what we do at DataVex.\n\n"
                        f"Happy to share a few ideas if you have 15 minutes this week.\n\n"
                        f"Best regards"
                    ),
                    "tone": "casual",
                },
            ],
            "personalization_notes": [
                "Reference specific technologies detected in their stack",
                "Mention growth signals from recent news",
            ],
        }
