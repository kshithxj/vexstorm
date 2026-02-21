"""
Research Trace — Tracks the step-by-step research journey of agents.
Provides a transparent log of what each agent did, what it found, and when.
"""

import time
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class ResearchTrace:
    """Collects a step-by-step trace of the agent research journey."""

    def __init__(self):
        self._steps: list[dict] = []
        self._start_time = time.time()
        self._step_counter = 0

    def add_step(
        self,
        agent: str,
        action: str,
        result_summary: str,
        data_points: int = 0,
        status: str = "success",
        details: Optional[dict] = None,
    ):
        """Record a single research step."""
        self._step_counter += 1
        elapsed = round(time.time() - self._start_time, 2)

        step = {
            "step": self._step_counter,
            "agent": agent,
            "action": action,
            "result": result_summary,
            "data_points_collected": data_points,
            "status": status,
            "elapsed_seconds": elapsed,
        }

        if details:
            step["details"] = details

        self._steps.append(step)
        logger.info(
            "Trace [%d] %s → %s: %s",
            self._step_counter, agent, action, result_summary,
        )

    def get_trace(self) -> list[dict]:
        """Return the full research trace."""
        return self._steps

    def get_summary(self) -> dict:
        """Return a summary of the research journey."""
        agents_used = list(set(s["agent"] for s in self._steps))
        total_data_points = sum(s.get("data_points_collected", 0) for s in self._steps)
        failed_steps = [s for s in self._steps if s["status"] == "failed"]

        return {
            "total_steps": len(self._steps),
            "agents_involved": agents_used,
            "total_data_points_collected": total_data_points,
            "failed_steps": len(failed_steps),
            "total_elapsed_seconds": round(time.time() - self._start_time, 2),
        }
