"""
Website Signal Builder — Builds intelligence signals from parsed website data.
"""

import logging

logger = logging.getLogger(__name__)


class WebsiteSignalBuilder:
    """Transforms parsed website data into actionable signals."""

    def build_signals(self, parsed_data: dict) -> dict:
        """Build intelligence signals from parsed website content."""
        signals = {
            "growth_indicators": [],
            "technology_signals": [],
            "company_info": {},
            "content_analysis": {},
        }

        # Company info
        signals["company_info"] = {
            "title": parsed_data.get("title", ""),
            "description": parsed_data.get("description", ""),
            "pages_found": parsed_data.get("page_count", 0),
        }

        # Technology signals
        techs = parsed_data.get("technologies_detected", [])
        if techs:
            signals["technology_signals"] = [
                {
                    "signal": f"Uses {tech}",
                    "category": "technology",
                    "confidence": "high",
                    "source": "website_html",
                }
                for tech in techs
            ]

        # Growth indicators from content
        growth_keywords = [
            "expanding", "hiring", "series", "funding", "launch",
            "new office", "partnership", "growth", "scale", "enterprise",
        ]
        paragraphs = parsed_data.get("paragraphs", [])
        for para in paragraphs:
            para_lower = para.lower()
            for keyword in growth_keywords:
                if keyword in para_lower:
                    signals["growth_indicators"].append({
                        "signal": f"Growth keyword '{keyword}' detected",
                        "evidence": para[:200],
                        "confidence": "medium",
                        "source": "website_content",
                    })
                    break

        # Content analysis
        signals["content_analysis"] = {
            "headings_count": len(parsed_data.get("headings", [])),
            "paragraphs_count": len(paragraphs),
            "tech_stack_size": len(techs),
        }

        logger.info(
            "Built %d growth indicators, %d tech signals",
            len(signals["growth_indicators"]),
            len(signals["technology_signals"]),
        )

        return signals
