"""
SQLite Client — Optional SQLite-based storage for analysis data.
"""

import logging
import sqlite3
import json
import os

logger = logging.getLogger(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "analyses.db")


class SQLiteClient:
    """SQLite client for persistent analysis storage."""

    def __init__(self, db_path: str = None):
        self.db_path = db_path or DB_PATH
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self._init_db()

    def _init_db(self):
        """Initialize database tables."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS analyses (
                    id TEXT PRIMARY KEY,
                    domain TEXT NOT NULL,
                    status TEXT DEFAULT 'processing',
                    result TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()
        logger.info("SQLite initialized at %s", self.db_path)

    def save(self, analysis_id: str, domain: str, status: str, result: dict = None):
        """Save or update an analysis record."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """INSERT OR REPLACE INTO analyses (id, domain, status, result, updated_at)
                   VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)""",
                (analysis_id, domain, status, json.dumps(result) if result else None),
            )
            conn.commit()

    def get(self, analysis_id: str) -> dict | None:
        """Retrieve an analysis record by ID."""
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT id, domain, status, result, created_at FROM analyses WHERE id = ?",
                (analysis_id,),
            ).fetchone()

        if row:
            return {
                "id": row[0],
                "domain": row[1],
                "status": row[2],
                "result": json.loads(row[3]) if row[3] else None,
                "created_at": row[4],
            }
        return None

    def list_all(self) -> list[dict]:
        """List all analysis records."""
        with sqlite3.connect(self.db_path) as conn:
            rows = conn.execute(
                "SELECT id, domain, status, created_at FROM analyses ORDER BY created_at DESC"
            ).fetchall()

        return [
            {"id": r[0], "domain": r[1], "status": r[2], "created_at": r[3]}
            for r in rows
        ]
