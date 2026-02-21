"""
Analysis Repository — Manages analysis status and result persistence.
"""

import logging
from typing import Optional
from app.storage.json_store import JsonStore

logger = logging.getLogger(__name__)


class AnalysisRepository:
    """Repository for storing and retrieving analysis data."""

    def __init__(self):
        self.store = JsonStore()
        self._status_cache: dict[str, dict] = {}

    def save_status(self, analysis_id: str, status: dict):
        """Save or update analysis status."""
        self._status_cache[analysis_id] = status
        self.store.save(f"status_{analysis_id}", status)
        logger.debug("Status saved for %s: %s", analysis_id, status.get("status"))

    def get_status(self, analysis_id: str) -> Optional[dict]:
        """Get analysis status by ID."""
        if analysis_id in self._status_cache:
            return self._status_cache[analysis_id]
        return self.store.load(f"status_{analysis_id}")

    def save_result(self, analysis_id: str, result: dict):
        """Save completed analysis result."""
        self.store.save(f"result_{analysis_id}", result)
        logger.info("Result saved for %s", analysis_id)

    def get_result(self, analysis_id: str) -> Optional[dict]:
        """Get completed analysis result by ID."""
        return self.store.load(f"result_{analysis_id}")

    def list_analyses(self) -> list[dict]:
        """List all analysis statuses."""
        return list(self._status_cache.values())
