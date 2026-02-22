import asyncio
from app.modules.website.website_scraper import WebsiteScraper

async def test():
    print("Testing WebsiteScraper...")
    scraper = WebsiteScraper()
    results = await scraper.scrape("anthropic.com")
    print(f"Scraped {len(results)} pages")
    for url in results.keys():
        print("  -", url)

if __name__ == "__main__":
    asyncio.run(test())
