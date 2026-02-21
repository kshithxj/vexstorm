import urllib.request
import json
import time
import sys

def test_api(domain="anthropic.com"):
    print(f"Starting analysis for {domain}...")
    
    # Trigger analysis
    req = urllib.request.Request(
        "http://127.0.0.1:8000/api/analyze-company",
        data=json.dumps({"domain": domain}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            analysis_id = data["analysis_id"]
            print(f"Analysis started with ID: {analysis_id}")
    except Exception as e:
        print(f"Failed to start analysis: {e}")
        return

    # Poll for results
    while True:
        req = urllib.request.Request(f"http://127.0.0.1:8000/api/analysis/{analysis_id}")
        try:
            with urllib.request.urlopen(req) as response:
                status_data = json.loads(response.read().decode())
                
                status = status_data.get("status")
                progress = status_data.get("progress", 0)
                print(f"Status: {status} ({progress}%) - {status_data.get('phase_label', '')}")
                
                if status in ["completed", "failed"]:
                    break
                    
                time.sleep(3)
        except Exception as e:
            print(f"Polling failed: {e}")
            break
            
    print("\n" + "="*50)
    print("FINAL REPORT (Subset showing the 5 gap fixes)")
    print("="*50)
    
    if status == "completed":
        print("\n1. VERDICT (PURSUE/PASS/MONITOR):")
        print(json.dumps(status_data.get("verdict", {}), indent=2))
        
        print("\n2. PRIMARY DECISION MAKER:")
        print(json.dumps(status_data.get("primary_decision_maker", {}), indent=2))
        
        print("\n3. DATAVEX SERVICE MATCHES:")
        matches = status_data.get("datavex_service_matches", [])
        if matches:
            print(f"Top Match: {matches[0]['service']} ({matches[0]['relevance']*100:.0f}% fit)")
        else:
            print("No matches")
            
        print("\n4. STRATEGIC CONTEXT:")
        print(json.dumps(status_data.get("strategic_context", {}), indent=2))
        
        trace = status_data.get("research_journey", {}).get("trace", [])
        print(f"\n5. RESEARCH JOURNEY TRACE ({len(trace)} steps):")
        for step in trace:
            print(f"  [{step['elapsed_seconds']}s] {step['agent']} -> {step['action']}")
            print(f"      Result: {step['result']}")

if __name__ == "__main__":
    test_api()
