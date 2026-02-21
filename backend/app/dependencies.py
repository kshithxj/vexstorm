"""
Dependency Injection — Shared dependencies injected into route handlers.
"""

from app.config import settings
from app.storage.analysis_repository import AnalysisRepository
from app.storage.json_store import JsonStore


def get_settings():
    """Return application settings."""
    return settings


_analysis_repo = None


def get_analysis_repository() -> AnalysisRepository:
    """Return a singleton AnalysisRepository instance."""
    global _analysis_repo
    if _analysis_repo is None:
        _analysis_repo = AnalysisRepository()
    return _analysis_repo


_json_store = None


def get_json_store() -> JsonStore:
    """Return a singleton JsonStore instance."""
    global _json_store
    if _json_store is None:
        _json_store = JsonStore()
    return _json_store
