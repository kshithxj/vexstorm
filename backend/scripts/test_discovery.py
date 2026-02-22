import asyncio
from app.models.discovery_models import DiscoveryRequest
from app.modules.discovery.discovery_engine import ProspectDiscoveryEngine

async def run():
    request = DiscoveryRequest(services=["Application Development", "Cloud & DevOps"], max_results=3)
    engine = ProspectDiscoveryEngine()
    print("Running discovery...")
    result = await engine.run_discovery(request)
    print(f"Found {len(result.prospects)} prospects.")
    for idx, p in enumerate(result.prospects):
        print(f"\n{idx+1}. {p.company_name} ({p.domain}) - Score: {p.overall_priority_score}")
        print(f"   Match: {p.matched_services}")
        print(f"   Urgency: {p.urgency_reason}")
        for s in p.signals:
            print(f"   - Signal: {s.signal_text}")

if __name__ == "__main__":
    asyncio.run(run())
