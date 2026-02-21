"""
Domain Utilities — Domain name parsing and validation helpers.
"""

import re
from urllib.parse import urlparse


def normalize_domain(domain: str) -> str:
    """Normalize a domain name (remove protocol, www, trailing slash)."""
    domain = domain.strip().lower()
    if domain.startswith(("http://", "https://")):
        parsed = urlparse(domain)
        domain = parsed.netloc or parsed.path
    domain = domain.removeprefix("www.")
    domain = domain.rstrip("/")
    return domain


def extract_company_name(domain: str) -> str:
    """Extract a likely company name from a domain."""
    normalized = normalize_domain(domain)
    name = normalized.split(".")[0]
    name = re.sub(r"[-_]", " ", name)
    return name.title()


def is_valid_domain(domain: str) -> bool:
    """Validate a domain name format."""
    pattern = r"^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z]{2,})+$"
    normalized = normalize_domain(domain)
    return bool(re.match(pattern, normalized))


def get_root_domain(domain: str) -> str:
    """Get the root domain from a full domain."""
    normalized = normalize_domain(domain)
    parts = normalized.split(".")
    if len(parts) >= 2:
        return ".".join(parts[-2:])
    return normalized
