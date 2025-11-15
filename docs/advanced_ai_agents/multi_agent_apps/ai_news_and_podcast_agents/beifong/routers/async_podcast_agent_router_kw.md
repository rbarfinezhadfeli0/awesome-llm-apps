# async_podcast_agent_router.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/async_podcast_agent_router.py`

**Total Keywords:** 81


## A

### `APIRouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `agent`
- **Occurrences:** 2
- **Context:** `"""Create or reuse a session with the podcast agent"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `all`
- **Occurrences:** 2
- **Context:** `"""List all saved podcast sessions with pagination"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `apirouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `async`
- **Occurrences:** 7
- **Context:** `async def create_session(request: SessionRequest = None):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `async_podcast_agent_service`
- **Occurrences:** 1
- **Context:** `from services.async_podcast_agent_service import podcast_agent_service`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `"""Check if a result is available for the session"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `await`
- **Occurrences:** 7
- **Context:** `return await podcast_agent_service.create_session(request)`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## B

### `BaseModel`
- **Occurrences:** 5
- **Context:** `from pydantic import BaseModel`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `basemodel`
- **Occurrences:** 5
- **Context:** `from pydantic import BaseModel`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `is_processing: bool = False`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `browser_recording_path`
- **Occurrences:** 1
- **Context:** `browser_recording_path: Optional[str] = None`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## C

