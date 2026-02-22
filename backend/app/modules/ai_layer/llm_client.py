"""
LLM Client — Centralized client for LLM API calls.
"""

import logging
from openai import AsyncOpenAI
from app.config import settings

logger = logging.getLogger(__name__)


class LLMClient:
    """Centralized LLM client for all AI operations.

    Supports Cerebras (preferred) and OpenAI as fallback.
    Cerebras uses an OpenAI-compatible API at https://api.cerebras.ai/v1.
    """

    def __init__(self):
        self.client = self._build_client()
        self.model = settings.LLM_MODEL
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS

    def _build_client(self):
        """Build the LLM client, preferring Cerebras over OpenAI."""
        if settings.CEREBRAS_API_KEY:
            logger.info("Using Cerebras LLM backend (%s)", settings.LLM_MODEL)
            return AsyncOpenAI(
                api_key=settings.CEREBRAS_API_KEY,
                base_url=settings.CEREBRAS_BASE_URL,
            )
        elif settings.OPENAI_API_KEY:
            logger.info("Using OpenAI LLM backend (Cerebras key not set)")
            return AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            logger.warning("No LLM API key configured — AI features will use mock fallbacks")
            return None

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = None,
        max_tokens: int = None,
    ) -> str:
        """Generate a response from the LLM."""
        if not self.client:
            logger.warning("No OPENAI_API_KEY set — returning mock LLM response")
            return self._mock_response(user_prompt)

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens,
            )
            content = response.choices[0].message.content
            logger.info("LLM response generated (%d chars)", len(content))
            return content
        except Exception as e:
            logger.error("LLM call failed: %s", str(e))
            return self._mock_response(user_prompt)

    async def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """Generate a JSON response from the LLM."""
        if not self.client:
            logger.warning("No OPENAI_API_KEY set — returning mock JSON response")
            return ""

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                response_format={"type": "json_object"},
            )
            content = response.choices[0].message.content.strip()
            
            # Aggressively strip markdown JSON formatting if the LLM hallucinated it
            if content.startswith("```json"):
                content = content[7:]
            elif content.startswith("```"):
                content = content[3:]
            
            if content.endswith("```"):
                content = content[:-3]
                
            return content.strip()
        except Exception as e:
            logger.error("LLM JSON call failed: %s", str(e))
            return ""

    def _mock_response(self, prompt: str) -> str:
        """Return a mock response when no API key is available."""
        return (
            "This is a mock LLM response. Configure OPENAI_API_KEY in your "
            ".env file to enable real AI-powered analysis. The system has "
            "collected signals and is ready to provide intelligent synthesis "
            "once the LLM is connected."
        )
