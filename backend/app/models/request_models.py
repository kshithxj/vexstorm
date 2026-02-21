"""
Request Models — Pydantic models for API request validation.
"""

from pydantic import BaseModel, Field
from typing import Optional


class AnalysisRequest(BaseModel):
    """Request body for POST /analyze-company."""
    domain: str = Field(..., description="Company domain to analyze", examples=["example.com"])
    services: list[str] = Field(
        default=[],
        description="Service categories to evaluate fit for",
        examples=[["AI/ML", "Cloud Migration", "Consulting"]],
    )
    priority: Optional[str] = Field(default="normal", description="Analysis priority level")
