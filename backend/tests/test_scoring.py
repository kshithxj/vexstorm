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

def test_scoring_rules_competitive():
    """Test competitive scoring rules (deterministic max 15)."""
    rules = ScoringRules()
    
    # 0 competitors = 0 points
    assert rules.score_competitive({}) == 0.0
    assert rules.score_competitive({"competitors": []}) == 0.0
    
    # 1 competitor = 5 points
    assert rules.score_competitive({"competitors": [{"name": "A"}]}) == 5.0
    
    # 2 competitors = 10 points
    assert rules.score_competitive({"competitors": [{"name": "A"}, {"name": "B"}]}) == 10.0
    
    # 4 competitors = 15 points (capped at 15)
    assert rules.score_competitive({"competitors": [{"name": "A"}, {"name": "B"}, {"name": "C"}, {"name": "D"}]}) == 15.0

def test_lead_scoring_competitive_bonus():
    """Test the full scoring engine applies the competitive bonus properly."""
    engine = LeadScoringEngine()
    
    # Base calculation with 0 competitors
    result_base = engine.calculate_score(
        domain="normalcompany.com",
        website_signals={}, news_signals={}, hiring_signals={}, synthesized={},
        competitive_data={"competitors": []}
    )
    
    # Calculation with 2 competitors (+10 points)
    result_bonus = engine.calculate_score(
        domain="normalcompany.com",
        website_signals={}, news_signals={}, hiring_signals={}, synthesized={},
        competitive_data={"competitors": [{"name": "OpusTech"}, {"name": "Vanguard"}]}
    )
    
    assert result_bonus["breakdown"]["competitive_bonus"] == 10.0
    assert result_bonus["total_score"] == result_base["total_score"] + 10.0

def test_scoring_rules_company_size_penalty():
    """Test scale penalty scoring rules."""
    rules = ScoringRules()
    
    # Severe penalty for Enterprise / High Headcount
    assert rules.score_company_size_penalty({"stage": "Enterprise", "employee_estimate": "Unknown"}) == -35.0
    assert rules.score_company_size_penalty({"stage": "Public", "employee_estimate": "Unknown"}) == -35.0
    assert rules.score_company_size_penalty({"stage": "Growth", "employee_estimate": "5000+"}) == -35.0
    
    # Moderate penalty for Mid-Market / Late Tier
    assert rules.score_company_size_penalty({"stage": "Late-Stage", "employee_estimate": "Unknown"}) == -15.0
    assert rules.score_company_size_penalty({"stage": "Unknown", "employee_estimate": "500-1000"}) == -15.0
    
    # No penalty for Startup / Early
    assert rules.score_company_size_penalty({"stage": "Seed", "employee_estimate": "10-50"}) == 0.0
    assert rules.score_company_size_penalty({"stage": "Growth", "employee_estimate": "100-250"}) == 0.0

def test_lead_scoring_company_size_penalty():
    """Test the full scoring engine applies the scale penalty properly without going below 0."""
    engine = LeadScoringEngine()
    
    # Base calculation (Startup)
    result_base = engine.calculate_score(
        domain="normalstartup.com",
        website_signals={}, news_signals={}, hiring_signals={},
        synthesized={"company_overview": {"stage": "Seed", "employee_estimate": "10-50"}},
        competitive_data={"competitors": []}
    )
    
    # Calculation for Enterprise (-35 points) - assuming base score is around 22 so it doesn't go negative and actually reflects penalty
    # Actually wait, base score might be e.g. 22.5. We should just check the breakdown has -35
    result_enterprise = engine.calculate_score(
        domain="normalstartup.com",
        website_signals={}, news_signals={}, hiring_signals={},
        synthesized={"company_overview": {"stage": "Enterprise", "employee_estimate": "1000+"}},
        competitive_data={"competitors": []}
    )
    
    assert result_enterprise["breakdown"]["scale_penalty"] == -35.0
    # Ensure total score accounts for the penalty, and is floored at 0
    calculated_total = result_base["total_score"] - 35.0
    assert result_enterprise["total_score"] == round(max(calculated_total, 0.0), 1)
