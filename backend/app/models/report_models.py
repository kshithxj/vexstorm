"""
Report Models — Pydantic models for analysis reports and status responses.
"""

from pydantic import BaseModel, Field
from typing import Optional, Any


class AnalysisStatusResponse(BaseModel):
    """Response for analysis status/initiation."""
    analysis_id: str
    status: str = "processing"
    message: Optional[str] = None
    progress: int = 0
    phase: Optional[str] = None


class ScoreResult(BaseModel):
    """Lead score result."""
    total_score: float = Field(default=0.0, ge=0, le=100)
    grade: str = "C"
    breakdown: dict[str, float] = Field(default_factory=dict)
    explanation: Optional[str] = None


class ReasoningStep(BaseModel):
    """A single step in the reasoning trace."""
    signal: str
    source: str
    confidence: str
    score_impact: float
    reasoning: str


class AnalysisReport(BaseModel):
    """Full analysis report."""
    analysis_id: str
    domain: str
    status: str
    elapsed_seconds: float = 0.0
    company_overview: dict = Field(default_factory=dict)
    growth_signals: list[dict] = Field(default_factory=list)
    tech_signals: list[dict] = Field(default_factory=list)
    market_signals: list[dict] = Field(default_factory=list)
    lead_score: dict = Field(default_factory=dict)
    score_explanation: Optional[str] = None
    why_now: Optional[str] = None
    reasoning_trace: list[dict] = Field(default_factory=list)
    competitive_positioning: dict = Field(default_factory=dict)
    outreach_plan: dict = Field(default_factory=dict)
