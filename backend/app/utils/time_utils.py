"""
Time Utilities — Time and date formatting helpers.
"""

from datetime import datetime, timezone


def utc_now() -> str:
    """Get current UTC timestamp as ISO 8601 string."""
    return datetime.now(timezone.utc).isoformat()


def format_elapsed(seconds: float) -> str:
    """Format elapsed seconds into a human-readable string."""
    if seconds < 1:
        return f"{seconds * 1000:.0f}ms"
    elif seconds < 60:
        return f"{seconds:.1f}s"
    else:
        minutes = int(seconds // 60)
        remaining = seconds % 60
        return f"{minutes}m {remaining:.0f}s"


def parse_date(date_str: str) -> datetime | None:
    """Parse various date string formats."""
    formats = [
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S.%fZ",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%d",
        "%B %d, %Y",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None


def days_ago(date_str: str) -> int | None:
    """Calculate how many days ago a date was."""
    parsed = parse_date(date_str)
    if parsed:
        delta = datetime.now(timezone.utc) - parsed.replace(tzinfo=timezone.utc)
        return delta.days
    return None
