"""
Full Pipeline Test — End-to-end test of the analysis pipeline.
"""

import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.orchestrator.company_analysis_orchestrator import CompanyAnalysisOrchestrator
from app.models.request_models import AnalysisRequest
from app.storage.analysis_repository import AnalysisRepository


async def test_pipeline():
    """Run the full analysis pipeline with a test domain."""
    print("🚀 Starting full pipeline test...")

    orchestrator = CompanyAnalysisOrchestrator()
    repo = AnalysisRepository()
    request = AnalysisRequest(
        domain="example.com",
        services=["AI/ML", "Cloud Migration", "DevOps"],
    )

    analysis_id = "test-pipeline-001"

    await orchestrator.run(analysis_id, request, repo)

    result = repo.get_result(analysis_id)
    if result:
        print(f"✅ Pipeline completed successfully!")
        print(f"   Domain: {result.get('domain')}")
        print(f"   Status: {result.get('status')}")
        print(f"   Score: {result.get('lead_score', {}).get('total_score', 'N/A')}")
        print(f"   Grade: {result.get('lead_score', {}).get('grade', 'N/A')}")
        print(f"   Elapsed: {result.get('elapsed_seconds', 'N/A')}s")
    else:
        status = repo.get_status(analysis_id)
        print(f"❌ Pipeline failed. Status: {status}")


if __name__ == "__main__":
    asyncio.run(test_pipeline())
