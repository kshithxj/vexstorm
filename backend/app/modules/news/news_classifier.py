"""
News Classifier — Classifies news articles into signal categories.
"""

import logging

logger = logging.getLogger(__name__)


class NewsClassifier:
    """Classifies news articles by type and sentiment."""

    CATEGORY_KEYWORDS = {
        "funding": ["funding", "series", "raised", "investment", "investor", "capital", "valuation"],
        "expansion": ["expansion", "expanding", "new market", "new office", "launch", "growth"],
        "partnership": ["partnership", "partner", "collaboration", "alliance", "joint venture"],
        "technology": ["technology", "ai", "machine learning", "platform", "product launch", "innovation"],
        "hiring": ["hiring", "recruit", "talent", "team", "employees", "workforce"],
        "acquisition": ["acquisition", "acquires", "acquired", "merger", "buyout"],
        "leadership": ["ceo", "cto", "executive", "leadership", "appointed", "board"],
        "risk": ["layoff", "lawsuit", "investigation", "decline", "loss", "shutdown"],
    }

    def classify(self, articles: list[dict]) -> list[dict]:
        """Classify each article with category and sentiment."""
        classified = []
        for article in articles:
            title = (article.get("title") or "").lower()
            description = (article.get("description") or "").lower()
            text = f"{title} {description}"

            category = self._detect_category(text)
            sentiment = self._detect_sentiment(text)

            classified.append({
                **article,
                "category": category,
                "sentiment": sentiment,
            })

        logger.info("Classified %d articles", len(classified))
        return classified

    def _detect_category(self, text: str) -> str:
        """Detect the most relevant category for the article."""
        scores = {}
        for category, keywords in self.CATEGORY_KEYWORDS.items():
            score = sum(1 for kw in keywords if kw in text)
            if score > 0:
                scores[category] = score

        return max(scores, key=scores.get) if scores else "general"

    def _detect_sentiment(self, text: str) -> str:
        """Simple keyword-based sentiment detection."""
        positive = ["growth", "success", "launch", "innovation", "raised", "expansion", "partnership"]
        negative = ["layoff", "lawsuit", "decline", "loss", "risk", "shutdown", "failure"]

        pos_score = sum(1 for w in positive if w in text)
        neg_score = sum(1 for w in negative if w in text)

        if pos_score > neg_score:
            return "positive"
        elif neg_score > pos_score:
            return "negative"
        return "neutral"
