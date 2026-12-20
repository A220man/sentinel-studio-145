"""
FastAPI application serving the Compact Memory skill.

Provides a simple REST API to invoke skills. Currently only compact-memory skill is implemented.
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "skills", "compact-memory"))
from compact_memory import compact_memory

app = FastAPI(title="Sentinel Skills API", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/skill")
async def invoke_skill(request: Request):
    """Invoke a skill.

    Expected JSON body:
    {
        "skill": "compact-memory",
        "input": "<prose notes>"
    }
    """
    body = await request.json()
    skill = body.get("skill")
    if skill != "compact-memory":
        raise HTTPException(status_code=400, detail="Unknown skill")
    input_text = body.get("input", "")
    result = compact_memory(input_text)
    return JSONResponse(content={"output": result})
