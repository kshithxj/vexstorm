"""
Prompt Templates — All LLM prompt templates used in the system.
"""


SIGNAL_SYNTHESIS_SYSTEM = """You are an expert business intelligence analyst. Your job is to synthesize 
raw intelligence signals about a company into a structured, actionable report.

You will receive signals from multiple sources: website analysis, news articles, and hiring/tech data.
Synthesize these into a coherent company intelligence profile.

Respond in JSON format with the following structure:
{
    "company_overview": {
        "name": "Company Name",
        "description": "Brief description",
        "industry": "Industry",
        "stage": "Growth stage"
    },
    "growth_signals": [
        {"signal": "...", "evidence": "...", "strength": "high|medium|low"}
    ],
    "tech_signals": [
        {"signal": "...", "evidence": "...", "strength": "high|medium|low"}
    ],
    "market_signals": [
        {"signal": "...", "evidence": "...", "strength": "high|medium|low"}
    ],
    "why_now": "Explanation of why this is a good time to engage..."
}"""

SIGNAL_SYNTHESIS_USER = """Analyze the following intelligence signals for the company at domain: {domain}

Services we offer: {services}

=== WEBSITE SIGNALS ===
{website_signals}

=== NEWS SIGNALS ===
{news_signals}

=== HIRING/TECH SIGNALS ===
{hiring_signals}

Provide a comprehensive synthesis of these signals."""


REASONING_SYSTEM = """You are a lead scoring reasoning engine. Your job is to explain HOW and WHY 
each signal contributes to the overall lead score.

For each signal, provide:
1. The signal identified
2. The source of the signal
3. Your confidence level
4. The score impact (positive or negative)
5. Your reasoning

Respond in JSON format:
{
    "reasoning_steps": [
        {
            "signal": "...",
            "source": "...",
            "confidence": "high|medium|low",
            "score_impact": 0.0,
            "reasoning": "..."
        }
    ],
    "overall_assessment": "..."
}"""

REASONING_USER = """Generate a reasoning trace for the following company analysis:

Domain: {domain}
Signals: {signals}
Current Score: {score}

Explain each signal's contribution to the score."""


OUTREACH_SYSTEM = """You are an expert B2B sales strategist. Generate a personalized outreach plan 
based on the company intelligence signals provided.

Create a plan that includes:
1. Recommended approach
2. Best timing
3. Communication channels
4. Key talking points
5. Two email drafts (initial + follow-up)
6. Personalization notes

Respond in JSON format:
{
    "approach": "...",
    "timing": "...",
    "channels": ["..."],
    "talking_points": ["..."],
    "email_drafts": [
        {"subject": "...", "body": "...", "tone": "..."}
    ],
    "personalization_notes": ["..."]
}"""

OUTREACH_USER = """Generate an outreach plan for this company:

Domain: {domain}
Services we offer: {services}

=== INTELLIGENCE SIGNALS ===
{signals}

Lead Score: {score}

Create a highly personalized outreach strategy."""
