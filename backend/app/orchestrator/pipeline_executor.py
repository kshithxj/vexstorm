"""
Pipeline Executor — Handles retry logic, timeout management, and pipeline flow control.
"""

import asyncio
import logging
from typing import Any, Callable, Coroutine

from app.config import settings
from app.utils.retry_utils import retry_async

logger = logging.getLogger(__name__)


class PipelineExecutor:
    """Executes pipeline steps with timeout and retry management."""

    def __init__(self, timeout: int = None):
        self.timeout = timeout or settings.REQUEST_TIMEOUT

    async def execute_step(
        self,
        step_name: str,
        coroutine: Coroutine,
        retries: int = 2,
        fallback: Any = None,
    ) -> Any:
        """Execute a single pipeline step with timeout and retry."""
        try:
            result = await asyncio.wait_for(
                retry_async(coroutine, retries=retries, step_name=step_name),
                timeout=self.timeout,
            )
            logger.info("✅ Step '%s' completed successfully", step_name)
            return result
        except asyncio.TimeoutError:
            logger.warning("⏰ Step '%s' timed out after %ds", step_name, self.timeout)
            return fallback
        except Exception as e:
            logger.error("❌ Step '%s' failed: %s", step_name, str(e))
            return fallback

    async def execute_parallel(
        self,
        steps: dict[str, Coroutine],
        fallback: Any = None,
    ) -> dict[str, Any]:
        """Execute multiple pipeline steps in parallel."""
        tasks = {
            name: self.execute_step(name, coro, fallback=fallback)
            for name, coro in steps.items()
        }

        results = {}
        completed = await asyncio.gather(*tasks.values(), return_exceptions=True)

        for name, result in zip(tasks.keys(), completed):
            if isinstance(result, Exception):
                logger.error("Step '%s' raised: %s", name, str(result))
                results[name] = fallback
            else:
                results[name] = result

        return results
