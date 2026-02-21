"""
Text Cleaner — Text processing and cleaning utilities.
"""

import re
import html


def clean_html(raw_html: str) -> str:
    """Remove HTML tags and decode entities."""
    text = re.sub(r"<[^>]+>", " ", raw_html)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def truncate(text: str, max_length: int = 500) -> str:
    """Truncate text to a maximum length."""
    if len(text) <= max_length:
        return text
    return text[:max_length].rsplit(" ", 1)[0] + "..."


def extract_keywords(text: str, min_length: int = 3) -> list[str]:
    """Extract unique keywords from text."""
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    stopwords = {"the", "and", "for", "are", "but", "not", "you", "all", "can", "had", "her", "was", "one", "our", "out", "has", "have", "been", "from", "with", "this", "that", "they", "will", "would", "there", "their", "what", "about", "which", "when", "make", "like", "time", "just", "know", "take", "come", "could", "than", "look", "only", "into", "year", "some", "them"}
    return list(set(w for w in words if len(w) >= min_length and w not in stopwords))


def normalize_text(text: str) -> str:
    """Normalize whitespace and casing."""
    text = re.sub(r"\s+", " ", text).strip()
    return text
