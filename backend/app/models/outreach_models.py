"""
Outreach Models — Pydantic models for outreach strategies and emails.
"""

from pydantic import BaseModel, Field
from typing import Optional


class EmailDraft(BaseModel):
    """A generated email draft."""
    subject: str
    body: str
    tone: str = "professional"
    personalization_hooks: list[str] = Field(default_factory=list)


class OutreachStrategy(BaseModel):
    """Complete outreach strategy."""
    domain: str
    approach: str = ""
    timing: Optional[str] = None
    channels: list[str] = Field(default_factory=list)
    talking_points: list[str] = Field(default_factory=list)
    email_drafts: list[EmailDraft] = Field(default_factory=list)
    personalization_notes: list[str] = Field(default_factory=list)
