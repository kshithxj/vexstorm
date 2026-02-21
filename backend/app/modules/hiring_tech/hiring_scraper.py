"""
Hiring Scraper — Fetches real job listings for a company.

Strategy (waterfall):
  1. SerpAPI Google Jobs search (if SERP_API_KEY is set)
  2. Crawlee-powered careers page crawl (follows links into job postings)
  3. Mock data (development fallback)
"""

import logging
import re
import httpx
from bs4 import BeautifulSoup
from datetime import timedelta
from crawlee.crawlers import BeautifulSoupCrawler, BeautifulSoupCrawlingContext
from crawlee import ConcurrencySettings
from app.config import settings

logger = logging.getLogger(__name__)


class HiringScraper:
    """Scrapes real job listing data for a company using Crawlee."""

    SERP_JOBS_URL = "https://serpapi.com/search.json"

    # Common career page URL patterns to seed the crawl
    CAREER_PATHS = [
        "/careers",
        "/jobs",
        "/career",
        "/join-us",
        "/work-with-us",
        "/about/careers",
        "/company/careers",
    ]

    # Keywords used to detect department from title/description
    DEPT_KEYWORDS = {
        "Engineering": ["engineer", "developer", "software", "backend", "frontend", "fullstack", "swe"],
        "AI/ML": ["machine learning", "ml ", "ai ", "data scientist", "nlp", "deep learning"],
        "Data": ["data engineer", "data analyst", "analytics", "bi ", "etl"],
        "Infrastructure": ["devops", "sre", "infrastructure", "platform", "cloud", "reliability"],
        "Product": ["product manager", "product design", "ux", "ui "],
        "Sales": ["sales", "account executive", "business development", "bdr", "sdr"],
        "Marketing": ["marketing", "growth", "content", "brand", "seo"],
        "Design": ["designer", "design", "creative"],
        "HR": ["recruiter", "people", "talent", "hr "],
    }

    # Common tech skills to detect in descriptions
    SKILL_KEYWORDS = [
        "Python", "JavaScript", "TypeScript", "Java", "Go", "Rust", "C++", "Ruby",
        "React", "Vue.js", "Angular", "Next.js", "Node.js", "FastAPI", "Django", "Flask", "Spring",
        "AWS", "GCP", "Azure", "Cloudflare",
        "Docker", "Kubernetes", "Terraform", "CI/CD", "Jenkins", "GitHub Actions",
        "PostgreSQL", "MySQL", "MongoDB", "Redis", "Elasticsearch", "Snowflake", "DynamoDB",
        "Spark", "Airflow", "Kafka", "dbt",
        "PyTorch", "TensorFlow", "NLP", "MLOps", "LangChain",
        "Figma", "Jira", "Agile", "Scrum",
    ]

    # Regex pattern for job-title-like headings
    JOB_TITLE_PATTERN = re.compile(
        r"(engineer|developer|designer|manager|analyst|scientist|director|lead|coordinator|specialist)",
        re.IGNORECASE,
    )

    async def scrape(self, domain: str) -> list[dict]:
        """Fetch job listings using the best available method."""
        company_name = domain.split(".")[0].capitalize()

        # --- Method 1: SerpAPI Google Jobs (richest data) ---
        if settings.SERP_API_KEY:
            try:
                jobs = await self._scrape_serpapi(company_name, domain)
                if jobs:
                    logger.info("SerpAPI returned %d jobs for %s", len(jobs), domain)
                    return jobs
            except Exception as e:
                logger.warning("SerpAPI failed for %s: %s", domain, str(e))

        # --- Method 2: Crawlee-powered careers page crawl ---
        try:
            jobs = await self._crawl_careers_pages(domain)
            if jobs:
                logger.info("Crawlee found %d jobs for %s", len(jobs), domain)
                return jobs
        except Exception as e:
            logger.warning("Crawlee careers crawl failed for %s: %s", domain, str(e))

        # --- Method 3: Mock fallback (development only) ---
        logger.warning("All hiring sources failed for %s, returning mock data", domain)
        return self._get_mock_jobs(company_name)

    # ------------------------------------------------------------------ #
    # Method 1: SerpAPI
    # ------------------------------------------------------------------ #
    async def _scrape_serpapi(self, company_name: str, domain: str) -> list[dict]:
        """Search Google Jobs via SerpAPI for company job listings."""
        async with httpx.AsyncClient(timeout=settings.REQUEST_TIMEOUT) as client:
            response = await client.get(
                self.SERP_JOBS_URL,
                params={
                    "engine": "google_jobs",
                    "q": f"{company_name} jobs",
                    "api_key": settings.SERP_API_KEY,
                },
            )
            data = response.json()

        raw_jobs = data.get("jobs_results", [])
        return [self._normalize_serpapi_job(job) for job in raw_jobs[:15]]

    def _normalize_serpapi_job(self, job: dict) -> dict:
        """Convert SerpAPI job result to our standard format."""
        title = job.get("title", "")
        description = job.get("description", "")
        return {
            "title": title,
            "department": self._detect_department(title, description),
            "location": job.get("location", ""),
            "type": self._extract_job_type(job.get("detected_extensions", {})),
            "description": description[:500],
            "posted": job.get("detected_extensions", {}).get("posted_at", ""),
            "skills": self._extract_skills(description),
            "source": "serpapi",
        }

    def _extract_job_type(self, extensions: dict) -> str:
        """Extract job type from SerpAPI extensions."""
        if extensions.get("work_from_home"):
            return "remote"
        schedule = extensions.get("schedule_type", "")
        if "full" in schedule.lower():
            return "full-time"
        if "part" in schedule.lower():
            return "part-time"
        if "contract" in schedule.lower():
            return "contract"
        return "full-time"

    # ------------------------------------------------------------------ #
    # Method 2: Crawlee-powered careers page crawl
    # ------------------------------------------------------------------ #
    async def _crawl_careers_pages(self, domain: str) -> list[dict]:
        """Use Crawlee to crawl the company's careers pages and follow links."""
        seed_urls = [f"https://{domain}{path}" for path in self.CAREER_PATHS]
        jobs = []

        crawler = BeautifulSoupCrawler(
            max_requests_per_crawl=15,
            request_handler_timeout=timedelta(seconds=settings.REQUEST_TIMEOUT),
            concurrency_settings=ConcurrencySettings(
                max_concurrency=3,
                min_concurrency=1,
                desired_concurrency=1,
            ),
        )

        @crawler.router.default_handler
        async def request_handler(context: BeautifulSoupCrawlingContext) -> None:
            url = context.request.url
            context.log.info(f"Crawling careers: {url}")

            # Parse this page for job listings
            page_jobs = self._parse_careers_html(context.soup, url)
            jobs.extend(page_jobs)

            # Follow links that look like they lead to more jobs
            await context.enqueue_links(
                strategy="same-domain",
                include=[
                    re.compile(r".*(job|career|position|opening|apply|role).*", re.IGNORECASE),
                ],
            )

        try:
            await crawler.run(seed_urls)
        except Exception as e:
            logger.warning("Crawlee careers crawl error: %s", str(e))

        return jobs

    def _parse_careers_html(self, soup: BeautifulSoup, source_url: str) -> list[dict]:
        """Extract job listings from a parsed careers page."""
        jobs = []

        # --- Approach 1: Look for structured job cards/links ---
        job_containers = self._find_job_containers(soup)

        for container in job_containers[:20]:
            title_text = container.get_text(strip=True)
            if len(title_text) < 5 or len(title_text) > 120:
                continue

            parent = container.find_parent(["li", "div", "tr", "article"])
            context_text = parent.get_text(" ", strip=True) if parent else title_text

            jobs.append({
                "title": title_text[:100],
                "department": self._detect_department(title_text, context_text),
                "location": self._extract_location(context_text),
                "type": "full-time",
                "description": context_text[:500],
                "posted": "",
                "skills": self._extract_skills(context_text),
                "source": source_url,
            })

        # --- Approach 2: Fallback — extract from headings ---
        if not jobs:
            for heading in soup.find_all(["h3", "h4", "h5"]):
                text = heading.get_text(strip=True)
                if self.JOB_TITLE_PATTERN.search(text):
                    parent = heading.find_parent(["li", "div", "section", "article"])
                    context = parent.get_text(" ", strip=True) if parent else text

                    jobs.append({
                        "title": text[:100],
                        "department": self._detect_department(text, context),
                        "location": self._extract_location(context),
                        "type": "full-time",
                        "description": context[:500],
                        "posted": "",
                        "skills": self._extract_skills(context),
                        "source": source_url,
                    })

        return jobs[:15]

    def _find_job_containers(self, soup: BeautifulSoup) -> list:
        """Find elements that likely represent job listings."""
        candidates = []

        # Look for links to job-related URLs
        for selector in [
            'a[href*="job"]', 'a[href*="career"]', 'a[href*="position"]',
            'a[href*="opening"]', 'a[href*="apply"]', 'a[href*="lever.co"]',
            'a[href*="greenhouse.io"]', 'a[href*="workday"]', 'a[href*="ashby"]',
        ]:
            candidates.extend(soup.select(selector))

        # Also look for common class names
        for class_pattern in ["job", "position", "opening", "vacancy", "career"]:
            candidates.extend(
                soup.find_all(
                    ["li", "div", "article"],
                    class_=lambda c: c and class_pattern in str(c).lower()
                )
            )

        # Deduplicate
        seen = set()
        unique = []
        for el in candidates:
            text = el.get_text(strip=True)[:80]
            if text and text not in seen:
                seen.add(text)
                unique.append(el)

        return unique

    # ------------------------------------------------------------------ #
    # Shared helpers
    # ------------------------------------------------------------------ #
    def _detect_department(self, title: str, description: str) -> str:
        """Classify job into a department based on title and description."""
        combined = f"{title} {description}".lower()
        for dept, keywords in self.DEPT_KEYWORDS.items():
            if any(kw in combined for kw in keywords):
                return dept
        return "Other"

    def _extract_location(self, text: str) -> str:
        """Try to pull out a location string from context text."""
        location_patterns = [
            r"(Remote)",
            r"(Hybrid)",
            r"([A-Z][a-z]+(?:\s[A-Z][a-z]+)?,\s*[A-Z]{2})",  # City, ST
            r"((?:San|New|Los|Las)\s[A-Z][a-z]+)",  # Multi-word cities
        ]
        for pattern in location_patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1)
        return ""

    def _extract_skills(self, text: str) -> list[str]:
        """Extract recognized tech skills from text."""
        found = []
        text_lower = text.lower()
        for skill in self.SKILL_KEYWORDS:
            if skill.lower() in text_lower:
                found.append(skill)
        return found

    # ------------------------------------------------------------------ #
    # Mock fallback
    # ------------------------------------------------------------------ #
    def _get_mock_jobs(self, company_name: str) -> list[dict]:
        """Return mock job listing data for development/testing."""
        return [
            {
                "title": "Senior Software Engineer",
                "department": "Engineering",
                "location": "San Francisco, CA",
                "type": "full-time",
                "description": "Build scalable microservices using Python, FastAPI, and Kubernetes.",
                "posted": "2026-02-10",
                "skills": ["Python", "FastAPI", "Kubernetes", "AWS", "PostgreSQL"],
                "source": "mock",
            },
            {
                "title": "Machine Learning Engineer",
                "department": "AI/ML",
                "location": "Remote",
                "type": "full-time",
                "description": "Develop and deploy ML models for natural language processing.",
                "posted": "2026-02-08",
                "skills": ["Python", "PyTorch", "NLP", "MLOps", "Docker"],
                "source": "mock",
            },
            {
                "title": "DevOps Engineer",
                "department": "Infrastructure",
                "location": "New York, NY",
                "type": "full-time",
                "description": "Manage CI/CD pipelines and cloud infrastructure on AWS and GCP.",
                "posted": "2026-02-05",
                "skills": ["AWS", "GCP", "Terraform", "Docker", "Kubernetes", "CI/CD"],
                "source": "mock",
            },
            {
                "title": "Product Manager",
                "department": "Product",
                "location": "San Francisco, CA",
                "type": "full-time",
                "description": "Lead product strategy for enterprise SaaS platform.",
                "posted": "2026-02-01",
                "skills": ["Agile"],
                "source": "mock",
            },
            {
                "title": "Data Engineer",
                "department": "Data",
                "location": "Remote",
                "type": "full-time",
                "description": "Build data pipelines and analytics infrastructure.",
                "posted": "2026-01-28",
                "skills": ["Python", "Spark", "Airflow", "Snowflake", "dbt"],
                "source": "mock",
            },
        ]
