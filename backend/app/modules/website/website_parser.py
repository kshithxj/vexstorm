"""
Website Parser — Extracts structured information from raw HTML.
"""

import logging
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


class WebsiteParser:
    """Parses HTML content and extracts structured company data."""

    def parse(self, scraped_pages: dict) -> dict:
        """Parse all scraped pages and extract key information."""
        parsed = {
            "title": "",
            "description": "",
            "headings": [],
            "paragraphs": [],
            "links": [],
            "technologies_detected": [],
            "contact_info": {},
            "social_links": {},
            "page_count": len(scraped_pages),
        }

        for url, html in scraped_pages.items():
            try:
                soup = BeautifulSoup(html, "html.parser")
                self._extract_metadata(soup, parsed)
                self._extract_content(soup, parsed)
                self._extract_technologies(html, parsed)
            except Exception as e:
                logger.warning("Failed to parse %s: %s", url, str(e))

        return parsed

    def _extract_metadata(self, soup: BeautifulSoup, parsed: dict):
        """Extract page metadata (title, description)."""
        if not parsed["title"]:
            title_tag = soup.find("title")
            if title_tag:
                parsed["title"] = title_tag.get_text(strip=True)

        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc and not parsed["description"]:
            parsed["description"] = meta_desc.get("content", "")

    def _extract_content(self, soup: BeautifulSoup, parsed: dict):
        """Extract headings and paragraph content."""
        for h in soup.find_all(["h1", "h2", "h3"]):
            text = h.get_text(strip=True)
            if text and text not in parsed["headings"]:
                parsed["headings"].append(text)

        for p in soup.find_all("p"):
            text = p.get_text(strip=True)
            if text and len(text) > 30:
                parsed["paragraphs"].append(text[:500])

    def _extract_technologies(self, html: str, parsed: dict):
        """Detect technologies from HTML content."""
        tech_markers = {
            "React": ["react", "reactjs", "__NEXT_DATA__"],
            "Vue.js": ["vue.js", "vuejs"],
            "Angular": ["ng-app", "angular"],
            "WordPress": ["wp-content", "wordpress"],
            "Shopify": ["shopify", "cdn.shopify.com"],
            "AWS": ["amazonaws.com", "aws-"],
            "Google Cloud": ["googleapis.com", "gcp"],
            "Cloudflare": ["cloudflare", "cf-ray"],
            "HubSpot": ["hubspot", "hs-scripts"],
            "Salesforce": ["salesforce", "pardot"],
            "Stripe": ["stripe.com", "stripe.js"],
            "Intercom": ["intercom", "intercomcdn"],
            "Segment": ["segment.com", "analytics.js"],
        }

        html_lower = html.lower()
        for tech, markers in tech_markers.items():
            if any(m in html_lower for m in markers):
                if tech not in parsed["technologies_detected"]:
                    parsed["technologies_detected"].append(tech)
