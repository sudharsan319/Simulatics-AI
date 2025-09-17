
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
import os
import shutil
import tempfile
import traceback
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from llm_adapter import generate_code
from validator import validate_code
from orchestrator import run_container

app = FastAPI()

# Add CORS middleware to handle cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins - configure as needed
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods including OPTIONS
    allow_headers=["*"],  # Allow all headers
)

class PromptRequest(BaseModel):
    prompt: str
    sim: str = "turtlesim"   # default sim type

@app.post("/generate")
async def run_prompt(req: PromptRequest):
    req_id = str(uuid.uuid4())
    workdir = tempfile.mkdtemp(prefix="sim-")

    try:
        # Step 1: Call LLM to generate code
        code = generate_code(req.prompt, req.sim)
        logger.info(f"Generated code:\n{code}")

        # Step 2: Validate code
        valid, issues = validate_code(code)
        if not valid:
            logger.warning(f"Validation failed: {issues}")
            raise HTTPException(status_code=400, detail=f"Validation failed: {issues}")
        logger.info(f"Generated code passed validation, length: {len(code)} characters")

        # Step 3: Save generated code into workspace
        user_pkg = os.path.join(workdir, "src", "user_pkg")
        os.makedirs(user_pkg, exist_ok=True)
        with open(os.path.join(user_pkg, "user_node.py"), "w", encoding='utf-8') as f:  # Specified encoding
            f.write(code)

        # Step 4: Run sandbox container
        container_id = run_container(workdir, req.sim)

        # Return response in format expected by frontend
        return {
            "id": req_id, 
            "container": container_id, 
            "status": "running",
            "code": code,
            "logs": [
                f"Generated code for: {req.prompt}",
                f"Container {container_id[:12]}... started successfully",
                f"Simulation status: running"
            ],
            "stream_url": f"http://localhost:8080"  # noVNC URL for simulation viewer
        }

    except Exception as e:
        logger.error(f"Error in run_prompt: {str(e)}")
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/run-simulation")
async def run_simulation(req: PromptRequest):
    """Alias for /generate endpoint to match frontend expectations"""
    return await run_prompt(req)