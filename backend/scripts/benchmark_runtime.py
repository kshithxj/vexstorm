"""
Benchmark Runtime — Measures execution time of each pipeline phase.
"""

import asyncio
import time
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


async def benchmark():
    """Benchmark individual pipeline steps."""
    print("⏱  Pipeline Runtime Benchmark")
    print("=" * 50)

    from app.modules.website.website_scraper import WebsiteScraper
    from app.modules.news.news_fetcher import NewsFetcher
    from app.modules.hiring_tech.hiring_scraper import HiringScraper

    domain = "example.com"

    # Website scraping
    start = time.time()
    scraper = WebsiteScraper()
    await scraper.scrape(domain)
    website_time = time.time() - start
    print(f"  Website Scraping:  {website_time:.2f}s")

    # News fetching
    start = time.time()
    fetcher = NewsFetcher()
    await fetcher.fetch(domain)
    news_time = time.time() - start
    print(f"  News Fetching:     {news_time:.2f}s")

    # Hiring scraping
    start = time.time()
    hscraper = HiringScraper()
    await hscraper.scrape(domain)
    hiring_time = time.time() - start
    print(f"  Hiring Scraping:   {hiring_time:.2f}s")

    total = website_time + news_time + hiring_time
    print("=" * 50)
    print(f"  Total (sequential): {total:.2f}s")
    print(f"  Estimated parallel: {max(website_time, news_time, hiring_time):.2f}s")


if __name__ == "__main__":
    asyncio.run(benchmark())
