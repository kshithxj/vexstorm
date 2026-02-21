"""
Analysis API Routes
Endpoints:
  POST /analyze-company  — Start a company analysis
  GET  /analysis/{id}    — Retrieve analysis results by ID
"""

import logging
import uuid
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException

from app.models.request_models import AnalysisRequest
from app.models.report_models import AnalysisStatusResponse
from app.dependencies import get_analysis_repository
from app.orchestrator.company_analysis_orchestrator import CompanyAnalysisOrchestrator
from app.storage.analysis_repository import AnalysisRepository

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze-company", response_model=AnalysisStatusResponse)
async def analyze_company(
    request: AnalysisRequest,
    background_tasks: BackgroundTasks,
    repo: AnalysisRepository = Depends(get_analysis_repository),
):
    """Start an asynchronous company analysis pipeline."""
    analysis_id = str(uuid.uuid4())
    logger.info("Starting analysis %s for domain: %s", analysis_id, request.domain)

    # Store initial status
    repo.save_status(analysis_id, {
        "analysis_id": analysis_id,
        "domain": request.domain,
        "status": "processing",
        "progress": 0,
        "signals_detected": 0,
    })

    # Run the orchestrator in the background
    orchestrator = CompanyAnalysisOrchestrator()
    background_tasks.add_task(orchestrator.run, analysis_id, request, repo)

    return AnalysisStatusResponse(
        analysis_id=analysis_id,
        status="processing",
        message=f"Analysis started for {request.domain}",
    )


@router.get("/analysis/{analysis_id}")
async def get_analysis(
    analysis_id: str,
    repo: AnalysisRepository = Depends(get_analysis_repository),
):
    """Retrieve analysis results by ID."""
    result = repo.get_result(analysis_id)
    if result is None:
        # Check if it's still processing
        status = repo.get_status(analysis_id)
        if status is None:
            raise HTTPException(status_code=404, detail="Analysis not found")
        return status
    return result
