# Enterprise Intelligence Engine — Architecture & Project Structure

This document provides a detailed overview of the system architecture and the complete directory structure for the **Enterprise Intelligence Engine**.

---

## 🏗️ System Architecture

The Enterprise Intelligence Engine is designed as a multi-agent pipeline splitting responsibilities between deterministic data collection and AI-driven reasoning.

### 1. Data Collection Layer (Fast, Deterministic)
This layer acts as the "sensory input" for the system, gathering unstructured data autonomously.
- **Website Scraper:** Navigates company pages (`/about`, `/products`) using `Crawlee`.
- **News Scraper:** Fetches real-time press releases and news using Google News RSS.
- **Hiring & Tech Scraper:** Pulls active job listings to understand tech stack maturity and scale (via SerpApi/Crawlee fallback).
- **Decision-Maker Finder:** Regex/HTML-based fast scanning of `/team` and `/about` pages to extract key executives without burning LLM tokens.

### 2. Intelligence Generation Layer (AI, Cerebras/LLaMA-3)
This layer takes the unstructured data from the collection layer, synthesizing it into strategic insights.
- **Signal Synthesizer Agent:** Analyzes raw text for growth constraints, expansion signals, technical debt, and fiscal pressure.
- **Reasoning Agent (Lead Scoring):** Takes quantitative signals, calculates a mathematical lead score, and provides a business justification (Verdict: `PURSUE`, `MONITOR`, `PASS`).
- **Outreach Strategy Agent:** Selects the optimal executive target and writes hyper-personalized drafts matching DataVex service offerings to detected company needs.

### 3. Orchestration & Traceability
- **The Orchestrator:** Manages the sequential flow, handling parallel crawling tasks followed by sequential execution of the 3 LLM agents.
- **Research Trace Logger:** A telemetry system maintaining a continuous timeline of each agent and scraper's action with millisecond-precision transparency.

---

## 📂 Project Directory Structure

The repository is modularly cleanly divided between the FastAPI backend and the React/Vite frontend.

```text
enterprise-intelligence-engine/
│
├── backend/                              # Python / FastAPI Backend
│   ├── app/                              # Application Root
│   │   ├── api/                          # FastAPI endpoints & routes
│   │   ├── models/                       # Data models, Pydantic schemas
│   │   ├── modules/                      # Core Intelligence Pipeline Modules
│   │   │   ├── ai_layer/                 # LLM Synthesizer, Reasoning, and Outreach agents
│   │   │   ├── website/                  # Puppeteer/Crawlee website scrapers
│   │   │   ├── news/                     # News fetching logic (Google RSS)
│   │   │   ├── hiring_tech/              # Job board data extraction
│   │   │   ├── outreach/                 # Decision Maker identification utilities
│   │   │   ├── scoring/                  # Mathematical lead scoring algorithms
│   │   │   ├── discovery/                # Automated scanning for new company targets
│   │   │   ├── competitive/              # Competitive gap and market positioning
│   │   │   └── research_trace.py         # Millisecond-precision trace logging mechanism
│   │   ├── orchestrator/                 # Workflow runner connecting scrapers -> AI agents
│   │   ├── storage/                      # In-memory or persistent state caching
│   │   ├── utils/                        # Shared helpers (logging, formatting)
│   │   ├── main.py                       # FastAPI application entry point
│   │   ├── config.py                     # Environment variables & constants
│   │   └── service_catalog.py            # Definitions for DataVex service matchings
│   ├── scripts/                          # DB migrations, build, or deploy scripts
│   ├── tests/                            # Pytest suites
│   ├── requirements.txt                  # Python dependencies
│   └── .env.example                      # Environment variables template
│
├── frontend/                             # React / Vite Frontend Dashboard
│   ├── src/
│   │   ├── api/                          # Axios hooks connecting to FastAPI backend
│   │   ├── components/                   # Independent UI pieces (e.g., ScoreCard, SignalCard)
│   │   ├── pages/                        # Full views
│   │   │   ├── HomePage.jsx              # Domain input and scanning trigger
│   │   │   ├── AnalysisDashboard.jsx     # Main intelligence dossier display
│   │   │   ├── ReportView.jsx            # Printable summary of the analysis report
│   │   │   └── ReasoningTraceView.jsx    # UI mapping the exact timeline of agent actions
│   │   ├── store/                        # Zustand or Redux global state management
│   │   ├── styles/                       # CSS (global & component-level)
│   │   ├── config/                       # Frontend environment configs
│   │   ├── App.jsx                       # Root React Component
│   │   └── main.jsx                      # React DOM rendering entry point
│   ├── index.html                        # App container
│   └── vite.config.js                    # Vite bundler configuration
│
├── ARCHITECTURE_DESIGN.md                # Detailed narrative on system architectural philosophy
├── HACKATHON_DOCS.md                     # Pitch constraints, inspiration, and roadmap overview
├── README.md                             # Setup instructions, features list, and deployment guide
├── docker-compose.yml                    # Containerization instructions
├── run_backend.sh                        # Shell script to kickstart backend dev server
└── run_frontend.sh                       # Shell script to kickstart frontend dev server
```

## 🔄 Data Pipeline Example Flow

1. **User Action:** Submits `example.com` on `frontend/src/pages/HomePage.jsx` -> Sends POST request to `backend/app/api/endpoints`.
2. **Orchestration:** `backend/app/orchestrator/` spins up:
   - `backend/app/modules/website/`
   - `backend/app/modules/hiring_tech/`
   - `backend/app/modules/news/`
3. **Data Logging:** Each async scrape reports time and status to `backend/app/modules/research_trace.py`.
4. **Synthesis:** `backend/app/modules/ai_layer/` consumes the raw text to produce signals.
5. **Scoring:** `backend/app/modules/scoring/` computes a priority value.
6. **Matching & Action:** Services from `service_catalog.py` matched, outreach drafted for the decision maker.
7. **Response:** Unified JSON output streams back to `frontend/src/pages/AnalysisDashboard.jsx` for rendering.
