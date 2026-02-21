"""
News Signal Builder — Builds intelligence signals from classified news articles.
"""

import logging

logger = logging.getLogger(__name__)


class NewsSignalBuilder:
    """Transforms classified news articles into intelligence signals."""

    def build_signals(self, classified_articles: list[dict]) -> dict:
        """Build signals from classified news data."""
        signals = {
            "articles_analyzed": len(classified_articles),
            "categories": {},
            "signals": [],
            "sentiment_summary": {"positive": 0, "negative": 0, "neutral": 0},
            "timeline": [],
        }

        for article in classified_articles:
            category = article.get("category", "general")
            sentiment = article.get("sentiment", "neutral")

            # Count categories
            signals["categories"][category] = signals["categories"].get(category, 0) + 1

            # Sentiment tally
            signals["sentiment_summary"][sentiment] = (
                signals["sentiment_summary"].get(sentiment, 0) + 1
            )

            # Build individual signal
            signal = {
                "title": article.get("title", ""),
                "category": category,
                "sentiment": sentiment,
                "source": article.get("source", {}).get("name", "Unknown"),
                "date": article.get("publishedAt", ""),
                "url": article.get("url", ""),
                "confidence": "high" if sentiment != "neutral" else "medium",
            }
            signals["signals"].append(signal)

            # Timeline events
            signals["timeline"].append({
                "date": article.get("publishedAt", ""),
                "event": article.get("title", ""),
                "category": category,
            })

        logger.info(
            "Built %d news signals (%d positive, %d negative)",
            len(signals["signals"]),
            signals["sentiment_summary"]["positive"],
            signals["sentiment_summary"]["negative"],
        )

        return signals
