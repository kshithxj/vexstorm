# Packages and Dependencies

This document provides a comprehensive list of all the packages and dependencies used across the **Enterprise Intelligence Engine** project, categorized by the Backend and Frontend environments.

---

## 🐍 Backend Dependencies (Python)

The backend is built with Python and FastAPI. The dependencies are defined in `backend/requirements.txt`.

### Core Framework & Server
- **`fastapi`** (`>=0.104.0`) - Fast, modern web framework for building APIs.
- **`uvicorn`** (`>=0.24.0`) - Lightning-fast ASGI server implementation for running FastAPI.

### HTTP Clients & Data Fetching
- **`requests`** (`>=2.31.0`) - Synchronous HTTP library for simple requests.
- **`httpx`** (`>=0.25.0`) - Modern, async-compatible HTTP client.
- **`aiohttp`** (`>=3.9.0`) - Asynchronous HTTP client/server for asyncio.

### Web Scraping & HTML Parsing
- **`beautifulsoup4`** (`>=4.12.0`) - Library for pulling data out of HTML and XML files.
- **`lxml`** (`>=5.0.0`) - High-performance XML and HTML parsing library, commonly used alongside BeautifulSoup.
- **`crawlee[beautifulsoup]`** (`>=0.6.0`) - Robust web scraping and crawling library, supporting anti-bot measures.

### Data Validation & Configuration
- **`pydantic`** (`>=2.5.0`) - Data validation and settings management using Python type hinting.
- **`pydantic-settings`** (`>=2.0.0`) - Environment variable parsing aligned with Pydantic models.
- **`python-dotenv`** (`>=1.0.0`) - Reads key-value pairs from a `.env` file to set environment variables.

### Artificial Intelligence & LLMs
- **`openai`** (`>=1.6.0`) - The official OpenAI API Python SDK, used for interfacing with the Cerebras LLaMA-3 compatible endpoints.

### Database
- **`sqlalchemy`** (`>=2.0.0`) - Python SQL toolkit and Object Relational Mapper for database interaction.

---

## ⚛️ Frontend Dependencies (React Node.js)

The frontend is a single-page application built with React and Vite. The dependencies are defined in `frontend/package.json`.

### Application Dependencies
- **`react`** (`^18.3.1`) - JavaScript library for building user interfaces.
- **`react-dom`** (`^18.3.1`) - Serves as the entry point to the DOM and server renderers for React.
- **`react-router-dom`** (`^6.22.0`) - Declarative routing for React applications.

### Development Dependencies (`devDependencies`)
- **`vite`** (`^5.4.0`) - Next-generation frontend tooling and build server.
- **`@vitejs/plugin-react`** (`^4.2.1`) - Provides Fast Refresh and React preset configurations for Vite.
- **`@types/react`** (`^18.3.0`) - TypeScript definitions for React.
- **`@types/react-dom`** (`^18.3.0`) - TypeScript definitions for React DOM.
