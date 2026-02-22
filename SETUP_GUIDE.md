# 🚀 Setup Guide — Enterprise Intelligence Engine

Follow these instructions to get the **Enterprise Intelligence Engine** project up and running on your local machine.

---

## 🛠️ Prerequisites

Ensure you have the following installed:
- **Python 3.10+**
- **Node.js 18+** & **npm**
- **Git**

---

## 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd enterprise-intelligence-engine
```

---

## 2️⃣ Backend Setup (FastAPI)

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   - **Windows:**
     ```bash
     python -m venv .venv
     .venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables:**
   - Copy the example `.env` file from the project root to the `backend` directory:
     ```bash
     cp ../.env.example .env
     ```
   - Open `.env` and add your API keys:
     - `OPENAI_API_KEY`: Your Cerebras/OpenAI compatible key.
     - `NEWS_API_KEY`: For real-time news fetching.
     - `SERP_API_KEY`: (Optional) For enhanced job board scraping.

5. **Run the Backend:**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
   *The API will be live at `http://localhost:8000`. Access interactive docs at `/docs`.*

---

## 3️⃣ Frontend Setup (React + Vite)

1. **Navigate to the frontend directory:**
   ```bash
   cd ../frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run the Development Server:**
   ```bash
   npm run dev
   ```
   *The dashboard will be available at `http://localhost:5173`.*

---

## 🏃 Quick Start (Scripts)

If you are on a Unix-like system (macOS/Linux or Git Bash on Windows), you can use the provided shell scripts from the project root:

- **Start Backend:** `./run_backend.sh`
- **Start Frontend:** `./run_frontend.sh`

---

## 🏗️ Architecture Overview

- **Backend:** FastAPI handles the multi-agent pipeline (Scraping -> LLM Synthesis -> Scoring -> Outreach).
- **Frontend:** React/Vite provides a real-time dashboard with a detailed "Research Trace" for transparency.

For more details on the project structure, see [PROJECT_STRUCTURE.md](file:///c:/Users/Kshithi/vexstorm/enterprise-intelligence-engine/PROJECT_STRUCTURE.md).
