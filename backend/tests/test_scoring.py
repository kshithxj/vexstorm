"""
Scoring Tests — Test the lead scoring engine.
"""

from app.modules.scoring.lead_scoring_engine import LeadScoringEngine
from app.modules.scoring.scoring_rules import ScoringRules
from app.modules.scoring.score_explainer import ScoreExplainer


def test_scoring_rules_website():
    """Test website scoring rules."""
    rules = ScoringRules()
    signals = {
        "growth_indicators": [{"signal": "test"}],
        "technology_signals": [{"signal": "React"}, {"signal": "AWS"}],
        "content_analysis": {"headings_count": 10, "paragraphs_count": 20, "tech_stack_size": 5},
    }
    score = rules.score_website(signals)
    assert 0 <= score <= 100
    assert score > 30  # Should be above base score


def test_scoring_rules_news():
    """Test news scoring rules."""
    rules = ScoringRules()
    signals = {
        "signals": [{"title": "test"}],
        "sentiment_summary": {"positive": 2, "negative": 0, "neutral": 1},
        "categories": {"funding": 1, "expansion": 1},
    }
    score = rules.score_news(signals)
    assert 0 <= score <= 100


def test_lead_scoring_engine():
    """Test the full scoring engine."""
    engine = LeadScoringEngine()
    result = engine.calculate_score(
        website_signals={"growth_indicators": [], "technology_signals": [], "content_analysis": {}},
        news_signals={"signals": [], "sentiment_summary": {}, "categories": {}},
        hiring_signals={"job_signals": {"total_openings": 0, "hiring_velocity": "low", "key_signals": []}, "tech_stack": {}, "infra_maturity": {}},
        synthesized={"growth_signals": [], "why_now": ""},
    )
    assert "total_score" in result
    assert "grade" in result
    assert 0 <= result["total_score"] <= 100


def test_score_explainer():
    """Test score explanation generation."""
    explainer = ScoreExplainer()
    score_result = {
        "total_score": 72.5,
        "grade": "B+",
        "breakdown": {
            "website_signals": 65.0,
            "news_signals": 70.0,
            "hiring_signals": 80.0,
            "tech_signals": 75.0,
        },
    }
    explanation = explainer.explain(score_result)
    assert isinstance(explanation, str)
    assert "72.5" in explanation
    assert "B+" in explanation
