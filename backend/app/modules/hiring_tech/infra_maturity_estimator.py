"""
Infrastructure Maturity Estimator — Estimates infra maturity from tech stack and hiring signals.
"""

import logging

logger = logging.getLogger(__name__)


class InfraMaturityEstimator:
    """Estimates infrastructure maturity level of a company."""

    MATURITY_INDICATORS = {
        "advanced": {
            "technologies": ["Kubernetes", "Terraform", "Istio", "Prometheus", "Grafana"],
            "signals": ["sre", "platform engineering", "chaos engineering"],
            "weight": 3,
        },
        "intermediate": {
            "technologies": ["Docker", "CI/CD", "AWS", "GCP", "Azure", "Ansible"],
            "signals": ["devops", "infrastructure", "cloud migration"],
            "weight": 2,
        },
        "basic": {
            "technologies": ["Git", "Jenkins", "Basic hosting"],
            "signals": ["it support", "system admin"],
            "weight": 1,
        },
    }

    def estimate(self, tech_stack: dict, job_signals: dict) -> dict:
        """Estimate infrastructure maturity from available data."""
        all_techs = []
        for category_techs in tech_stack.get("stack", {}).values():
            all_techs.extend([t.lower() for t in category_techs])

        score = 0
        indicators_found = []

        for level, config in self.MATURITY_INDICATORS.items():
            for tech in config["technologies"]:
                if tech.lower() in all_techs:
                    score += config["weight"]
                    indicators_found.append(f"{tech} ({level})")

        # Check hiring signals
        key_signals = job_signals.get("key_signals", [])
        for signal in key_signals:
            signal_text = signal.get("signal", "").lower()
            for level, config in self.MATURITY_INDICATORS.items():
                for s in config["signals"]:
                    if s in signal_text:
                        score += config["weight"]

        # Determine maturity level
        if score >= 10:
            maturity_level = "advanced"
        elif score >= 5:
            maturity_level = "intermediate"
        else:
            maturity_level = "basic"

        result = {
            "maturity_level": maturity_level,
            "maturity_score": min(score, 15),
            "max_score": 15,
            "indicators_found": indicators_found,
            "recommendations": self._get_recommendations(maturity_level),
        }

        logger.info("Infra maturity: %s (score: %d)", maturity_level, score)
        return result

    def _get_recommendations(self, level: str) -> list[str]:
        """Get service recommendations based on maturity level."""
        recs = {
            "basic": [
                "Cloud migration services",
                "CI/CD pipeline setup",
                "Container adoption strategy",
            ],
            "intermediate": [
                "Kubernetes orchestration optimization",
                "Infrastructure as Code consulting",
                "Observability platform setup",
            ],
            "advanced": [
                "Platform engineering consulting",
                "Chaos engineering implementation",
                "Multi-cloud strategy optimization",
            ],
        }
        return recs.get(level, [])
