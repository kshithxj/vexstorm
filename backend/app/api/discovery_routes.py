import logging
from fastapi import APIRouter

from app.models.discovery_models import DiscoveryRequest, DiscoveryResponse
from app.modules.discovery.discovery_engine import ProspectDiscoveryEngine

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/discover", response_model=DiscoveryResponse)
async def run_discovery(request: DiscoveryRequest):
    """Run real-time internet discovery to find prospect companies matching criteria."""
    logger.info("Executing real-time prospect discovery for services: %s", request.services)
    
    engine = ProspectDiscoveryEngine()
    response = await engine.run_discovery(request)
    
    logger.info("Discovery complete. Found %d prospects.", len(response.prospects))
    return response
