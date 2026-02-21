import httpx
import time
import json

def test_api():
    print("Starting analysis for stripe.com...")
    # Trigger analysis
    response = httpx.post(
        "http://localhost:8000/api/analyze-company",
        json={"domain": "stripe.com"},
        timeout=10.0
    )
    data = response.json()
    analysis_id = data["analysis_id"]
    print(f"Analysis started with ID: {analysis_id}")
    
    # Poll for results
    while True:
        res = httpx.get(f"http://localhost:8000/api/analysis/{analysis_id}")
        status_data = res.json()
        
        status = status_data.get("status")
        progress = status_data.get("progress", 0)
        print(f"Status: {status} ({progress}%) - {status_data.get('phase_label', '')}")
        
        if status in ["completed", "failed"]:
            break
            
        time.sleep(3)
        
    print("\n--- FINAL REPORT SUMMARY ---")
    if status == "completed":
        print(f"Overview: {json.dumps(status_data.get('company_overview', {}), indent=2)}")
        print(f"\nVerdict: {json.dumps(status_data.get('verdict', {}), indent=2)}")
        print(f"\nPrimary Decision Maker: {json.dumps(status_data.get('primary_decision_maker', {}), indent=2)}")
        print(f"\nService Matches: {len(status_data.get('datavex_service_matches', []))}")
        print(f"Top Match: {status_data.get('datavex_service_matches', [])[0]['service'] if status_data.get('datavex_service_matches', []) else 'None'}")
        print(f"\nResearch Trace Steps: {len(status_data.get('research_journey', {}).get('trace', []))}")
        print(f"Total Research Time: {status_data.get('research_journey', {}).get('summary', {}).get('total_elapsed_seconds')}s")

if __name__ == "__main__":
    test_api()
