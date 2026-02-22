import asyncio
import sys
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

# Ensure the app module can be found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.modules.ai_layer.outreach_llm import OutreachLLM
from app.modules.ai_layer.llm_client import LLMClient

async def main():
    llm = OutreachLLM()
    # Intercept to print the raw LLM response before parsing
    original_generate_json = llm.llm.generate_json
    
    async def intercept_generate_json(system_prompt, user_prompt):
        raw_response = await original_generate_json(system_prompt, user_prompt)
        print("=== RAW LLM RESPONSE ===")
        print(repr(raw_response))
        print("========================")
        return raw_response
        
    llm.llm.generate_json = intercept_generate_json
    
    signals = {"growth_signals": [{"signal": "Hiring DevOps", "strength": "high"}]}
    score = {"total_score": 85, "verdict": "PURSUE"}
    
    res = await llm.generate_outreach("midwestlogistics.com", signals, score)
    print("Parsed Result keys:", res.keys())

asyncio.run(main())
