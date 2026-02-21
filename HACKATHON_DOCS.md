# 🏆 Enterprise Intelligence Engine — Hackathon Submission

*An autonomous, multi-agent AI system for intelligent B2B lead generation.*

---

## 💡 Inspiration
B2B Sales Development Representatives (SDRs) spend 60% of their day manually researching accounts—reading news, digging through careers pages, and looking at tech stacks to figure out 1) if a company is worth pitching, 2) who to pitch to, and 3) what to say. 

We realized that this research process is incredibly mechanical. Our goal was to build a system where the SDR simply types in a domain name (like `anthropic.com`), and an autonomous AI pipeline does hours of research in 30 seconds.

## 🛠️ What it does
The **Enterprise Intelligence Engine** is a fully automated account research platform. When given a company domain, it:
1. **Crawls the Web:** Automatically scrapes the company's website, careers page, and fetches relevant recent news.
2. **Synthesizes Intelligence:** An AI agent reads all this raw data to build a "Strategic Context" dossier (spotting things like technical debt, recent funding, or aggressive hiring).
3. **Decides (Verdict):** A Reasoning AI agent calculates a mathematical lead score and makes a hard business decision: `PURSUE`, `MONITOR`, or `PASS`.
4. **Matches Services:** It maps the company's detected needs to our specific service catalog (e.g., matching a high volume of Kubernetes jobs to our "Cloud & DevOps" service).
5. **Personalizes Outreach:** A final AI agent automatically finds the name and title of the right decision-maker (e.g., the CTO) and writes a hyper-personalized cold email that references their exact tech stack and recent news.

## ⚙️ How we built it (Architecture & "Where is the AI?")
The architecture is split into two distinct layers for speed and cost-efficiency:

### Layer 1: Data Collection (Deterministic & Fast)
We built custom Python scrapers to act as the sensory inputs since LLMs cannot easily browse the live web:
*   **Website Scraper:** Uses `Crawlee` (with anti-bot handling) to scan the company's subpages (`/about`, `/products`).
*   **Jobs Scraper:** Uses a waterfall strategy (`SerpAPI` → `Crawlee` → Fallback) to pull hundreds of active open roles, giving us insight into their technology stack.
*   **News Scraper:** Fetches from the Google News RSS feed to get the latest press releases.
*   **Decision-Maker Finder:** Uses Regex and HTML parsing to scan `/team` pages for C-suite titles without wasting AI tokens.

### Layer 2: Intelligence Generation (The 3 AI Agents)
Once the data is collected, it is passed into a sequential multi-agent AI pipeline powered by **Cerebras / LLaMA-3**:
1.  **The Synthesizer Agent:** Acts as the Business Analyst. It reads the raw text, news, and jobs, outputting structured JSON highlighting growth indicators and fiscal positioning.
2.  **The Reasoning Agent:** Acts as the Manager. It receives the Lead Score (0-100) and writes a justification explaining *why* we should pursue this lead *right now*.
3.  **The Outreach Agent:** Acts as the SDR. It takes the target executive's name and writes an initial email and follow-up email tailored to the exact DataVex services the company needs.

## 🔬 The "Research Journey" Trace
To solve the "black box" problem of AI, we built a transparent **Research Trace Logger**. The UI displays a live, millisecond-by-millisecond timeline of exactly what each scraper and agent is doing. You can see when the web crawler finishes and when the Synthesizer agent takes over.

## 🛑 Challenges we ran into
*   **Bot Protection:** Modern websites aggressively block standard scraping tools like `requests`. We had to rewrite our scraping infrastructure to use **Crawlee's BeautifulSoupCrawler** with custom concurrency limits and smart link-following to successfully fetch data without getting blocked.
*   **LLM Hallucinations:** When generating cold emails, naive LLMs tend to invent facts. We solved this by using strict Prompt Engineering and forcing the Outreach Agent to only reference technologies and news articles strictly discovered in Layer 1.
*   **Speed:** Running three LLM calls and scraping three websites sequentially took over a minute. We optimized this by running the Data Collection layer entirely in parallel using `asyncio` in Python, drastically cutting down the analysis time.

## 🚀 What's next for the Enterprise Intelligence Engine
*   **CRM Integration:** Automating the push of the generated dossier and email drafts directly into Salesforce or HubSpot.
*   **Self-Healing Scrapers:** Allowing the AI agents to fix scraping failures dynamically if a website layout changes.
*   **Bulk Processing:** Uploading a CSV of 1,000 domains and letting the agents autonomously sort them into PURSUE/PASS categories overnight.
