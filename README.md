# Enterprise Intelligence Engine

An autonomous, multi-agent business intelligence system designed to identify high-value B2B clients. Given a company domain, the engine crawls the web without human guidance, synthesizes raw signals using LLMs, and produces a justified lead score, a strategic company dossier, and a highly personalized outreach strategy targeting specific decision-makers.

## ✨ Key Features

- **Autonomous Data Collection**: 
  - Uses **Crawlee** to smartly parse and crawl company websites (handling anti-bot measures and auto-discovering links).
  - Integrates with Google News RSS to fetch the latest company developments.
  - Scrapes careers pages to detect hiring velocity and tech stack maturity.
  
- **Multi-Agent AI Analysis**:
  - **Signal Synthesizer**: Analyzes raw text to detect strategic pivots, technical debt, and fiscal pressure.
  - **Reasoning Agent**: Explains the mathematical lead score and provides a clear `PURSUE`, `MONITOR`, or `PASS` verdict with business justification.
  - **Outreach Agent**: Automatically finds the names of C-suite executives and generates a personalized cold email referencing their specific tech stack and recent news.
  
- **DataVex Service Matching**: Automatically maps detected company needs to specific DataVex service offerings (e.g., matching Kubernetes job postings to the "Cloud & DevOps" service).

- **Research Journey Trace**: Provides transparency by logging every single step, action, and time consumed by the agents in the pipeline.

---

## 🏗️ Architecture

The system is split into two halves:

1. **Data Gathering (Non-AI, Fast & Free)**
   - `WebsiteScraper`: Crawlee `BeautifulSoupCrawler`.
   - `NewsFetcher`: Google News RSS feed wrapper.
   - `HiringScraper`: Crawlee jobs crawler with SerpAPI fallback.
   - `DecisionMakerFinder`: Regex/HTML-based leadership extraction strategy.

2. **Intelligence Generation (AI, Cerebras/LLaMA-3)**
   - The Orchestrator collects all raw data and feeds it sequentially through the 3 LLM Agents (`SignalSynthesizerLLM`, `ReasoningLLM`, `OutreachLLM`).

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.10+** (for the FastAPI backend)
- **Node.js 18+** (for the React/Vite frontend)
- **Cerebras API Key** (for fast, cheap LLM inference)

### 1. Backend Setup

Open a terminal and navigate to the backend directory:
```bash
cd backend
```

Create a virtual environment and install dependencies:
```bash
python -m venv .venv

# On Windows:
.venv\Scripts\activate
# On Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Set up your environment variables:
1. Copy the sample file: `cp .env.example .env` (or create a new `.env` file).
2. Add your Cerebras key:
```env
CEREBRAS_API_KEY="your-api-key-here"

# (Optional) Fallbacks / Add-ons
OPENAI_API_KEY=""
NEWS_API_KEY=""
SERP_API_KEY=""
```

Run the backend development server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
*The API will be available at `http://localhost:8000`. You can view the interactive API docs at `http://localhost:8000/docs`.*

### 2. Frontend Setup

Open a new terminal and navigate to the frontend directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Start the frontend development server:
```bash
npm run dev
```
*The UI will be available in your browser at `http://localhost:5173`.*

---

## 💻 Usage

1. Open the frontend URL (`http://localhost:5173`) in your browser.
2. Enter a company domain (e.g., `stripe.com`, `anthropic.com`).
3. Click **Analyze**.
4. The system will spend 15-30 seconds crawling the web. Once finished, the dashboard will populate with the Lead Score, Verdict, Strategic Context, matched Services, Decision Maker, and AI-generated personalized outreach emails.
5. Click **View Reasoning Trace** at the bottom of the dashboard to see the exact steps and milliseconds taken by each agent to produce the report.
