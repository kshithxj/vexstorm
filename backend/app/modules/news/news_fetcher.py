"""
News Fetcher — Fetches recent news articles about a company.

Strategy (waterfall):
  1. NewsAPI (if NEWS_API_KEY is set) — richest, structured data
  2. Google News RSS feed (free, no key needed) — basic but real
  3. Mock data (development fallback)
"""

import logging
import httpx
from bs4 import BeautifulSoup
from app.config import settings

logger = logging.getLogger(__name__)


class NewsFetcher:
    """Fetches recent news articles about a company domain."""

    NEWS_API_URL = "https://newsapi.org/v2/everything"
    GOOGLE_NEWS_RSS = "https://news.google.com/rss/search"

    async def fetch(self, domain: str) -> list[dict]:
        """Fetch recent news articles for a given domain/company."""
        company_name = domain.split(".")[0].capitalize()

        # --- Method 1: NewsAPI (requires key) ---
        if settings.NEWS_API_KEY:
            try:
                articles = await self._fetch_newsapi(company_name)
                if articles:
                    logger.info("NewsAPI returned %d articles for %s", len(articles), company_name)
                    return articles
            except Exception as e:
                logger.warning("NewsAPI failed for %s: %s", company_name, str(e))

        # --- Method 2: Google News RSS (free, no key) ---
        try:
            articles = await self._fetch_google_news_rss(company_name)
            if articles:
                logger.info("Google News RSS returned %d articles for %s", len(articles), company_name)
                return articles
        except Exception as e:
            logger.warning("Google News RSS failed for %s: %s", company_name, str(e))

        # --- Method 3: Mock fallback ---
        logger.warning("All news sources failed for %s, returning mock data", domain)
        return self._get_mock_articles(company_name)

    async def _fetch_newsapi(self, company_name: str) -> list[dict]:
        """Fetch from NewsAPI.org (requires API key)."""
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
            return [
                {
                    "title": a.get("title", ""),
                    "description": a.get("description", ""),
                    "source": a.get("source", {}).get("name", "Unknown"),
                    "publishedAt": a.get("publishedAt", ""),
                    "url": a.get("url", ""),
                }
                for a in articles
                if a.get("title")
            ]

    async def _fetch_google_news_rss(self, company_name: str) -> list[dict]:
        """Fetch from Google News RSS feed (free, no API key needed)."""
        async with httpx.AsyncClient(
            timeout=settings.REQUEST_TIMEOUT,
            follow_redirects=True,
        ) as client:
            response = await client.get(
                self.GOOGLE_NEWS_RSS,
                params={
                    "q": company_name,
                    "hl": "en-US",
                    "gl": "US",
                    "ceid": "US:en",
                },
            )

            if response.status_code != 200:
                return []

            soup = BeautifulSoup(response.text, "xml")
            items = soup.find_all("item")

            articles = []
            for item in items[:10]:
                title = item.find("title")
                link = item.find("link")
                pub_date = item.find("pubDate")
                source = item.find("source")
                description = item.find("description")

                articles.append({
                    "title": title.get_text(strip=True) if title else "",
                    "description": self._clean_html(description.get_text()) if description else "",
                    "source": source.get_text(strip=True) if source else "Google News",
                    "publishedAt": pub_date.get_text(strip=True) if pub_date else "",
                    "url": link.get_text(strip=True) if link else "",
                })

            return articles

    def _clean_html(self, text: str) -> str:
        """Strip HTML tags from RSS description."""
        soup = BeautifulSoup(text, "html.parser")
        return soup.get_text(strip=True)[:300]

    def _get_mock_articles(self, company_name: str) -> list[dict]:
        """Return mock articles for development/testing."""
        return [
            {
                "title": f"{company_name} Announces Major Expansion Plans",
                "description": f"{company_name} is expanding operations into new markets with significant investment.",
                "source": "TechCrunch",
                "publishedAt": "2026-02-15T10:00:00Z",
                "url": f"https://example.com/news/{company_name.lower()}-expansion",
            },
            {
                "title": f"{company_name} Raises Series B Funding",
                "description": f"{company_name} secures $50M in Series B to accelerate product development.",
                "source": "Bloomberg",
                "publishedAt": "2026-02-10T08:00:00Z",
                "url": f"https://example.com/news/{company_name.lower()}-funding",
            },
            {
                "title": f"{company_name} Partners with Leading Cloud Provider",
                "description": f"{company_name} announces strategic partnership for cloud infrastructure.",
                "source": "Reuters",
                "publishedAt": "2026-02-05T12:00:00Z",
                "url": f"https://example.com/news/{company_name.lower()}-partnership",
            },
        ]
