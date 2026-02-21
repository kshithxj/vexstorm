"""
Decision Maker Finder — Identifies key decision-makers from crawled website data.
Extracts names and titles from /about, /team, /leadership pages.
"""

import re
import logging
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


class DecisionMakerFinder:
    """Finds potential decision-makers from crawled company pages."""

    # Titles that indicate decision-making authority, in priority order
    DECISION_MAKER_TITLES = [
        # C-suite
        (r"\bCTO\b|Chief Technology Officer", "CTO", "technology"),
        (r"\bCIO\b|Chief Information Officer", "CIO", "technology"),
        (r"\bCEO\b|Chief Executive Officer", "CEO", "executive"),
        (r"\bCOO\b|Chief Operating Officer", "COO", "operations"),
        (r"\bCFO\b|Chief Financial Officer", "CFO", "finance"),
        (r"\bCMO\b|Chief Marketing Officer", "CMO", "marketing"),
        # VP / SVP level
        (r"VP\s+(?:of\s+)?Engineering|Vice President.*Engineering", "VP Engineering", "technology"),
        (r"VP\s+(?:of\s+)?Technology|Vice President.*Technology", "VP Technology", "technology"),
        (r"VP\s+(?:of\s+)?Product", "VP Product", "product"),
        (r"VP\s+(?:of\s+)?Operations", "VP Operations", "operations"),
        (r"VP\s+(?:of\s+)?IT|VP\s+(?:of\s+)?Information Technology", "VP IT", "technology"),
        # Director level
        (r"Director\s+(?:of\s+)?Engineering", "Director of Engineering", "technology"),
        (r"Director\s+(?:of\s+)?(?:IT|Technology)", "Director of IT", "technology"),
        (r"Director\s+(?:of\s+)?Data", "Director of Data", "technology"),
        (r"Director\s+(?:of\s+)?Infrastructure", "Director of Infrastructure", "technology"),
        # Head / Lead
        (r"Head\s+(?:of\s+)?Engineering", "Head of Engineering", "technology"),
        (r"Head\s+(?:of\s+)?(?:IT|Technology)", "Head of IT", "technology"),
        (r"Head\s+(?:of\s+)?Product", "Head of Product", "product"),
    ]

    # Pages most likely to contain leadership info
    LEADERSHIP_URL_PATTERNS = [
        "about", "team", "leadership", "people", "company", "management",
    ]

    def find(self, scraped_pages: dict) -> list[dict]:
        """Find decision-makers from crawled website pages.

        Args:
            scraped_pages: dict of {url: html_content} from the website scraper.

        Returns:
            List of decision-maker dicts sorted by priority.
        """
        decision_makers = []

        # Prioritize pages likely to contain leadership info
        sorted_pages = self._prioritize_pages(scraped_pages)

        for url, html in sorted_pages:
            try:
                soup = BeautifulSoup(html, "html.parser")
                page_people = self._extract_people(soup, url)
                decision_makers.extend(page_people)
            except Exception as e:
                logger.warning("Failed to extract people from %s: %s", url, str(e))

        # Deduplicate by name
        seen_names = set()
        unique = []
        for dm in decision_makers:
            name_key = dm["name"].lower().strip()
            if name_key not in seen_names and len(name_key) > 2:
                seen_names.add(name_key)
                unique.append(dm)

        # Sort by priority (C-suite first)
        unique.sort(key=lambda x: x.get("priority", 99))

        logger.info("Found %d potential decision-makers", len(unique))
        return unique[:5]  # Top 5 most relevant

    def _prioritize_pages(self, scraped_pages: dict) -> list[tuple]:
        """Sort pages so leadership-related pages come first."""
        leadership_pages = []
        other_pages = []

        for url, html in scraped_pages.items():
            url_lower = url.lower()
            if any(pattern in url_lower for pattern in self.LEADERSHIP_URL_PATTERNS):
                leadership_pages.append((url, html))
            else:
                other_pages.append((url, html))

        return leadership_pages + other_pages

    def _extract_people(self, soup: BeautifulSoup, source_url: str) -> list[dict]:
        """Extract people with titles from a page."""
        people = []

        # Strategy 1: Look for structured team cards/sections
        people.extend(self._extract_from_team_cards(soup, source_url))

        # Strategy 2: Scan all text for title patterns near names
        if not people:
            people.extend(self._extract_from_text_patterns(soup, source_url))

        return people

    def _extract_from_team_cards(self, soup: BeautifulSoup, source_url: str) -> list[dict]:
        """Extract from common team card HTML patterns."""
        people = []

        # Common patterns: div/article with person class + h3 name + p title
        for container_class in [
            "team", "member", "person", "leadership", "staff",
            "executive", "founder", "director",
        ]:
            containers = soup.find_all(
                ["div", "article", "li", "section"],
                class_=lambda c: c and container_class in str(c).lower(),
            )

            for container in containers:
                person = self._parse_person_container(container, source_url)
                if person:
                    people.append(person)

        return people

    def _parse_person_container(self, container, source_url: str) -> dict | None:
        """Parse a single person container element."""
        # Look for name in headings
        name_tag = container.find(["h2", "h3", "h4", "strong"])
        if not name_tag:
            return None

        name = name_tag.get_text(strip=True)
        if not name or len(name) < 3 or len(name) > 60:
            return None

        # Look for title in sibling/child paragraph or span
        title_text = ""
        for sibling in container.find_all(["p", "span", "div"]):
            text = sibling.get_text(strip=True)
            if self._looks_like_title(text):
                title_text = text
                break

        if not title_text:
            return None

        # Match against decision-maker titles
        priority, role_category = self._match_title(title_text)

        return {
            "name": name,
            "title": title_text[:100],
            "role_category": role_category,
            "priority": priority,
            "source": source_url,
        }

    def _extract_from_text_patterns(self, soup: BeautifulSoup, source_url: str) -> list[dict]:
        """Fallback: scan page text for title patterns."""
        people = []
        text = soup.get_text(" ", strip=True)

        for pattern, title_label, category in self.DECISION_MAKER_TITLES:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                # Try to find a name near the title (within ~50 chars before)
                start = max(0, match.start() - 60)
                context = text[start:match.end() + 30]
                name = self._extract_name_near_title(context, match.group())

                if name:
                    priority = self.DECISION_MAKER_TITLES.index(
                        (pattern, title_label, category)
                    )
                    people.append({
                        "name": name,
                        "title": title_label,
                        "role_category": category,
                        "priority": priority,
                        "source": source_url,
                    })

        return people

    def _looks_like_title(self, text: str) -> bool:
        """Check if text looks like a job title."""
        title_words = [
            "officer", "director", "manager", "head", "lead", "vp",
            "president", "chief", "founder", "co-founder", "cto", "ceo",
            "coo", "cfo", "cio", "engineer", "architect",
        ]
        text_lower = text.lower()
        return any(w in text_lower for w in title_words) and len(text) < 100

    def _match_title(self, title_text: str) -> tuple[int, str]:
        """Match a title against known decision-maker patterns. Returns (priority, category)."""
        for i, (pattern, _, category) in enumerate(self.DECISION_MAKER_TITLES):
            if re.search(pattern, title_text, re.IGNORECASE):
                return (i, category)
        return (99, "other")

    def _extract_name_near_title(self, context: str, title: str) -> str | None:
        """Try to extract a person name near a title mention."""
        # Simple heuristic: look for capitalized words before the title
        before_title = context.split(title)[0].strip()
        name_pattern = re.compile(r"([A-Z][a-z]+(?:\s[A-Z][a-z]+){1,3})")
        match = name_pattern.search(before_title)
        return match.group(1) if match else None

    def get_primary_target(self, decision_makers: list[dict], service_focus: str = "technology") -> dict | None:
        """Get the most relevant decision-maker for outreach.

        Args:
            decision_makers: List from find().
            service_focus: Category to prioritize (technology, executive, etc.)
        """
        # Prefer decision-makers matching the service focus
        focused = [dm for dm in decision_makers if dm.get("role_category") == service_focus]
        if focused:
            return focused[0]
        # Otherwise return highest priority
        return decision_makers[0] if decision_makers else None
