"""
Website Scraper — Fetches raw HTML content from company websites.
"""

import logging
import httpx
from app.config import settings

logger = logging.getLogger(__name__)


class WebsiteScraper:
    """Scrapes company website HTML content."""

    async def scrape(self, domain: str) -> dict:
        """Fetch the main page and key subpages of a company domain."""
        urls = [
            f"https://{domain}",
            f"https://{domain}/about",
            f"https://{domain}/careers",
            f"https://{domain}/products",
        ]

        results = {}
        async with httpx.AsyncClient(
            timeout=settings.REQUEST_TIMEOUT,
            follow_redirects=True,
            headers={"User-Agent": "EnterpriseIntelBot/1.0"},
        ) as client:
            for url in urls:
                try:
                    response = await client.get(url)
                    if response.status_code == 200:
                        results[url] = response.text
                        logger.info("Scraped %s (%d bytes)", url, len(response.text))
                    else:
                        logger.warning("HTTP %d for %s", response.status_code, url)
                except Exception as e:
                    logger.warning("Failed to scrape %s: %s", url, str(e))

        return results
