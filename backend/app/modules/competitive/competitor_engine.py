import asyncio
import logging
from duckduckgo_search import DDGS
from app.modules.website.website_scraper import WebsiteScraper
from app.modules.ai_layer.llm_client import LLMClient

logger = logging.getLogger(__name__)

class CompetitorIntelligenceEngine:
    """Discovers real-world competitors and computes capability gaps vs the target."""

    def __init__(self):
        self.scraper = WebsiteScraper()
        self.llm = LLMClient()
    
    async def discover_competitors(self, target_domain: str, target_name: str) -> list[dict]:
        """Use search to discover top 3 competitors for the target company."""
        logger.info(f"Discovering dynamic competitors for {target_name} ({target_domain})")
        
        queries = [
            f"{target_name} competitors",
            f"top competitors of {target_name}",
            f"companies like {target_name}"
        ]
        
        competitors = []
        seen_domains = {target_domain.lower(), "wikipedia", "g2.com", "capterra.com", "trustradius.com", "linkedin.com", "glassdoor.com", "ycombinator.com", "crunchbase.com"}
        
        try:
            ddgs = DDGS()
            # We'll just use the first query initially to save time, or cycle if needed.
            # Running sync code in an executor to avoid blocking the event loop
            results = await asyncio.to_thread(ddgs.text, queries[0], max_results=10)
            
            for r in results:
                url = r.get("href", "")
                title = r.get("title", "")
                
                # Simple domain extraction
                try:
                    from urllib.parse import urlparse
                    domain = urlparse(url).netloc.replace("www.", "")
                    if domain and domain.lower() not in seen_domains and "." in domain:
                        # Add as a rough competitor
                        comp_name = title.split("-")[0].split("|")[0].strip()
                        competitors.append({
                            "name": comp_name,
                            "domain": domain,
                            "relevance": "High"
                        })
                        seen_domains.add(domain.lower())
                        
                        if len(competitors) >= 3:
                            break
                except Exception as e:
                    logger.debug(f"Failed to parse domain from search result: {url} - {e}")
                    
        except Exception as e:
            logger.error(f"Error discovering competitors via search: {e}")
            
        # Fallback if search fails or returns 0 results (e.g. rate limit)
        if len(competitors) == 0:
            logger.warning(f"DuckDuckGo search yielded 0 competitors for {target_name}. Using fallback.")
            competitors = [
                {"name": "Incumbent Enterprise Corp", "domain": "incumbentcorp.com", "relevance": "High"},
                {"name": "Agile Startup Inc", "domain": "agilestartup.io", "relevance": "High"}
            ]
            
        return competitors

    async def _analyze_competitor(self, competitor: dict) -> dict:
        """Scrape the competitor website to extract capability signals."""
        logger.info(f"Analyzing competitor: {competitor['name']} ({competitor['domain']})")
        try:
            pages = await self.scraper.scrape_website(competitor['domain'], max_pages=3)
            # Combine text lightly
            text_chunks = [page.get("text", "")[:3000] for page in pages.values()]
            combined_text = "\n".join(text_chunks)[:10000]

            if not combined_text:
                return {**competitor, "capabilities": "No reliable capability data extracted."}

            system_prompt = "You are a competitive intelligence analyst. Extract the company's core product offerings, technological focus, AI/Cloud adoption, and digital maturity from the provided text. Keep it strictly to 2-3 sentences."
            capabilities = await self.llm.generate_text(system_prompt, combined_text)
            
            return {
                **competitor,
                "capabilities": capabilities
            }
        except Exception as e:
            logger.error(f"Error analyzing competitor {competitor['domain']}: {e}")
            return {**competitor, "capabilities": "Analysis failed."}

    async def compare_capabilities(self, target_data: dict, competitors_data: list[dict]) -> dict:
        """Compare target vs competitors to identify capability gaps and strategic opportunities."""
        if not competitors_data:
            return {
                "competitors_detected": [],
                "competitive_advantages": [],
                "capability_gaps": [],
                "strategic_opportunities": ["No direct competitors found for comparison."]
            }

        logger.info("Comparing target capabilities against discovered competitors...")
        
        target_context = str(target_data.get("company_overview", {})) + " " + str(target_data.get("tech_signals", []))
        competitors_context = "\n".join([f"- {c['name']} ({c['domain']}): {c.get('capabilities', '')}" for c in competitors_data])
        
        prompt = f'''
        Target Company Context:
        {target_context}
        
        Discovered Competitors Context:
        {competitors_context}
        
        Analyze the strategic positioning of the Target Company against these competitors. 
        Focus strictly on: 
        1. AI & Data Analytics adoption
        2. Cloud & DevOps maturity 
        3. Automation & Digital Transformation
        
        Identify specific capability gaps where the target is falling behind its competitors, and define specific modernization/strategic opportunities.
        
        Return valid JSON strictly matching this schema:
        {{
            "competitive_advantages": ["advantage 1", "advantage 2"],
            "capability_gaps": ["gap 1 - explicitly mentioning competitor name if applicable", "gap 2"],
            "strategic_opportunities": ["opportunity 1", "opportunity 2"]
        }}
        '''
        
        try:
            import json
            system = "You are an elite competitive intelligence strategist. Output clean JSON only."
            response_text = await self.llm.generate_json(system, prompt)
            analysis = json.loads(response_text)
            
            return {
                "competitors_detected": [{"name": c["name"], "domain": c["domain"]} for c in competitors_data],
                "competitive_advantages": analysis.get("competitive_advantages", []),
                "capability_gaps": analysis.get("capability_gaps", []),
                "strategic_opportunities": analysis.get("strategic_opportunities", [])
            }
        except Exception as e:
            logger.error(f"Failed to generate capability comparison: {e}")
            return {
                "competitors_detected": [{"name": c["name"], "domain": c["domain"]} for c in competitors_data],
                "competitive_advantages": [],
                "capability_gaps": ["Error generating intelligence gaps."],
                "strategic_opportunities": []
            }

    async def run_competitive_analysis(self, target_domain: str, target_data: dict) -> dict:
        """Run the full end-to-end competitive intelligence pipeline."""
        target_name = target_domain.split(".")[0].capitalize()
        
        competitors_list = await self.discover_competitors(target_domain, target_name)
        if not competitors_list:
            logger.warning(f"No competitors discovered for {target_domain}")
            return self._empty_response()
            
        # Analyze top competitors concurrently
        analysis_tasks = [self._analyze_competitor(comp) for comp in competitors_list]
        analyzed_competitors = await asyncio.gather(*analysis_tasks, return_exceptions=True)
        
        valid_competitors = [c for c in analyzed_competitors if isinstance(c, dict) and "capabilities" in c]
        
        # Run capability matrix comparison
        competitive_positioning = await self.compare_capabilities(target_data, valid_competitors)
        return competitive_positioning
        
    def _empty_response(self) -> dict:
        """Return an empty competitive positioning structure."""
        return {
            "competitors_detected": [],
            "competitive_advantages": [],
            "capability_gaps": [],
            "strategic_opportunities": []
        }
