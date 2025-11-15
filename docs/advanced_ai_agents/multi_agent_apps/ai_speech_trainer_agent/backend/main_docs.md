# main.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/main.py`
**Size:** 1310 bytes
**Last Modified:** 2025-11-15T12:51:45.708495
**Extension:** `.py`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Python Script
- **Lines:** 43
- **Characters:** 1310

## Source Code
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from agents.coordinator_agent import coordinator_agent
from agno.agent import RunResponse
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI()

# Configure CORS to allow requests from your frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # To be replaced with the frontend's origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the request body model
class AnalysisRequest(BaseModel):
    video_url: str

# Define the entry point
@app.get("/")
async def root():
    return {"message": "Welcome to the video analysis API!"}

# Define the analysis endpoint
@app.post("/analyze")
async def analyze(request: AnalysisRequest):
    video_url = request.video_url
    prompt = f"Analyze the following video: {video_url}"
    response: RunResponse = coordinator_agent.run(prompt)

    # Assuming response.content is a Pydantic model or a dictionary
    json_compatible_response = jsonable_encoder(response.content)
    return JSONResponse(content=json_compatible_response)
```

## Overview

This Python file contains:
- 1 class(es)
- 2 function(s)
- 8 import statement(s)

## Detailed Analysis

### Class: `AnalysisRequest`


## Dependencies
- `fastapi`
- `fastapi.middleware.cors`
- `fastapi.encoders`
- `fastapi.responses`
- `pydantic`
- `agents.coordinator_agent`
- `agno.agent`
- `dotenv`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/index.md)

**Potential test file:** `main_test.py`

