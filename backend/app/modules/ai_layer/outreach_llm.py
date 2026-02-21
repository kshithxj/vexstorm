"""
Outreach LLM — Generates personalized outreach plans using LLM.
"""

import json
import logging
from app.modules.ai_layer.llm_client import LLMClient
from app.modules.ai_layer.prompt_templates import OUTREACH_SYSTEM, OUTREACH_USER

logger = logging.getLogger(__name__)


class OutreachLLM:
    """Generates personalized outreach strategies using LLM."""

    def __init__(self):
        self.llm = LLMClient()

    async def generate_outreach(
        self,
        domain: str,
        signals: dict,
        score: dict,
        services: list[str],
    ) -> dict:
        """Generate a personalized outreach plan."""
        prompt = OUTREACH_USER.format(
            domain=domain,
            services=", ".join(services) if services else "General IT Services",
            signals=json.dumps(signals, indent=2, default=str),
            score=json.dumps(score, indent=2, default=str),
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
            return self._build_fallback_outreach(domain, services)

    def _build_fallback_outreach(self, domain: str, services: list[str]) -> dict:
        """Build a fallback outreach plan."""
        company_name = domain.split(".")[0].capitalize()
        return {
            "approach": "Consultative value-first approach",
            "timing": "Reach out within the next 1-2 weeks while growth signals are strong",
            "channels": ["Email", "LinkedIn"],
            "talking_points": [
                f"Acknowledge {company_name}'s recent growth trajectory",
                "Reference specific technology investments detected",
                f"Connect our {', '.join(services[:2]) if services else 'services'} to their needs",
            ],
            "email_drafts": [
                {
                    "subject": f"Helping {company_name} scale its technology infrastructure",
                    "body": f"Hi,\n\nI noticed {company_name} is making exciting moves in technology and growth. "
                            f"We specialize in {', '.join(services[:2]) if services else 'IT consulting'} and have "
                            f"helped similar companies accelerate their technical roadmap.\n\n"
                            f"Would you be open to a brief conversation about how we might support your team?\n\n"
                            f"Best regards",
                    "tone": "professional",
                },
            ],
            "personalization_notes": [
                "Reference specific technologies detected in their stack",
                "Mention growth signals from recent news",
            ],
        }
