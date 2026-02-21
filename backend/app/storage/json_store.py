"""
JSON Store — Simple JSON file-based storage for development and quick prototyping.
"""

import json
import logging
import os
from typing import Optional

logger = logging.getLogger(__name__)

STORE_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data", "json_store")


class JsonStore:
    """Simple JSON file-based key-value store."""

    def __init__(self, store_dir: str = None):
        self.store_dir = store_dir or STORE_DIR
        os.makedirs(self.store_dir, exist_ok=True)

    def _path(self, key: str) -> str:
        """Get the file path for a key."""
        safe_key = key.replace("/", "_").replace("\\", "_")
        return os.path.join(self.store_dir, f"{safe_key}.json")

    def save(self, key: str, data: dict):
        """Save data to a JSON file."""
        path = self._path(key)
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, default=str)
            logger.debug("Saved key '%s' to %s", key, path)
        except Exception as e:
            logger.error("Failed to save key '%s': %s", key, str(e))

    def load(self, key: str) -> Optional[dict]:
        """Load data from a JSON file."""
        path = self._path(key)
        if not os.path.exists(path):
            return None
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            logger.error("Failed to load key '%s': %s", key, str(e))
            return None

    def delete(self, key: str):
        """Delete a stored JSON file."""
        path = self._path(key)
        if os.path.exists(path):
            os.remove(path)
            logger.debug("Deleted key '%s'", key)

    def list_keys(self) -> list[str]:
        """List all stored keys."""
        keys = []
        for f in os.listdir(self.store_dir):
            if f.endswith(".json"):
                keys.append(f[:-5])
        return keys
