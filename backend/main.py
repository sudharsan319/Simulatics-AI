from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid, os, shutil, tempfile

from llm_adapter import generate_code
from validator import validate_code
from orchestrator import run_container

app = FastAPI()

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

        # Step 2: Validate code
        valid, issues = validate_code(code)
        if not valid:
            raise HTTPException(status_code=400, detail=f"Validation failed: {issues}")

        # Step 3: Save generated code into workspace
        user_pkg = os.path.join(workdir, "src", "user_pkg")
        os.makedirs(user_pkg, exist_ok=True)
        with open(os.path.join(user_pkg, "user_node.py"), "w") as f:
            f.write(code)

        # Step 4: Run sandbox container
        container_id = run_container(workdir, req.sim)

        return {"id": req_id, "container": container_id, "status": "running"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
