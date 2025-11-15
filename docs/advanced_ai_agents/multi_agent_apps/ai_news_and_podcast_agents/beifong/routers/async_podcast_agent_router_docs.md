# async_podcast_agent_router.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/async_podcast_agent_router.py`
**Size:** 2122 bytes
**Last Modified:** 2025-11-15T12:51:45.620493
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
- **Lines:** 72
- **Characters:** 2122

## Source Code
```python
from fastapi import APIRouter
from typing import Optional
from pydantic import BaseModel
from services.async_podcast_agent_service import podcast_agent_service

router = APIRouter()


class SessionRequest(BaseModel):
    session_id: Optional[str] = None


class ChatRequest(BaseModel):
    session_id: str
    message: str


class ChatResponse(BaseModel):
    session_id: str
    response: str
    stage: str
    session_state: str
    is_processing: bool = False
    process_type: Optional[str] = None
    task_id: Optional[str] = None
    browser_recording_path: Optional[str] = None


class StatusRequest(BaseModel):
    session_id: str
    task_id: Optional[str] = None  


@router.post("/session")
async def create_session(request: SessionRequest = None):
    """Create or reuse a session with the podcast agent"""
    return await podcast_agent_service.create_session(request)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a message to the podcast agent and get a response"""
    return await podcast_agent_service.chat(request)


@router.post("/status", response_model=ChatResponse)
async def check_status(request: StatusRequest):
    """Check if a result is available for the session"""
    return await podcast_agent_service.check_result_status(request)


@router.get("/sessions")
async def list_sessions(page: int = 1, per_page: int = 10):
    """List all saved podcast sessions with pagination"""
    return await podcast_agent_service.list_sessions(page, per_page)


@router.get("/session_history")
async def get_session_history(session_id: str):
    """Get the complete message history for a session"""
    return await podcast_agent_service.get_session_history(session_id)


@router.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """Delete a podcast session and all its data"""
    return await podcast_agent_service.delete_session(session_id)

@router.get("/languages")
async def get_supported_languages():
    """Get the list of supported languages"""
    return await podcast_agent_service.get_supported_languages()

```

## Overview

This Python file contains:
- 4 class(es)
- 7 function(s)
- 4 import statement(s)

## Detailed Analysis

### Class: `SessionRequest`

### Class: `ChatRequest`

### Class: `ChatResponse`

### Class: `StatusRequest`


## Dependencies
- `fastapi`
- `typing`
- `pydantic`
- `services.async_podcast_agent_service`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/index.md)

**Potential test file:** `async_podcast_agent_router_test.py`

