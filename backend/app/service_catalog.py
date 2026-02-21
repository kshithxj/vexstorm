"""
DataVex Service Catalog — Defines the services DataVex offers.
Used to automatically match company signals against service offerings.
"""

DATAVEX_SERVICES = [
    {
        "name": "Application Development",
        "description": (
            "Full-stack development for enterprise-grade, cloud-native, "
            "and mobile-first solutions."
        ),
        "keywords": [
            "software", "application", "web", "mobile", "full-stack",
            "frontend", "backend", "api", "microservices", "saas",
        ],
    },
    {
        "name": "AI & Data Analytics",
        "description": (
            "Custom AI solutions, predictive analytics, deep learning models, "
            "and data privacy-focused deployments."
        ),
        "keywords": [
            "ai", "machine learning", "data", "analytics", "deep learning",
            "nlp", "prediction", "ml", "data science", "llm",
        ],
    },
    {
        "name": "Cloud & DevOps",
        "description": (
            "Expertise in AWS, GCP, Azure. End-to-end CI/CD pipelines, "
            "automation, scalability, and cost optimization."
        ),
        "keywords": [
            "cloud", "aws", "gcp", "azure", "devops", "ci/cd", "kubernetes",
            "docker", "terraform", "infrastructure", "sre",
        ],
    },
    {
        "name": "Digital Transformation",
        "description": (
            "Strategic IT consulting, process automation, and bespoke solutions "
            "to optimize your business operations."
        ),
        "keywords": [
            "digital transformation", "automation", "consulting", "enterprise",
            "modernization", "legacy", "migration", "optimization",
        ],
    },
]


def get_service_names() -> list[str]:
    """Return just the service names for use in prompts."""
    return [s["name"] for s in DATAVEX_SERVICES]


def get_service_catalog_text() -> str:
    """Return a formatted text of the full catalog for LLM prompts."""
    lines = ["DataVex Service Catalog:"]
    for svc in DATAVEX_SERVICES:
        lines.append(f"  • {svc['name']}: {svc['description']}")
    return "\n".join(lines)


def match_services_to_signals(signals: dict) -> list[dict]:
    """Match DataVex services to detected company signals."""
    matches = []
    all_text = _flatten_signals_text(signals).lower()

    for svc in DATAVEX_SERVICES:
        keyword_hits = [kw for kw in svc["keywords"] if kw in all_text]
        if keyword_hits:
            matches.append({
                "service": svc["name"],
                "relevance": min(len(keyword_hits) / len(svc["keywords"]), 1.0),
                "matched_keywords": keyword_hits,
            })

    matches.sort(key=lambda x: x["relevance"], reverse=True)
    return matches


def _flatten_signals_text(signals: dict) -> str:
    """Recursively flatten signal dict values into searchable text."""
    parts = []
    for value in signals.values():
        if isinstance(value, str):
            parts.append(value)
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    parts.extend(str(v) for v in item.values())
                else:
                    parts.append(str(item))
        elif isinstance(value, dict):
            parts.append(_flatten_signals_text(value))
    return " ".join(parts)
