from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.graph import graph
from app.utils.path_resolver import resolve_repo_path
from app.agents.orchestrator import run_pipeline

router = APIRouter() # ✔ MUST BE THIS EXACT LINE


# -------------------------
# REQUEST MODEL
# -------------------------
class AgentRequest(BaseModel):
    repo_path: str


# -------------------------
# RUN AGENTS ENDPOINT
@router.post("/run-agents")
def run_agents(data: AgentRequest):

    # STEP 1: FIX PATH (IMPORTANT)
    return run_pipeline(data.repo_path)

    # STEP 2: RUN GRAPH WITH CLEAN PATH
     

    
