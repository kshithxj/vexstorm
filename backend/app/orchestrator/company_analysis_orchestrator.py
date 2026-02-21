"""
Company Analysis Orchestrator
Coordinates parallel module execution, retry handling, timeout management,
and final aggregation of intelligence signals.
"""

import asyncio
import logging
import time

from app.config import settings
from app.models.request_models import AnalysisRequest
from app.modules.website.website_scraper import WebsiteScraper
from app.modules.website.website_parser import WebsiteParser
from app.modules.website.website_signal_builder import WebsiteSignalBuilder
from app.modules.news.news_fetcher import NewsFetcher
from app.modules.news.news_classifier import NewsClassifier
from app.modules.news.news_signal_builder import NewsSignalBuilder
from app.modules.hiring_tech.hiring_scraper import HiringScraper
from app.modules.hiring_tech.job_signal_classifier import JobSignalClassifier
from app.modules.hiring_tech.tech_stack_detector import TechStackDetector
from app.modules.hiring_tech.infra_maturity_estimator import InfraMaturityEstimator
from app.modules.ai_layer.signal_synthesizer_llm import SignalSynthesizerLLM
from app.modules.ai_layer.reasoning_llm import ReasoningLLM
from app.modules.ai_layer.outreach_llm import OutreachLLM
from app.modules.scoring.lead_scoring_engine import LeadScoringEngine
from app.modules.scoring.score_explainer import ScoreExplainer
from app.modules.outreach.outreach_strategy_builder import OutreachStrategyBuilder
from app.storage.analysis_repository import AnalysisRepository

logger = logging.getLogger(__name__)


class CompanyAnalysisOrchestrator:
    """Orchestrates the full company analysis pipeline."""

    async def run(
        self,
        analysis_id: str,
        request: AnalysisRequest,
        repo: AnalysisRepository,
    ):
        """Execute the full analysis pipeline."""
        start_time = time.time()
        domain = request.domain
        services = request.services

        try:
            # --- Phase 1: Parallel Data Collection ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "data_collection",
                "progress": 10,
            })

            website_data, news_data, hiring_data = await asyncio.gather(
                self._collect_website_intelligence(domain),
                self._collect_news_intelligence(domain),
                self._collect_hiring_tech_intelligence(domain),
                return_exceptions=True,
            )

            # Handle exceptions gracefully
            website_data = website_data if not isinstance(website_data, Exception) else {}
            news_data = news_data if not isinstance(news_data, Exception) else {}
            hiring_data = hiring_data if not isinstance(hiring_data, Exception) else {}

            # --- Phase 2: AI Synthesis ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "ai_synthesis",
                "progress": 50,
            })

            synthesizer = SignalSynthesizerLLM()
            synthesized_signals = await synthesizer.synthesize(
                domain=domain,
                website_signals=website_data,
                news_signals=news_data,
                hiring_signals=hiring_data,
                services=services,
            )

            # --- Phase 3: Scoring ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "scoring",
                "progress": 70,
            })

            scoring_engine = LeadScoringEngine()
            score_result = scoring_engine.calculate_score(
                website_signals=website_data,
                news_signals=news_data,
                hiring_signals=hiring_data,
                synthesized=synthesized_signals,
            )

            explainer = ScoreExplainer()
            score_explanation = explainer.explain(score_result)

            # --- Phase 4: Reasoning & Outreach ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "reasoning_outreach",
                "progress": 85,
            })

            reasoning_llm = ReasoningLLM()
            reasoning_trace = await reasoning_llm.generate_reasoning(
                domain=domain,
                signals=synthesized_signals,
                score=score_result,
            )

            outreach_llm = OutreachLLM()
            outreach_plan = await outreach_llm.generate_outreach(
                domain=domain,
                signals=synthesized_signals,
                score=score_result,
                services=services,
            )

            strategy_builder = OutreachStrategyBuilder()
            outreach_strategy = strategy_builder.build_strategy(
                domain=domain,
                signals=synthesized_signals,
                outreach_plan=outreach_plan,
            )

            # --- Phase 5: Final Report ---
            elapsed = round(time.time() - start_time, 2)

            final_report = {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "completed",
                "progress": 100,
                "elapsed_seconds": elapsed,
                "company_overview": synthesized_signals.get("company_overview", {}),
                "growth_signals": synthesized_signals.get("growth_signals", []),
                "tech_signals": synthesized_signals.get("tech_signals", []),
                "market_signals": synthesized_signals.get("market_signals", []),
                "lead_score": score_result,
                "score_explanation": score_explanation,
                "why_now": synthesized_signals.get("why_now", ""),
                "reasoning_trace": reasoning_trace,
                "outreach_plan": outreach_strategy,
                "raw_signals": {
                    "website": website_data,
                    "news": news_data,
                    "hiring_tech": hiring_data,
                },
            }

            repo.save_result(analysis_id, final_report)
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "completed",
                "progress": 100,
            })

            logger.info("Analysis %s completed in %.2fs", analysis_id, elapsed)

        except Exception as e:
            logger.exception("Analysis %s failed: %s", analysis_id, str(e))
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "failed",
                "error": str(e),
            })

    async def _collect_website_intelligence(self, domain: str) -> dict:
        """Scrape, parse, and extract signals from the company website."""
        scraper = WebsiteScraper()
        raw_html = await scraper.scrape(domain)

        parser = WebsiteParser()
        parsed = parser.parse(raw_html)

        signal_builder = WebsiteSignalBuilder()
        return signal_builder.build_signals(parsed)

    async def _collect_news_intelligence(self, domain: str) -> dict:
        """Fetch and classify recent news about the company."""
        fetcher = NewsFetcher()
        articles = await fetcher.fetch(domain)

        classifier = NewsClassifier()
        classified = classifier.classify(articles)

        signal_builder = NewsSignalBuilder()
        return signal_builder.build_signals(classified)

    async def _collect_hiring_tech_intelligence(self, domain: str) -> dict:
        """Analyze hiring patterns and tech stack."""
        scraper = HiringScraper()
        jobs = await scraper.scrape(domain)

        classifier = JobSignalClassifier()
        job_signals = classifier.classify(jobs)

        detector = TechStackDetector()
        tech_stack = detector.detect(domain, jobs)

        estimator = InfraMaturityEstimator()
        infra = estimator.estimate(tech_stack, job_signals)

        return {
            "job_signals": job_signals,
            "tech_stack": tech_stack,
            "infra_maturity": infra,
        }
