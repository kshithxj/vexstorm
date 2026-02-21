"""
Website Scraper — Uses Crawlee to crawl company websites with anti-bot
handling, automatic retries, and smart link discovery.
"""

import asyncio
import logging
from datetime import timedelta
from crawlee.crawlers import BeautifulSoupCrawler, BeautifulSoupCrawlingContext
from crawlee import ConcurrencySettings
from app.config import settings

logger = logging.getLogger(__name__)


class WebsiteScraper:
    """Crawls company websites using Crawlee's BeautifulSoupCrawler."""

    # Key subpages to seed the crawl with
    SEED_PATHS = ["/", "/about", "/careers", "/products"]

    # Max pages to crawl per domain
    MAX_PAGES = 10

    async def scrape(self, domain: str) -> dict:
        """Crawl the company domain and return {url: html} for each page."""
        seed_urls = [f"https://{domain}{path}" for path in self.SEED_PATHS]
        results = {}

        crawler = BeautifulSoupCrawler(
            max_requests_per_crawl=self.MAX_PAGES,
            request_handler_timeout=timedelta(seconds=settings.REQUEST_TIMEOUT),
            concurrency_settings=ConcurrencySettings(
                max_concurrency=5,
                min_concurrency=1,
                desired_concurrency=1,
            ),
        )

        @crawler.router.default_handler
        async def request_handler(context: BeautifulSoupCrawlingContext) -> None:
            url = context.request.url
            context.log.info(f"Crawling {url}")

            # Store the full page HTML
            results[url] = str(context.soup)

            # Auto-discover links within the same domain (stays on-domain)
            await context.enqueue_links(
                strategy="same-domain",
            )

        try:
            await crawler.run(seed_urls)
            logger.info(
                "Crawlee scraped %d pages for %s", len(results), domain
            )
        except Exception as e:
            logger.error("Crawlee crawl failed for %s: %s", domain, str(e))

        return results
