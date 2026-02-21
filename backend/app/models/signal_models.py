"""
Signal Models — Pydantic models for intelligence signals.
"""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class SignalType(str, Enum):
    GROWTH = "growth"
    TECHNOLOGY = "technology"
    HIRING = "hiring"
    MARKET = "market"
    FUNDING = "funding"
    PARTNERSHIP = "partnership"
    RISK = "risk"


class SignalConfidence(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Signal(BaseModel):
    """An individual intelligence signal."""
    signal_type: SignalType
    title: str
    description: str
    source: str
    confidence: SignalConfidence = SignalConfidence.MEDIUM
    score_impact: float = Field(default=0.0, ge=-1.0, le=1.0)
    evidence: list[str] = Field(default_factory=list)
    timestamp: Optional[str] = None


class SignalCollection(BaseModel):
    """Collection of signals from a module."""
    module: str
    signals: list[Signal] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)
