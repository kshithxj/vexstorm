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
        competitive_data: dict = None,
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

        company_overview = signals.get("company_overview", {})
        company_size = f"Stage: {company_overview.get('stage', 'Unknown')}, Employees: {company_overview.get('employee_estimate', 'Unknown')}"

        prompt = OUTREACH_USER.format(
            domain=domain,
            company_size=company_size,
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
        self, domain: str, decision_maker: dict = None, service_matches: list[dict] = None, signals: dict = None
    ) -> dict:
        """Build a highly structured fallback outreach plan when LLM is offline."""
        company_name = domain.split(".")[0].capitalize()
        dm_name = decision_maker.get("name", "there") if decision_maker else "there"
        dm_title = decision_maker.get("title", "Engineering Leader") if decision_maker else "Engineering Leader"
        
        signals = signals or {}
        overview = signals.get("company_overview", {})
        stage = overview.get("stage", "Growth").lower()

        top_service = "technology services"
        if service_matches:
            top_service = service_matches[0].get("service", "Cloud & DevOps")

        # Dynamic cadence mapping
        if stage in ["enterprise", "mature"]:
            delay_1 = 3
            delay_2 = 10
        else:
            delay_1 = 1
            delay_2 = 4

        return {
            "target_decision_maker": {
                "name": dm_name,
                "title": dm_title,
                "why_this_person": f"As the {dm_title}, they oversee technology adoption at {company_name}.",
            },
            "approach": f"Highly tailored, value-led approach targeting their {stage} market positioning.",
            "timing": "Immediate — capitalize on current infrastructure expansion signals.",
            "channels": ["Email", "LinkedIn"],
            "talking_points": [
                f"Acknowledge {company_name}'s recent momentum and identified technology footprint.",
                f"Highlight specific gaps in their current infrastructure maturity vs top competitors.",
                f"Position DataVex's {top_service} as the accelerator for their roadmap.",
            ],
            "sequence": [
                {"day": 1, "channel": "LinkedIn", "action": f"Connect with {dm_name} referencing shared interest in scalable architecture."},
                {"day": delay_1, "channel": "Email", "action": "Send highly-researched initial pitch mapping our services to their tech stack."},
                {"day": delay_2, "channel": "Email", "action": "Follow up with a concrete case study or intelligent insight about their competitors."}
            ],
            "email_drafts": [
                {
                    "type": "initial",
                    "subject": f"Scaling {company_name}'s infrastructure for next-level growth",
                    "body": (
                        f"Hi {dm_name},\n\n"
                        f"I've been analyzing {company_name}'s recent technical trajectory. "
                        f"Noticing your rapid expansion—particularly the focus on scaling your application architecture—"
                        f"I wanted to reach out directly.\n\n"
                        f"Many {stage}-stage companies hit frustrating bottlenecks scaling their environments. "
                        f"At DataVex, we specialize in exactly this flavor of {top_service}. "
                        f"We recently helped a similar organization reduce their infrastructure overhead while increasing deployment velocity.\n\n"
                        f"Would you be open to a brief 10-minute exchange to see if our capabilities align with your roadmap?\n\n"
                        f"Best regards"
                    ),
                    "tone": "executive",
                },
                {
                    "type": "follow_up",
                    "subject": f"Re: Scaling {company_name}'s infrastructure for next-level growth",
                    "body": (
                        f"Hi {dm_name},\n\n"
                        f"I know things move incredibly fast at a {stage} company like {company_name}. "
                        f"While reviewing your market positioning, one thing that stood out is the opportunity to significantly optimize your data pipelines versus some of your legacy competitors.\n\n"
                        f"I have a specific strategy brief mapping DataVex {top_service} offerings directly to your operational footprint. "
                        f"Is this something you or your team would find valuable this week?\n\n"
                        f"Best regards"
                    ),
                    "tone": "professional",
                },
            ],
            "personalization_notes": [
                "Swap the generic 'application architecture' for their actual backend framework (e.g., AWS/GCP based on scans).",
                "Explicitly name-drop a recent news event or product launch in the first paragraph.",
            ],
        }