### `ChatRequest`
- **Occurrences:** 2
- **Context:** `class ChatRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `ChatResponse`
- **Occurrences:** 3
- **Context:** `class ChatResponse(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `Check`
- **Occurrences:** 1
- **Context:** `"""Check if a result is available for the session"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `"""Create or reuse a session with the podcast agent"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `chat`
- **Occurrences:** 3
- **Context:** `@router.post("/chat", response_model=ChatResponse)`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `chatrequest`
- **Occurrences:** 2
- **Context:** `class ChatRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `chatresponse`
- **Occurrences:** 3
- **Context:** `class ChatResponse(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `"""Check if a result is available for the session"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `check_result_status`
- **Occurrences:** 1
- **Context:** `return await podcast_agent_service.check_result_status(request)`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `check_status`
- **Occurrences:** 1
- **Context:** `async def check_status(request: StatusRequest):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `class`
- **Occurrences:** 4
- **Context:** `class SessionRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `complete`
- **Occurrences:** 1
- **Context:** `"""Get the complete message history for a session"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `"""Create or reuse a session with the podcast agent"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `create_session`
- **Occurrences:** 2
- **Context:** `async def create_session(request: SessionRequest = None):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## D

### `Delete`
- **Occurrences:** 2
- **Context:** `@router.delete("/session/{session_id}")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `"""Delete a podcast session and all its data"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `def`
- **Occurrences:** 7
- **Context:** `async def create_session(request: SessionRequest = None):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `delete`
- **Occurrences:** 2
- **Context:** `@router.delete("/session/{session_id}")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `delete_session`
- **Occurrences:** 2
- **Context:** `async def delete_session(session_id: str):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## F

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import APIRouter`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## G

### `Get`
- **Occurrences:** 6
- **Context:** `"""Send a message to the podcast agent and get a response"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `get`
- **Occurrences:** 6
- **Context:** `"""Send a message to the podcast agent and get a response"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `get_session_history`
- **Occurrences:** 2
- **Context:** `async def get_session_history(session_id: str):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `get_supported_languages`
- **Occurrences:** 2
- **Context:** `async def get_supported_languages():`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## H

### `history`
- **Occurrences:** 1
- **Context:** `"""Get the complete message history for a session"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## I

### `int`
- **Occurrences:** 2
- **Context:** `async def list_sessions(page: int = 1, per_page: int = 10):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `is_processing`
- **Occurrences:** 1
- **Context:** `is_processing: bool = False`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `its`
- **Occurrences:** 1
- **Context:** `"""Delete a podcast session and all its data"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## L

### `List`
- **Occurrences:** 2
- **Context:** `"""List all saved podcast sessions with pagination"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `languages`
- **Occurrences:** 2
- **Context:** `@router.get("/languages")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `"""List all saved podcast sessions with pagination"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `list_sessions`
- **Occurrences:** 2
- **Context:** `async def list_sessions(page: int = 1, per_page: int = 10):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## M

### `message`
- **Occurrences:** 3
- **Context:** `message: str`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## O

### `Optional`
- **Occurrences:** 6
- **Context:** `from typing import Optional`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `optional`
- **Occurrences:** 6
- **Context:** `from typing import Optional`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## P

### `page`
- **Occurrences:** 2
- **Context:** `async def list_sessions(page: int = 1, per_page: int = 10):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `pagination`
- **Occurrences:** 1
- **Context:** `"""List all saved podcast sessions with pagination"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `per_page`
- **Occurrences:** 2
- **Context:** `async def list_sessions(page: int = 1, per_page: int = 10):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `podcast`
- **Occurrences:** 4
- **Context:** `"""Create or reuse a session with the podcast agent"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `podcast_agent_service`
- **Occurrences:** 8
- **Context:** `from services.async_podcast_agent_service import podcast_agent_service`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `@router.post("/session")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `process_type`
- **Occurrences:** 1
- **Context:** `process_type: Optional[str] = None`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `pydantic`
- **Occurrences:** 1
- **Context:** `from pydantic import BaseModel`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## R

### `request`
- **Occurrences:** 6
- **Context:** `async def create_session(request: SessionRequest = None):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `response`
- **Occurrences:** 2
- **Context:** `response: str`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `response_model`
- **Occurrences:** 2
- **Context:** `@router.post("/chat", response_model=ChatResponse)`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `result`
- **Occurrences:** 1
- **Context:** `"""Check if a result is available for the session"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `reuse`
- **Occurrences:** 1
- **Context:** `"""Create or reuse a session with the podcast agent"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `router`
- **Occurrences:** 8
- **Context:** `router = APIRouter()`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## S

### `Send`
- **Occurrences:** 1
- **Context:** `"""Send a message to the podcast agent and get a response"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `SessionRequest`
- **Occurrences:** 2
- **Context:** `class SessionRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `StatusRequest`
- **Occurrences:** 2
- **Context:** `class StatusRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `saved`
- **Occurrences:** 1
- **Context:** `"""List all saved podcast sessions with pagination"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `send`
- **Occurrences:** 1
- **Context:** `"""Send a message to the podcast agent and get a response"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.async_podcast_agent_service import podcast_agent_service`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `services.async_podcast_agent_service`
- **Occurrences:** 1
- **Context:** `from services.async_podcast_agent_service import podcast_agent_service`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `session`
- **Occurrences:** 6
- **Context:** `@router.post("/session")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `session_history`
- **Occurrences:** 1
- **Context:** `@router.get("/session_history")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `session_id`
- **Occurrences:** 9
- **Context:** `session_id: Optional[str] = None`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `session_state`
- **Occurrences:** 1
- **Context:** `session_state: str`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `sessionrequest`
- **Occurrences:** 2
- **Context:** `class SessionRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `sessions`
- **Occurrences:** 2
- **Context:** `@router.get("/sessions")`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `stage`
- **Occurrences:** 1
- **Context:** `stage: str`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `status`
- **Occurrences:** 1
- **Context:** `@router.post("/status", response_model=ChatResponse)`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `statusrequest`
- **Occurrences:** 2
- **Context:** `class StatusRequest(BaseModel):`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `str`
- **Occurrences:** 14
- **Context:** `session_id: Optional[str] = None`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `supported`
- **Occurrences:** 1
- **Context:** `"""Get the list of supported languages"""`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)


## T

### `task_id`
- **Occurrences:** 2
- **Context:** `task_id: Optional[str] = None`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Optional`
- **See:** [async_podcast_agent_router.py docs](./async_podcast_agent_router_docs.md)

