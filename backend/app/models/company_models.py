"""
Company Models — Pydantic models for company data structures.
"""

from pydantic import BaseModel, Field
from typing import Optional


class CompanyProfile(BaseModel):
    """Core company profile data."""
    domain: str
    name: Optional[str] = None
    description: Optional[str] = None
    industry: Optional[str] = None
    employee_count: Optional[str] = None
    headquarters: Optional[str] = None
    founded: Optional[str] = None
    website_url: Optional[str] = None
    technologies: list[str] = Field(default_factory=list)
    social_links: dict[str, str] = Field(default_factory=dict)


class CompanyOverview(BaseModel):
    """Synthesized company overview."""
    profile: CompanyProfile
    market_position: Optional[str] = None
    competitive_landscape: Optional[str] = None
    recent_developments: list[str] = Field(default_factory=list)
