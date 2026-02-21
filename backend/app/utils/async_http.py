"""
Async HTTP Utilities — Shared async HTTP client helpers.
"""

import httpx
import logging
from app.config import settings

logger = logging.getLogger(__name__)


async def async_get(url: str, headers: dict = None, params: dict = None) -> dict:
    """Perform an async GET request with standard error handling."""
    async with httpx.AsyncClient(timeout=settings.REQUEST_TIMEOUT) as client:
        try:
            response = await client.get(url, headers=headers, params=params)
            response.raise_for_status()
            return {"status": response.status_code, "data": response.text}
        except httpx.TimeoutException:
            logger.warning("GET %s timed out", url)
            return {"status": 408, "data": None, "error": "timeout"}
        except Exception as e:
            logger.error("GET %s failed: %s", url, str(e))
            return {"status": 500, "data": None, "error": str(e)}


async def async_post(url: str, json_body: dict = None, headers: dict = None) -> dict:
    """Perform an async POST request."""
    async with httpx.AsyncClient(timeout=settings.REQUEST_TIMEOUT) as client:
        try:
            response = await client.post(url, json=json_body, headers=headers)
            response.raise_for_status()
            return {"status": response.status_code, "data": response.json()}
        except httpx.TimeoutException:
            logger.warning("POST %s timed out", url)
            return {"status": 408, "data": None, "error": "timeout"}
        except Exception as e:
            logger.error("POST %s failed: %s", url, str(e))
            return {"status": 500, "data": None, "error": str(e)}
