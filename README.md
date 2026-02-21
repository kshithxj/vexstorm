# 🧠 Enterprise Intelligence Engine

> AI-Powered Company Intelligence Platform — Analyze any company domain and surface growth signals, tech stack insights, hiring trends, and actionable outreach strategies.

---

## 🏗 Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│                        FRONTEND (React + Vite)                   │
│  ┌──────────┐ ┌─────────────────┐ ┌────────────┐ ┌────────────┐ │
│  │ HomePage  │ │AnalysisDashboard│ │ ReportView │ │ Reasoning  │ │
│  └─────┬────┘ └───────┬─────────┘ └─────┬──────┘ │ TraceView  │ │
│        └──────────────┼─────────────────┘        └─────┬──────┘ │
│                       │          API Layer              │        │
└───────────────────────┼────────────────────────────────┼────────┘
                        │  HTTP (REST)                   │
┌───────────────────────┼────────────────────────────────┼────────┐
│                    BACKEND (FastAPI)                              │
│  ┌────────────────────┴────────────────────────────────┴──────┐  │
│  │                    API Routes Layer                         │  │
│  └────────────────────────────┬────────────────────────────────┘  │
│  ┌────────────────────────────┴────────────────────────────────┐  │
│  │              Company Analysis Orchestrator                   │  │
│  │         (Parallel Execution • Retry • Timeout)               │  │
│  └───┬──────────┬──────────────┬──────────────┬───────────────┘  │
│      │          │              │              │                   │
│  ┌───┴───┐ ┌───┴────┐ ┌──────┴──────┐ ┌────┴──────┐            │
│  │Website│ │  News   │ │Hiring/Tech  │ │ AI Layer  │            │
│  │Module │ │ Module  │ │  Module     │ │ (LLM)     │            │
│  └───────┘ └────────┘ └─────────────┘ └───────────┘            │
│                                                                  │
│  ┌──────────────┐  ┌──────────────────┐  ┌──────────────────┐   │
│  │Scoring Engine│  │ Outreach Engine   │  │ Storage Layer    │   │
│  └──────────────┘  └──────────────────┘  └──────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm 9+

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
cp ../.env.example .env
# Edit .env with your API keys
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

### Quick Start (Scripts)
```bash
# Terminal 1 — Start backend
./run_backend.sh

# Terminal 2 — Start frontend
./run_frontend.sh
```

---

## 📡 API Documentation

### Endpoints

| Method | Endpoint             | Description                       |
|--------|----------------------|-----------------------------------|
| GET    | `/health`            | Health check                      |
| POST   | `/api/analyze-company` | Start a company analysis          |
| GET    | `/api/analysis/{id}` | Retrieve analysis results by ID   |

### POST `/api/analyze-company`
**Request Body:**
```json
{
  "domain": "example.com",
  "services": ["AI/ML", "Cloud Migration", "Consulting"]
}
```

**Response:**
```json
{
  "analysis_id": "uuid",
  "status": "processing",
  "message": "Analysis started for example.com"
}
```

### GET `/api/analysis/{id}`
**Response:** Full analysis report including signals, scores, reasoning trace, and outreach plan.

---

## 📦 Module Responsibilities

| Module           | Responsibility                                        |
|------------------|-------------------------------------------------------|
| **Website**      | Scrape & parse company websites for growth signals     |
| **News**         | Fetch & classify recent news articles                  |
| **Hiring/Tech**  | Detect tech stack, hiring patterns, infra maturity     |
| **AI Layer**     | LLM-powered synthesis, reasoning, outreach generation  |
| **Scoring**      | Rule-based + AI-assisted lead scoring with explainability |
| **Outreach**     | Personalized email & strategy generation               |
| **Storage**      | SQLite + JSON persistence for analysis results         |

---

## 🎬 Demo Flow

1. User enters a company domain on the **HomePage**
2. Selects relevant service categories
3. Clicks **"Run Analysis"**
4. **AnalysisDashboard** shows real-time progress with signal detection status
5. **ReportView** presents the full intelligence report with:
   - Company Overview, Growth Signals, Tech Signals, Market Signals
   - Lead Score with explanation
   - "Why Now" timing analysis
   - Outreach Plan
6. **ReasoningTraceView** shows the full audit trail: Signal → Source → Confidence → Score Impact

---

## 🔮 Future Scope

- CRM integrations (Salesforce, HubSpot)
- Multi-company batch analysis
- Competitive landscape mapping
- Custom scoring model training
- Webhook/Slack notifications
- PDF/PPT report export
- Role-based access control
- Historical trend analysis
