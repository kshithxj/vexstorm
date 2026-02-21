"""
LLM Output Tests — Test LLM response handling and fallbacks.
"""

from app.modules.ai_layer.llm_client import LLMClient
from app.modules.ai_layer.signal_synthesizer_llm import SignalSynthesizerLLM


def test_llm_mock_response():
    """Test that LLM client returns mock response when no API key is set."""
    client = LLMClient()
    # Without API key, the mock response should be returned
    assert client._mock_response("test") is not None
    assert "mock" in client._mock_response("test").lower()


def test_synthesizer_fallback():
    """Test signal synthesizer fallback when LLM is unavailable."""
    synthesizer = SignalSynthesizerLLM()
    result = synthesizer._build_fallback(
        domain="example.com",
        website={"growth_indicators": [{"signal": "growth"}], "technology_signals": [{"signal": "React"}]},
        news={"signals": [{"title": "News", "category": "funding"}]},
        hiring={},
    )
    assert "company_overview" in result
    assert "growth_signals" in result
    assert "tech_signals" in result
    assert result["company_overview"]["name"] == "Example"
