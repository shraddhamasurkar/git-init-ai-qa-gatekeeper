# Copilot: Create FastAPI router with two POST endpoints:
# 1) /generate-blueprint accepts title, description, acceptance_criteria and returns blueprint JSON.
# 2) /analyze-pr accepts pr_title, pr_description, diff, blueprint and returns analysis JSON.
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Any, Dict

from app.api.services.llm_client import generate_blueprint_from_prompt, analyze_pr_with_llm

router = APIRouter()

class BlueprintRequest(BaseModel):
    title: str
    description: str
    acceptance_criteria: str

class PRRequest(BaseModel):
    pr_title: str
    pr_description: str
    diff: str
    blueprint: Dict[str, Any]

@router.post("/generate-blueprint")
async def generate_blueprint(req: BlueprintRequest):
    result = await generate_blueprint_from_prompt(req.title, req.description, req.acceptance_criteria)
    return result

@router.post("/analyze-pr")
async def analyze_pr(req: PRRequest):
    result = await analyze_pr_with_llm(req.pr_title, req.pr_description, req.diff, req.blueprint)
    return result
