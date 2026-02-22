"""
Enterprise Intelligence Engine — FastAPI Application
Main entry point: app init, middleware, router registration, health check.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analysis_routes import router as analysis_router
from app.api.health_routes import router as health_router
from app.api.discovery_routes import router as discovery_router
from app.config import settings
from app.logging_config import setup_logging

setup_logging()

app = FastAPI(
    title="Enterprise Intelligence Engine",
    description="AI-Powered Company Intelligence Platform",
    version="1.0.0",
)

# --- CORS Middleware ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Register Routers ---
app.include_router(health_router, tags=["Health"])
app.include_router(analysis_router, prefix="/api", tags=["Analysis"])
app.include_router(discovery_router, prefix="/api", tags=["Discovery"])


@app.on_event("startup")
async def startup_event():
    """Initialize resources on startup."""
    print(f"🚀 Enterprise Intelligence Engine started")
    print(f"   Model: {settings.LLM_MODEL}")
    print(f"   Timeout: {settings.REQUEST_TIMEOUT}s")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup resources on shutdown."""
    print("🛑 Shutting down Enterprise Intelligence Engine")
