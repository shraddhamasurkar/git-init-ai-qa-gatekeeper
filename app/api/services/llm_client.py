# Copilot: Create an async LLM client wrapper that reads OPENAI_API_KEY from .env and exposes:
# - generate_blueprint_from_prompt(title, description, acceptance_criteria)
# - analyze_pr_with_llm(pr_title, pr_description, diff, blueprint)
# For now return deterministic JSON stubs; include TODO comments where to call OpenAI.
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

async def generate_blueprint_from_prompt(title, description, acceptance_criteria):
    # TODO: replace stub with real LLM call
    return {
        "blueprint_id": "bp-001",
        "tests": [
            {"id":"T1","title":"Valid OTP flow","type":"UT","priority":"high","steps":["request reset","receive otp","submit otp"],"expected":"password reset success","automation_hint":"unit test for otp validation"},
            {"id":"T2","title":"OTP expiry","type":"IT","priority":"high","steps":["request reset","wait 11 minutes","submit otp"],"expected":"otp expired","automation_hint":"integration test with time simulation"}
        ],
        "summary": "Generated blueprint stub"
    }

async def analyze_pr_with_llm(pr_title, pr_description, diff, blueprint):
    # TODO: replace stub with real LLM call
    coverage_map = {t["id"]: False for t in blueprint.get("tests", [])}
    missing_ut = [t["id"] for t in blueprint.get("tests", []) if t["type"] == "UT" and not coverage_map[t["id"]]]
    missing_it = [t["id"] for t in blueprint.get("tests", []) if t["type"] == "IT" and not coverage_map[t["id"]]]
    return {
        "changed_modules": ["auth.py"] if "auth.py" in diff else [],
        "coverage_map": coverage_map,
        "missing_ut_tests": missing_ut,
        "missing_it_tests": missing_it,
        "potential_bugs": [],
        "risk_score": 60
    }
