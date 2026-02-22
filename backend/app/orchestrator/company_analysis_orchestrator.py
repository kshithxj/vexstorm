"""
Company Analysis Orchestrator
Coordinates parallel module execution, retry handling, timeout management,
and final aggregation of intelligence signals.

Includes: research trace, verdict, decision-maker identification, and
DataVex service matching.
"""

import asyncio
import logging
import time

from app.config import settings
from app.service_catalog import (
    get_service_catalog_text,
    get_service_names,
    match_services_to_signals,
)
from app.models.request_models import AnalysisRequest
from app.modules.research_trace import ResearchTrace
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
from app.modules.outreach.decision_maker_finder import DecisionMakerFinder
from app.modules.competitive.competitor_engine import CompetitorIntelligenceEngine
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
        services = request.services or get_service_names()
        trace = ResearchTrace()

        try:
            # --- Phase 1: Parallel Data Collection ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "data_collection",
                "phase_label": "Crawling & collecting intelligence...",
                "progress": 10,
            })

            trace.add_step(
                agent="Orchestrator",
                action="Pipeline started",
                result_summary=f"Analyzing {domain} against DataVex services: {', '.join(services)}",
            )

            # Run all 3 collection pipelines in parallel
            website_result, news_data, hiring_data = await asyncio.gather(
                self._collect_website_intelligence(domain, trace),
                self._collect_news_intelligence(domain, trace),
                self._collect_hiring_tech_intelligence(domain, trace),
                return_exceptions=True,
            )

            # Handle exceptions gracefully
            website_data = website_result[0] if not isinstance(website_result, Exception) else {}
            raw_pages = website_result[1] if not isinstance(website_result, Exception) else {}
            news_data = news_data if not isinstance(news_data, Exception) else {}
            hiring_data = hiring_data if not isinstance(hiring_data, Exception) else {}

            # --- Phase 1b: Decision-Maker Identification ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "decision_maker",
                "phase_label": "Identifying key decision-makers...",
                "progress": 30,
            })

            dm_finder = DecisionMakerFinder()
            decision_makers = dm_finder.find(raw_pages)
            primary_dm = dm_finder.get_primary_target(decision_makers)

            trace.add_step(
                agent="DecisionMakerFinder",
                action=f"Scanned {len(raw_pages)} pages for leadership data",
                result_summary=(
                    f"Found {len(decision_makers)} decision-makers. "
                    f"Primary target: {primary_dm['name']} ({primary_dm['title']})"
                    if primary_dm else "No decision-makers found from website"
                ),
                data_points=len(decision_makers),
            )

            # --- Phase 2: AI Synthesis ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "ai_synthesis",
                "phase_label": "AI agents synthesizing intelligence...",
                "progress": 45,
            })

            synthesizer = SignalSynthesizerLLM()
            synthesized_signals = await synthesizer.synthesize(
                domain=domain,
                website_signals=website_data,
                news_signals=news_data,
                hiring_signals=hiring_data,
                services=services,
            )

            trace.add_step(
                agent="SignalSynthesizerAgent",
                action="LLM synthesis of all signals",
                result_summary=(
                    f"Generated company overview, "
                    f"{len(synthesized_signals.get('growth_signals', []))} growth signals, "
                    f"{len(synthesized_signals.get('tech_signals', []))} tech signals, "
                    f"{len(synthesized_signals.get('market_signals', []))} market signals"
                ),
                data_points=(
                    len(synthesized_signals.get("growth_signals", []))
                    + len(synthesized_signals.get("tech_signals", []))
                    + len(synthesized_signals.get("market_signals", []))
                ),
            )

            # --- Phase 2b: Service Matching ---
            service_matches = match_services_to_signals(
                {**website_data, **hiring_data, **synthesized_signals}
            )

            trace.add_step(
                agent="ServiceMatcher",
                action="Matched DataVex services to company signals",
                result_summary=(
                    f"Top match: {service_matches[0]['service']} "
                    f"({service_matches[0]['relevance']:.0%} fit)"
                    if service_matches else "No strong service matches"
                ),
                data_points=len(service_matches),
            )

            # --- Phase 3: Competitive Intelligence ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "competitive_intelligence",
                "phase_label": "Analyzing competitive landscape...",
                "progress": 55,
            })

            comp_engine = CompetitorIntelligenceEngine()
            competitive_data = await comp_engine.run_competitive_analysis(
                domain,
                {
                    "company_overview": synthesized_signals.get("company_overview", {}),
                    "tech_signals": synthesized_signals.get("tech_signals", []),
                    "market_signals": synthesized_signals.get("market_signals", []),
                }
            )

            trace.add_step(
                agent="CompetitorEngine",
                action="Performed competitive analysis",
                result_summary=(
                    f"Identified {len(competitive_data.get('competitors', []))} competitors. "
                    f"Positioning: {competitive_data.get('positioning_summary', 'N/A')}"
                ),
                data_points=len(competitive_data.get("competitors", [])),
            )

            # --- Phase 4: Scoring ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "scoring",
                "phase_label": "Calculating lead score...",
                "progress": 65, # Adjusted progress
            })

            scoring_engine = LeadScoringEngine()
            score_result = scoring_engine.calculate_score(
                domain=domain,
                website_signals=website_data,
                news_signals=news_data,
                hiring_signals=hiring_data,
                synthesized=synthesized_signals,
                competitive_data=competitive_data, # Pass competitive data to scoring
            )

            explainer = ScoreExplainer()
            score_explanation = explainer.explain(score_result)

            trace.add_step(
                agent="ScoringEngine",
                action="Lead score calculation",
                result_summary=(
                    f"Score: {score_result.get('total_score', 0)}/100 "
                    f"(Grade: {score_result.get('grade', 'N/A')})"
                ),
            )

            # --- Phase 5: Reasoning & Verdict ---
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "processing",
                "phase": "reasoning_verdict",
                "phase_label": "Generating verdict and reasoning...",
                "progress": 75,
            })

            company_name = domain.split(".")[0].capitalize()
            reasoning_llm = ReasoningLLM()
            reasoning_result = await reasoning_llm.generate_reasoning(
                company_name=company_name,
                domain=domain,
                signals=synthesized_signals,
                score=score_result,
                service_matches=service_matches,
                competitive_data=competitive_data, # Pass competitive data to reasoning
            )

            verdict = reasoning_result.get("verdict", {})
            reasoning_steps = reasoning_result.get("reasoning_steps", [])

            trace.add_step(
                agent="ReasoningAgent",
                action="Verdict generation",
                result_summary=(
                    f"Verdict: {verdict.get('decision', 'UNKNOWN')} "
                    f"(confidence: {verdict.get('confidence', 'unknown')}). "
                    f"{len(reasoning_steps)} reasoning steps."
                ),
            )

            # --- Phase 6: Outreach Strategy ---
            # Only generate outreach if the score is sufficient (>= 30)
            if score_result.get("total_score", 0) >= 30:
                repo.save_status(analysis_id, {
                    "analysis_id": analysis_id,
                    "domain": domain,
                    "status": "processing",
                    "phase": "outreach",
                    "phase_label": "Crafting personalized outreach...",
                    "progress": 88,
                })

                outreach_llm = OutreachLLM()
                outreach_plan = await outreach_llm.generate_outreach(
                    domain=domain,
                    signals=synthesized_signals,
                    score=score_result,
                    decision_maker=primary_dm,
                    service_matches=service_matches,
                    competitive_data=competitive_data, # Pass competitive data to outreach LLM
                )

                strategy_builder = OutreachStrategyBuilder()
                outreach_strategy = strategy_builder.build_strategy(
                    domain=domain,
                    signals=synthesized_signals,
                    outreach_plan=outreach_plan,
                    competitive_data=competitive_data, # Pass competitive data to strategy builder
                )

                trace.add_step(
                    agent="OutreachAgent",
                    action="Personalized outreach generation",
                    result_summary=(
                        f"Generated outreach for "
                        f"{outreach_plan.get('target_decision_maker', {}).get('name', 'unknown target')}. "
                        f"Multi-channel sequence created."
                    ),
                )
            else:
                outreach_strategy = {
                    "status": "rejected",
                    "message": "Lead score is too low to warrant an outreach strategy. Automatically rejected.",
                    "channels": [],
                    "talking_points": [],
                    "email_drafts": [],
                    "sequence": []
                }
                trace.add_step(
                    agent="OutreachAgent",
                    action="Outreach skipped",
                    result_summary="Lead rejected due to low score (< 30).",
                )

            # --- Phase 7: Final Report ---
            elapsed = round(time.time() - start_time, 2)

            trace.add_step(
                agent="Orchestrator",
                action="Pipeline completed",
                result_summary=f"Full analysis completed in {elapsed}s",
            )

            final_report = {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "completed",
                "progress": 100,
                "elapsed_seconds": elapsed,

                # Company Dossier
                "company_overview": synthesized_signals.get("company_overview", {}),
                "strategic_context": synthesized_signals.get("strategic_context", {}),

                # Signals
                "growth_signals": synthesized_signals.get("growth_signals", []),
                "tech_signals": synthesized_signals.get("tech_signals", []),
                "market_signals": synthesized_signals.get("market_signals", []),

                # Verdict
                "verdict": verdict,
                "why_now": synthesized_signals.get("why_now", ""),

                # Score
                "lead_score": score_result,
                "score_explanation": score_explanation,

                # Decision-Maker
                "decision_makers": decision_makers,
                "primary_decision_maker": primary_dm,

                # Outreach
                "outreach_plan": outreach_strategy,

                # Service Fit
                "datavex_service_matches": service_matches,

                # Reasoning Trace
                "reasoning_trace": reasoning_steps,
                "overall_assessment": reasoning_result.get("overall_assessment", ""),

                # Research Journey
                "research_journey": {
                    "trace": trace.get_trace(),
                    "summary": trace.get_summary(),
                },

                # Raw Signals (for debugging/transparency)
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
            trace.add_step(
                agent="Orchestrator",
                action="Pipeline failed",
                result_summary=str(e),
                status="failed",
            )
            repo.save_status(analysis_id, {
                "analysis_id": analysis_id,
                "domain": domain,
                "status": "failed",
                "error": str(e),
                "research_journey": {
                    "trace": trace.get_trace(),
                    "summary": trace.get_summary(),
                },
            })

    async def _collect_website_intelligence(self, domain: str, trace: ResearchTrace) -> tuple:
        """Scrape, parse, and extract signals from the company website.

        Returns:
            Tuple of (signals_dict, raw_pages_dict) — raw pages needed for decision-maker finder.
        """
        scraper = WebsiteScraper()
        raw_pages = await scraper.scrape(domain)

        trace.add_step(
            agent="WebsiteCrawler",
            action=f"Crawled {domain}",
            result_summary=f"Fetched {len(raw_pages)} pages",
            data_points=len(raw_pages),
            details={"pages": list(raw_pages.keys())},
        )

        parser = WebsiteParser()
        parsed = parser.parse(raw_pages)

        trace.add_step(
            agent="WebsiteParser",
            action="Parsed HTML content",
            result_summary=(
                f"Extracted {len(parsed.get('headings', []))} headings, "
                f"{len(parsed.get('paragraphs', []))} paragraphs, "
                f"{len(parsed.get('technologies_detected', []))} technologies"
            ),
            data_points=len(parsed.get("technologies_detected", [])),
        )

        signal_builder = WebsiteSignalBuilder()
        signals = signal_builder.build_signals(parsed)

        return (signals, raw_pages)

    async def _collect_news_intelligence(self, domain: str, trace: ResearchTrace) -> dict:
        """Fetch and classify recent news about the company."""
        fetcher = NewsFetcher()
        articles = await fetcher.fetch(domain)

        trace.add_step(
            agent="NewsFetcher",
            action=f"Searched news for {domain}",
            result_summary=f"Found {len(articles)} news articles",
            data_points=len(articles),
        )

        classifier = NewsClassifier()
        classified = classifier.classify(articles)

        signal_builder = NewsSignalBuilder()
        signals = signal_builder.build_signals(classified)

        trace.add_step(
            agent="NewsAnalyzer",
            action="Classified and built signals from news",
            result_summary=(
                f"Categories: {list(signals.get('categories', {}).keys())}. "
                f"Sentiment: {signals.get('sentiment_summary', {})}"
            ),
            data_points=len(signals.get("signals", [])),
        )

        return signals

    async def _collect_hiring_tech_intelligence(self, domain: str, trace: ResearchTrace) -> dict:
        """Analyze hiring patterns and tech stack."""
        scraper = HiringScraper()
        jobs = await scraper.scrape(domain)

        trace.add_step(
            agent="HiringScraper",
            action=f"Scraped job listings for {domain}",
            result_summary=f"Found {len(jobs)} job listings",
            data_points=len(jobs),
        )

        classifier = JobSignalClassifier()
        job_signals = classifier.classify(jobs)

        detector = TechStackDetector()
        tech_stack = detector.detect(domain, jobs)

        estimator = InfraMaturityEstimator()
        infra = estimator.estimate(tech_stack, job_signals)

        trace.add_step(
            agent="TechAnalyzer",
            action="Analyzed tech stack and infra maturity",
            result_summary=(
                f"Stack maturity: {tech_stack.get('stack_maturity', 'unknown')}. "
                f"Infra maturity: {infra.get('maturity_level', 'unknown')}. "
                f"Hiring velocity: {job_signals.get('hiring_velocity', 'unknown')}"
            ),
            data_points=len(tech_stack.get("primary_technologies", [])),
        )

        return {
            "job_signals": job_signals,
            "tech_stack": tech_stack,
            "infra_maturity": infra,
        }
