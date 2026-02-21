"""
Retry Utilities — Async retry logic for resilient operations.
"""

import asyncio
import logging

logger = logging.getLogger(__name__)


async def retry_async(coro, retries: int = 2, delay: float = 1.0, step_name: str = ""):
    """Retry an async coroutine with exponential backoff."""
    last_exception = None
    for attempt in range(retries + 1):
        try:
            return await coro
        except Exception as e:
            last_exception = e
            if attempt < retries:
                wait = delay * (2 ** attempt)
                logger.warning(
                    "Retry %d/%d for '%s' after %.1fs: %s",
                    attempt + 1, retries, step_name, wait, str(e),
                )
                await asyncio.sleep(wait)
            else:
                logger.error("All %d retries exhausted for '%s': %s", retries, step_name, str(e))

    raise last_exception
