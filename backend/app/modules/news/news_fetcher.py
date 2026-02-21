"""
News Fetcher — Fetches recent news articles about a company.
"""

import logging
import httpx
from app.config import settings

logger = logging.getLogger(__name__)


class NewsFetcher:
    """Fetches recent news articles about a company domain."""

    NEWS_API_URL = "https://newsapi.org/v2/everything"

    async def fetch(self, domain: str) -> list[dict]:
        """Fetch recent news articles for a given domain/company."""
        company_name = domain.split(".")[0].capitalize()

        if not settings.NEWS_API_KEY:
            logger.warning("NEWS_API_KEY not set, returning mock data")
            return self._get_mock_articles(company_name)

        try:
            async with httpx.AsyncClient(timeout=settings.REQUEST_TIMEOUT) as client:
                response = await client.get(
                    self.NEWS_API_URL,
                    params={
                        "q": company_name,
                        "sortBy": "publishedAt",
                        "pageSize": 10,
                        "language": "en",
                        "apiKey": settings.NEWS_API_KEY,
                    },
                )
                data = response.json()
                articles = data.get("articles", [])
                logger.info("Fetched %d articles for %s", len(articles), company_name)
                return articles
        except Exception as e:
            logger.error("News fetch failed for %s: %s", domain, str(e))
            return self._get_mock_articles(company_name)

    def _get_mock_articles(self, company_name: str) -> list[dict]:
        """Return mock articles for development/testing."""
        return [
            {
                "title": f"{company_name} Announces Major Expansion Plans",
                "description": f"{company_name} is expanding operations into new markets with significant investment.",
                "source": {"name": "TechCrunch"},
                "publishedAt": "2026-02-15T10:00:00Z",
                "url": f"https://example.com/news/{company_name.lower()}-expansion",
            },
            {
                "title": f"{company_name} Raises Series B Funding",
                "description": f"{company_name} secures $50M in Series B to accelerate product development.",
                "source": {"name": "Bloomberg"},
                "publishedAt": "2026-02-10T08:00:00Z",
                "url": f"https://example.com/news/{company_name.lower()}-funding",
            },
            {
                "title": f"{company_name} Partners with Leading Cloud Provider",
                "description": f"{company_name} announces strategic partnership for cloud infrastructure.",
                "source": {"name": "Reuters"},
                "publishedAt": "2026-02-05T12:00:00Z",
                "url": f"https://example.com/news/{company_name.lower()}-partnership",
            },
        ]
