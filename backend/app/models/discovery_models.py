from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class DiscoveryRequest(BaseModel):
    """Request model for real-time prospect discovery."""
    services: List[str] = Field(
        ...,
        description="List of selected DataVex services to map signals against",
        examples=[["AI & Data Analytics", "Cloud & DevOps"]]
    )
    max_results: int = Field(default=5, description="Maximum number of top prospects to return")

class DiscoveredSignal(BaseModel):
    """A detected buying-intent signal for a company."""
    signal_text: str = Field(..., description="Description of the signal (e.g., 'Hiring Cloud Engineers')")
    source: str = Field(..., description="Source of the signal (e.g., 'Greenhouse Job Board', 'Google News')")
    category: str = Field(..., description="Category like 'hiring', 'news', or 'search'")

class ProspectCompany(BaseModel):
    """A prioritized prospect company."""
    domain: str = Field(..., description="Company domain")
    company_name: str = Field(..., description="Name of the company")
    matched_services: List[str] = Field(..., description="Which DataVex services fit their needs")
    signals: List[DiscoveredSignal] = Field(default=[], description="Detected intent signals")
    urgency_reason: str = Field(..., description="Short text explaining why this is urgent")
    
    # Scores
    service_fit_score: float = Field(default=0.0, description="0-40")
    urgency_score: float = Field(default=0.0, description="0-30")
    growth_signal_score: float = Field(default=0.0, description="0-20")
    tech_modernization_score: float = Field(default=0.0, description="0-10")
    overall_priority_score: float = Field(default=0.0, description="0-100")

class DiscoveryResponse(BaseModel):
    """Response model returning ranked prospects."""
    prospects: List[ProspectCompany] = Field(default=[], description="Ranked list of target accounts")
    discovery_duration_seconds: float = Field(default=0.0)
    total_companies_scanned: int = Field(default=0)
