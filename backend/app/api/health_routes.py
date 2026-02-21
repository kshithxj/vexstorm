"""
Health Check Routes
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Return application health status."""
    return {
        "status": "healthy",
        "service": "Enterprise Intelligence Engine",
        "version": "1.0.0",
    }
