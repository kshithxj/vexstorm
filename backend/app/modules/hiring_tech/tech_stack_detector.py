"""
Tech Stack Detector — Detects technologies used by a company from various signals.
"""

import logging
from collections import Counter

logger = logging.getLogger(__name__)


class TechStackDetector:
    """Identifies the technology stack of a company."""

    TECH_CATEGORIES = {
        "languages": ["Python", "JavaScript", "TypeScript", "Java", "Go", "Rust", "C++", "Ruby", "PHP", "Scala"],
        "frameworks": ["FastAPI", "Django", "Flask", "React", "Vue.js", "Angular", "Next.js", "Spring", "Rails"],
        "cloud": ["AWS", "GCP", "Azure", "Cloudflare", "DigitalOcean", "Heroku"],
        "databases": ["PostgreSQL", "MySQL", "MongoDB", "Redis", "Elasticsearch", "Snowflake", "DynamoDB"],
        "devops": ["Docker", "Kubernetes", "Terraform", "CI/CD", "Jenkins", "GitHub Actions", "Ansible"],
        "data": ["Spark", "Airflow", "Kafka", "dbt", "Flink", "Databricks"],
        "ml_ai": ["PyTorch", "TensorFlow", "NLP", "MLOps", "Hugging Face", "LangChain"],
    }

    def detect(self, domain: str, jobs: list[dict]) -> dict:
        """Detect technology stack from job listings and other signals."""
        all_skills = []
        for job in jobs:
            all_skills.extend(job.get("skills", []))

        skill_counts = Counter(all_skills)
        detected = {
            "stack": {},
            "primary_technologies": [],
            "stack_maturity": "emerging",
        }

        # Categorize detected technologies
        for category, techs in self.TECH_CATEGORIES.items():
            found = [t for t in techs if skill_counts.get(t, 0) > 0]
            if found:
                detected["stack"][category] = found

        # Primary technologies (most mentioned)
        detected["primary_technologies"] = [
            {"name": name, "mentions": count}
            for name, count in skill_counts.most_common(10)
        ]

        # Stack maturity assessment
        total_categories = len(detected["stack"])
        if total_categories >= 5:
            detected["stack_maturity"] = "mature"
        elif total_categories >= 3:
            detected["stack_maturity"] = "growing"
        else:
            detected["stack_maturity"] = "emerging"

        logger.info(
            "Detected %d tech categories for %s (maturity: %s)",
            total_categories,
            domain,
            detected["stack_maturity"],
        )

        return detected
