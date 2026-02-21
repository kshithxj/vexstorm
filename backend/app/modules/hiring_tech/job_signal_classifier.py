"""
Job Signal Classifier — Classifies job listings into actionable signals.
"""

import logging
from collections import Counter

logger = logging.getLogger(__name__)


class JobSignalClassifier:
    """Classifies job listings into hiring signals."""

    DEPARTMENT_CATEGORIES = {
        "engineering": ["engineering", "software", "development", "backend", "frontend"],
        "ai_ml": ["ai", "ml", "machine learning", "data science", "nlp"],
        "infrastructure": ["infrastructure", "devops", "sre", "platform", "cloud"],
        "data": ["data", "analytics", "bi", "data engineering"],
        "product": ["product", "design", "ux"],
        "sales": ["sales", "business development", "account"],
        "marketing": ["marketing", "growth", "content"],
    }

    def classify(self, jobs: list[dict]) -> dict:
        """Classify job listings into signal categories."""
        signals = {
            "total_openings": len(jobs),
            "department_breakdown": {},
            "hiring_velocity": "normal",
            "key_signals": [],
            "skills_demand": {},
            "locations": [],
        }

        departments = []
        all_skills = []

        for job in jobs:
            dept = self._categorize_department(job.get("department", ""))
            departments.append(dept)
            skills = job.get("skills", [])
            all_skills.extend(skills)
            location = job.get("location", "")
            if location and location not in signals["locations"]:
                signals["locations"].append(location)

        # Department breakdown
        dept_counts = Counter(departments)
        signals["department_breakdown"] = dict(dept_counts)

        # Skills demand
        skill_counts = Counter(all_skills)
        signals["skills_demand"] = dict(skill_counts.most_common(15))

        # Hiring velocity
        if len(jobs) >= 10:
            signals["hiring_velocity"] = "high"
        elif len(jobs) >= 5:
            signals["hiring_velocity"] = "moderate"
        else:
            signals["hiring_velocity"] = "low"

        # Key signals
        if dept_counts.get("ai_ml", 0) >= 2:
            signals["key_signals"].append({
                "signal": "Heavy AI/ML investment — multiple AI roles open",
                "confidence": "high",
                "category": "technology",
            })

        if dept_counts.get("engineering", 0) >= 3:
            signals["key_signals"].append({
                "signal": "Engineering team scaling rapidly",
                "confidence": "high",
                "category": "growth",
            })

        if dept_counts.get("infrastructure", 0) >= 1:
            signals["key_signals"].append({
                "signal": "Infrastructure investment — DevOps/SRE hiring",
                "confidence": "medium",
                "category": "technology",
            })

        if len(signals["locations"]) > 2:
            signals["key_signals"].append({
                "signal": "Multi-location hiring — geographic expansion",
                "confidence": "medium",
                "category": "growth",
            })

        logger.info(
            "Classified %d jobs: %d signals detected",
            len(jobs),
            len(signals["key_signals"]),
        )

        return signals

    def _categorize_department(self, department: str) -> str:
        """Map department name to a standard category."""
        dept_lower = department.lower()
        for category, keywords in self.DEPARTMENT_CATEGORIES.items():
            if any(kw in dept_lower for kw in keywords):
                return category
        return "other"
