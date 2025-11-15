# async_podcast_agent_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/async_podcast_agent_service.py`

**Total Keywords:** 267


## A

### `AsyncResult`
- **Occurrences:** 1
- **Context:** `task = agent_chat.AsyncResult(task_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `AttributeError`
- **Occurrences:** 1
- **Context:** `except (json.JSONDecodeError, AttributeError) as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `access`
- **Occurrences:** 1
- **Context:** `os.access(browser_recording_path, os.R_OK)):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `active`
- **Occurrences:** 1
- **Context:** `print(f"Error checking active task: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `again`
- **Occurrences:** 1
- **Context:** `"response": f"I encountered an error while processing your request: {str(e)}. Please try again.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `agent_chat`
- **Occurrences:** 3
- **Context:** `from services.celery_tasks import agent_chat`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `agent_config_v2`
- **Occurrences:** 1
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `aiosqlite`
- **Occurrences:** 6
- **Context:** `import aiosqlite`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `already`
- **Occurrences:** 1
- **Context:** `"response": "Your request is already being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `sessions.append({"session_id": row["session_id"], "topic": title, "stage": stage, "updated_at": upda...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `assets`
- **Occurrences:** 2
- **Context:** `print(f"Session {session_id} is in 'complete' stage, keeping assets but removing session record")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `assistant`
- **Occurrences:** 2
- **Context:** `if msg.get("role") in ["user", "assistant"] and "content" in msg:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `associated`
- **Occurrences:** 1
- **Context:** `return {"success": True, "message": f"Session {session_id} and its associated data deleted successfu...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `async`
- **Occurrences:** 23
- **Context:** `async def get_active_task(self, session_id):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `asyncio`
- **Occurrences:** 1
- **Context:** `from redis.asyncio import ConnectionPool, Redis`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `asyncresult`
- **Occurrences:** 1
- **Context:** `task = agent_chat.AsyncResult(task_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `attributeerror`
- **Occurrences:** 1
- **Context:** `except (json.JSONDecodeError, AttributeError) as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `audio`
- **Occurrences:** 2
- **Context:** `print(f"Deleted audio file: {audio_path}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `audio_path`
- **Occurrences:** 4
- **Context:** `audio_path = os.path.join(PODCAST_AUIDO_DIR, audio_url)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `audio_url`
- **Occurrences:** 4
- **Context:** `audio_url = session_state.get("audio_url")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `available_langs`
- **Occurrences:** 2
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `await`
- **Occurrences:** 15
- **Context:** `lock_info = await self.redis.get(f"lock_info:{session_id}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## B

### `banner`
- **Occurrences:** 2
- **Context:** `print(f"Deleted banner image: {banner_path}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `banner_path`
- **Occurrences:** 4
- **Context:** `banner_path = os.path.join(PODCAST_IMG_DIR, banner_url)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `banner_url`
- **Occurrences:** 4
- **Context:** `banner_url = session_state.get("banner_url")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `being`
- **Occurrences:** 3
- **Context:** `"response": "Your request is already being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `is_processing = bool(task_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `browser_recording_path`
- **Occurrences:** 17
- **Context:** `browser_recording_path = webm_files[0]`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `but`
- **Occurrences:** 2
- **Context:** `print(f"Session {session_id} is in 'complete' stage, keeping assets but removing session record")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## C

### `COUNT`
- **Occurrences:** 3
- **Context:** `async with conn.execute("SELECT COUNT(*) as count FROM podcast_sessions") as cursor:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `ConnectionPool`
- **Occurrences:** 2
- **Context:** `from redis.asyncio import ConnectionPool, Redis`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `celery_tasks`
- **Occurrences:** 1
- **Context:** `from services.celery_tasks import agent_chat`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `chat`
- **Occurrences:** 5
- **Context:** `async def chat(self, request):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `check_result_status`
- **Occurrences:** 1
- **Context:** `async def check_result_status(self, request):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `checking`
- **Occurrences:** 4
- **Context:** `print(f"Error checking active task: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class PodcastAgentService:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `col`
- **Occurrences:** 8
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `commit`
- **Occurrences:** 1
- **Context:** `await conn.commit()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `complete`
- **Occurrences:** 2
- **Context:** `is_completed = stage == "complete" or session_state.get("podcast_generated", False)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_agent_session_db_path`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `conn`
- **Occurrences:** 19
- **Context:** `async with aiosqlite.connect(db_path) as conn:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `connect`
- **Occurrences:** 5
- **Context:** `async with aiosqlite.connect(db_path) as conn:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `connection_pool`
- **Occurrences:** 1
- **Context:** `self.redis = Redis(connection_pool=self.redis_pool)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `connectionpool`
- **Occurrences:** 2
- **Context:** `from redis.asyncio import ConnectionPool, Redis`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `content`
- **Occurrences:** 13
- **Context:** `content={`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `continue`
- **Occurrences:** 1
- **Context:** `continue`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `count`
- **Occurrences:** 3
- **Context:** `async with conn.execute("SELECT COUNT(*) as count FROM podcast_sessions") as cursor:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `create_session`
- **Occurrences:** 1
- **Context:** `async def create_session(self, request=None):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `cursor`
- **Occurrences:** 24
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## D

### `DELETE`
- **Occurrences:** 2
- **Context:** `await conn.execute("DELETE FROM podcast_sessions WHERE session_id = ?", (session_id,))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `DESC`
- **Occurrences:** 1
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `Deleted`
- **Occurrences:** 5
- **Context:** `print(f"Deleted banner image: {banner_path}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `data`
- **Occurrences:** 5
- **Context:** `"response": "No session data found.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `db.agent_config_v2`
- **Occurrences:** 1
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_agent_session_db_path`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `db_path`
- **Occurrences:** 10
- **Context:** `db_path = get_agent_session_db_path()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `decode`
- **Occurrences:** 1
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `def __init__(self):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `delay`
- **Occurrences:** 1
- **Context:** `task = agent_chat.delay(request.session_id, request.message)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `delete`
- **Occurrences:** 2
- **Context:** `await conn.execute("DELETE FROM podcast_sessions WHERE session_id = ?", (session_id,))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `delete_session`
- **Occurrences:** 1
- **Context:** `async def delete_session(self, session_id: str):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `deleted`
- **Occurrences:** 5
- **Context:** `print(f"Deleted banner image: {banner_path}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `deleting`
- **Occurrences:** 5
- **Context:** `print(f"Error deleting banner image: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `deletion`
- **Occurrences:** 1
- **Context:** `print(f"Error parsing session data for deletion: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `desc`
- **Occurrences:** 1
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `description`
- **Occurrences:** 4
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `if result and isinstance(result, dict):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `directory`
- **Occurrences:** 2
- **Context:** `print(f"Deleted recordings directory: {recording_dir}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `dumps`
- **Occurrences:** 2
- **Context:** `"session_state": json.dumps(session_state),`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## E

### `Error`
- **Occurrences:** 33
- **Context:** `print(f"Error parsing lock info: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `Exception`
- **Occurrences:** 15
- **Context:** `except Exception as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif task.state == "SUCCESS":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `"response": f"I encountered an error while processing your request: {str(e)}. Please try again.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `enumerate`
- **Occurrences:** 4
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `environ`
- **Occurrences:** 3
- **Context:** `self.redis_host = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `error`
- **Occurrences:** 33
- **Context:** `print(f"Error parsing lock info: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `error_info`
- **Occurrences:** 2
- **Context:** `error_info = str(task.result) if task.result else f"Task failed with state: {task.state}"`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `except`
- **Occurrences:** 17
- **Context:** `except (json.JSONDecodeError, AttributeError) as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `exception`
- **Occurrences:** 15
- **Context:** `except Exception as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `execute`
- **Occurrences:** 9
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `exist_ok`
- **Occurrences:** 4
- **Context:** `os.makedirs(PODCAST_DIR, exist_ok=True)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `existence`
- **Occurrences:** 1
- **Context:** `print(f"Error checking session existence: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `exists`
- **Occurrences:** 6
- **Context:** `exists = row is not None`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## F

### `Failed`
- **Occurrences:** 3
- **Context:** `error_info = str(task.result) if task.result else f"Task failed with state: {task.state}"`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `failed`
- **Occurrences:** 3
- **Context:** `error_info = str(task.result) if task.result else f"Task failed with state: {task.state}"`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `fastapi`
- **Occurrences:** 2
- **Context:** `from fastapi import status`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `fastapi.responses`
- **Occurrences:** 1
- **Context:** `from fastapi.responses import JSONResponse`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `fetchall`
- **Occurrences:** 1
- **Context:** `rows = await cursor.fetchall()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `fetchone`
- **Occurrences:** 7
- **Context:** `row = await cursor.fetchone()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `file`
- **Occurrences:** 2
- **Context:** `print(f"Deleted audio file: {audio_path}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `formatted_messages`
- **Occurrences:** 5
- **Context:** `formatted_messages = []`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `found`
- **Occurrences:** 2
- **Context:** `"response": "No session data found.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `from_url`
- **Occurrences:** 1
- **Context:** `self.redis_pool = ConnectionPool.from_url(f"redis://{self.redis_host}:{self.redis_port}/{self.redis_...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## G

### `get`
- **Occurrences:** 22
- **Context:** `self.redis_host = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `get_active_task`
- **Occurrences:** 3
- **Context:** `async def get_active_task(self, session_id):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `get_agent_session_db_path`
- **Occurrences:** 6
- **Context:** `from db.config import get_agent_session_db_path`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `get_session`
- **Occurrences:** 4
- **Context:** `session = SessionService.get_session(session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `get_session_history`
- **Occurrences:** 1
- **Context:** `async def get_session_history(self, session_id: str):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `get_session_state`
- **Occurrences:** 2
- **Context:** `return await self.get_session_state(request.session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `get_supported_languages`
- **Occurrences:** 1
- **Context:** `async def get_supported_languages(self):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `getattr`
- **Occurrences:** 1
- **Context:** `task_id = getattr(request, "task_id", None)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `getsize`
- **Occurrences:** 1
- **Context:** `os.path.getsize(browser_recording_path) > 8192 and`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `glob`
- **Occurrences:** 3
- **Context:** `import glob`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## H

### `history`
- **Occurrences:** 1
- **Context:** `return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"error": f"Error ret...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `http_400_bad_request`
- **Occurrences:** 1
- **Context:** `status_code=status.HTTP_400_BAD_REQUEST,`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `http_404_not_found`
- **Occurrences:** 1
- **Context:** `return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"error": f"Session with ID {sess...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `http_500_internal_server_error`
- **Occurrences:** 6
- **Context:** `status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## I

### `idle`
- **Occurrences:** 2
- **Context:** `"stage": "idle",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `idx`
- **Occurrences:** 8
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `image`
- **Occurrences:** 2
- **Context:** `print(f"Deleted banner image: {banner_path}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `info`
- **Occurrences:** 1
- **Context:** `print(f"Error parsing lock info: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `int`
- **Occurrences:** 2
- **Context:** `self.redis_port = int(os.environ.get("REDIS_PORT", 6379))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `internal_session_service`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `is_completed`
- **Occurrences:** 3
- **Context:** `is_completed = stage == "complete" or session_state.get("podcast_generated", False)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `is_processing`
- **Occurrences:** 17
- **Context:** `"is_processing": True,`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `isinstance`
- **Occurrences:** 4
- **Context:** `if result and isinstance(result, dict):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `its`
- **Occurrences:** 1
- **Context:** `return {"success": True, "message": f"Session {session_id} and its associated data deleted successfu...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## J

### `JSONDecodeError`
- **Occurrences:** 2
- **Context:** `except (json.JSONDecodeError, AttributeError) as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `JSONResponse`
- **Occurrences:** 9
- **Context:** `from fastapi.responses import JSONResponse`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `join`
- **Occurrences:** 5
- **Context:** `recordings_dir = os.path.join("podcasts/recordings", session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `json`
- **Occurrences:** 7
- **Context:** `import json`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `jsondecodeerror`
- **Occurrences:** 2
- **Context:** `except (json.JSONDecodeError, AttributeError) as e:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `jsonresponse`
- **Occurrences:** 9
- **Context:** `from fastapi.responses import JSONResponse`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## K

### `keeping`
- **Occurrences:** 1
- **Context:** `print(f"Session {session_id} is in 'complete' stage, keeping assets but removing session record")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## L

### `LIMIT`
- **Occurrences:** 1
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `lambda`
- **Occurrences:** 4
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `languages`
- **Occurrences:** 1
- **Context:** `return {"languages": AVAILABLE_LANGS}`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `list`
- **Occurrences:** 3
- **Context:** `return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"error": f"Failed to...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `list_sessions`
- **Occurrences:** 1
- **Context:** `async def list_sessions(self, page=1, per_page=10):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `listing`
- **Occurrences:** 1
- **Context:** `print(f"Error listing sessions: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `loads`
- **Occurrences:** 2
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `localhost`
- **Occurrences:** 1
- **Context:** `self.redis_host = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `lock`
- **Occurrences:** 1
- **Context:** `print(f"Error parsing lock info: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `lock_data`
- **Occurrences:** 2
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `lock_info`
- **Occurrences:** 4
- **Context:** `lock_info = await self.redis.get(f"lock_info:{session_id}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## M

### `makedirs`
- **Occurrences:** 4
- **Context:** `os.makedirs(PODCAST_DIR, exist_ok=True)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `max_connections`
- **Occurrences:** 1
- **Context:** `self.redis_pool = ConnectionPool.from_url(f"redis://{self.redis_host}:{self.redis_port}/{self.redis_...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `memory`
- **Occurrences:** 6
- **Context:** `if row["memory"]:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `memory_data`
- **Occurrences:** 4
- **Context:** `memory_data = json.loads(row["memory"]) if isinstance(row["memory"], str) else row["memory"]`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `message`
- **Occurrences:** 3
- **Context:** `task = agent_chat.delay(request.session_id, request.message)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `messages`
- **Occurrences:** 6
- **Context:** `if "messages" in run and isinstance(run["messages"], list):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `msg`
- **Occurrences:** 9
- **Context:** `for msg in run["messages"]:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## N

### `name`
- **Occurrences:** 4
- **Context:** `select name from sqlite_master`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `new_session_id`
- **Occurrences:** 2
- **Context:** `new_session_id = str(uuid.uuid4())`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `not`
- **Occurrences:** 9
- **Context:** `exists = row is not None`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `ORDER`
- **Occurrences:** 1
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## P

### `PENDING`
- **Occurrences:** 1
- **Context:** `if task.state == "PENDING" or task.state == "STARTED":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `PODCAST_DIR`
- **Occurrences:** 2
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `Please`
- **Occurrences:** 1
- **Context:** `"response": f"I encountered an error while processing your request: {str(e)}. Please try again.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `Podcast`
- **Occurrences:** 1
- **Context:** `title = session_state.get("title", "Untitled Podcast")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `PodcastAgentService`
- **Occurrences:** 2
- **Context:** `class PodcastAgentService:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `async def list_sessions(self, page=1, per_page=10):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `pagination`
- **Occurrences:** 2
- **Context:** `"pagination": {`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `parsing`
- **Occurrences:** 5
- **Context:** `print(f"Error parsing lock info: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `path`
- **Occurrences:** 10
- **Context:** `recordings_dir = os.path.join("podcasts/recordings", session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `pending`
- **Occurrences:** 1
- **Context:** `if task.state == "PENDING" or task.state == "STARTED":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `per_page`
- **Occurrences:** 9
- **Context:** `async def list_sessions(self, page=1, per_page=10):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `please`
- **Occurrences:** 1
- **Context:** `"response": f"I encountered an error while processing your request: {str(e)}. Please try again.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast`
- **Occurrences:** 1
- **Context:** `title = session_state.get("title", "Untitled Podcast")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_agent_service`
- **Occurrences:** 1
- **Context:** `podcast_agent_service = PodcastAgentService()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_auido_dir`
- **Occurrences:** 3
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_dir`
- **Occurrences:** 2
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_generated`
- **Occurrences:** 1
- **Context:** `is_completed = stage == "complete" or session_state.get("podcast_generated", False)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_img_dir`
- **Occurrences:** 3
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_recordings_dir`
- **Occurrences:** 3
- **Context:** `from db.agent_config_v2 import PODCAST_DIR, PODCAST_AUIDO_DIR, PODCAST_IMG_DIR, PODCAST_RECORDINGS_D...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcast_sessions`
- **Occurrences:** 9
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcastagentservice`
- **Occurrences:** 2
- **Context:** `class PodcastAgentService:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `podcasts`
- **Occurrences:** 1
- **Context:** `recordings_dir = os.path.join("podcasts/recordings", session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `preserved`
- **Occurrences:** 1
- **Context:** `return {"success": True, "message": f"Session {session_id} deleted, but assets preserved"}`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `print`
- **Occurrences:** 16
- **Context:** `print(f"Error parsing lock info: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `process_type`
- **Occurrences:** 8
- **Context:** `"process_type": "chat",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `processed`
- **Occurrences:** 3
- **Context:** `"response": "Your request is already being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `processing`
- **Occurrences:** 5
- **Context:** `"stage": "processing",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## R

### `Received`
- **Occurrences:** 1
- **Context:** `"response": "Error: Received result for wrong session.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `Redis`
- **Occurrences:** 6
- **Context:** `from redis.asyncio import ConnectionPool, Redis`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `r_ok`
- **Occurrences:** 1
- **Context:** `os.access(browser_recording_path, os.R_OK)):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `received`
- **Occurrences:** 1
- **Context:** `"response": "Error: Received result for wrong session.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `record`
- **Occurrences:** 1
- **Context:** `print(f"Session {session_id} is in 'complete' stage, keeping assets but removing session record")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `recording_dir`
- **Occurrences:** 4
- **Context:** `recording_dir = os.path.join(PODCAST_RECORDINGS_DIR, session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `recordings`
- **Occurrences:** 3
- **Context:** `recordings_dir = os.path.join("podcasts/recordings", session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `recordings_dir`
- **Occurrences:** 2
- **Context:** `recordings_dir = os.path.join("podcasts/recordings", session_id)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `redis`
- **Occurrences:** 6
- **Context:** `from redis.asyncio import ConnectionPool, Redis`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `redis.asyncio`
- **Occurrences:** 1
- **Context:** `from redis.asyncio import ConnectionPool, Redis`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `redis_db`
- **Occurrences:** 3
- **Context:** `self.redis_db = int(os.environ.get("REDIS_DB", 0))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `redis_host`
- **Occurrences:** 3
- **Context:** `self.redis_host = os.environ.get("REDIS_HOST", "localhost")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `redis_pool`
- **Occurrences:** 2
- **Context:** `self.redis_pool = ConnectionPool.from_url(f"redis://{self.redis_host}:{self.redis_port}/{self.redis_...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `redis_port`
- **Occurrences:** 3
- **Context:** `self.redis_port = int(os.environ.get("REDIS_PORT", 6379))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `remove`
- **Occurrences:** 2
- **Context:** `os.remove(banner_path)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `removing`
- **Occurrences:** 1
- **Context:** `print(f"Session {session_id} is in 'complete' stage, keeping assets but removing session record")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `request`
- **Occurrences:** 25
- **Context:** `async def create_session(self, request=None):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `required`
- **Occurrences:** 1
- **Context:** `content={"error": "Session ID is required"},`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `response`
- **Occurrences:** 10
- **Context:** `"response": "Your request is already being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `responses`
- **Occurrences:** 1
- **Context:** `from fastapi.responses import JSONResponse`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `result`
- **Occurrences:** 11
- **Context:** `result = task.result`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `retrieving`
- **Occurrences:** 2
- **Context:** `"response": f"Error retrieving session state: {str(e)}",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `rmtree`
- **Occurrences:** 1
- **Context:** `shutil.rmtree(recording_dir)`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `role`
- **Occurrences:** 4
- **Context:** `if msg.get("role") in ["user", "assistant"] and "content" in msg:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `row`
- **Occurrences:** 30
- **Context:** `row = await cursor.fetchone()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `row_factory`
- **Occurrences:** 4
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `rows`
- **Occurrences:** 2
- **Context:** `rows = await cursor.fetchall()`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `run`
- **Occurrences:** 4
- **Context:** `for run in memory_data["runs"]:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `runs`
- **Occurrences:** 3
- **Context:** `if "runs" in memory_data and isinstance(memory_data["runs"], list):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 8
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `STARTED`
- **Occurrences:** 1
- **Context:** `if task.state == "PENDING" or task.state == "STARTED":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `SUCCESS`
- **Occurrences:** 3
- **Context:** `elif task.state == "SUCCESS":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `Session`
- **Occurrences:** 24
- **Context:** `print(f"Error checking session existence: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `SessionService`
- **Occurrences:** 5
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `select`
- **Occurrences:** 8
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `self`
- **Occurrences:** 28
- **Context:** `def __init__(self):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `services`
- **Occurrences:** 2
- **Context:** `from services.celery_tasks import agent_chat`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `services.celery_tasks`
- **Occurrences:** 1
- **Context:** `from services.celery_tasks import agent_chat`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `services.internal_session_service`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `session`
- **Occurrences:** 24
- **Context:** `print(f"Error checking session existence: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `session_data`
- **Occurrences:** 6
- **Context:** `async with conn.execute("SELECT session_data FROM podcast_sessions WHERE session_id = ?", (session_i...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `session_id`
- **Occurrences:** 74
- **Context:** `async def get_active_task(self, session_id):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `session_state`
- **Occurrences:** 27
- **Context:** `"session_state": "{}",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `sessions`
- **Occurrences:** 7
- **Context:** `"sessions": [],`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `sessionservice`
- **Occurrences:** 5
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `shutil`
- **Occurrences:** 2
- **Context:** `import shutil`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `sqlite_master`
- **Occurrences:** 2
- **Context:** `select name from sqlite_master`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `stage`
- **Occurrences:** 19
- **Context:** `"stage": "processing",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `started`
- **Occurrences:** 1
- **Context:** `if task.state == "PENDING" or task.state == "STARTED":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `state`
- **Occurrences:** 13
- **Context:** `if task.state == "PENDING" or task.state == "STARTED":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `status`
- **Occurrences:** 11
- **Context:** `from fastapi import status`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `status_code`
- **Occurrences:** 8
- **Context:** `status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `still`
- **Occurrences:** 1
- **Context:** `"response": "Your request is still being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `str`
- **Occurrences:** 14
- **Context:** `new_session_id = str(uuid.uuid4())`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `success`
- **Occurrences:** 3
- **Context:** `elif task.state == "SUCCESS":`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `successfully`
- **Occurrences:** 1
- **Context:** `return {"success": True, "message": f"Session {session_id} and its associated data deleted successfu...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## T

### `Task`
- **Occurrences:** 12
- **Context:** `print(f"Error checking active task: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `table`
- **Occurrences:** 6
- **Context:** `where type='table' and name='podcast_sessions'`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `task`
- **Occurrences:** 12
- **Context:** `print(f"Error checking active task: {e}")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `task_id`
- **Occurrences:** 20
- **Context:** `task_id = lock_data.get("task_id")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `title`
- **Occurrences:** 3
- **Context:** `title = session_state.get("title", "Untitled Podcast")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `tool_calls`
- **Occurrences:** 1
- **Context:** `if msg.get("role") == "assistant" and "tool_calls" in msg:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `topic`
- **Occurrences:** 1
- **Context:** `sessions.append({"session_id": row["session_id"], "topic": title, "stage": stage, "updated_at": upda...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `total`
- **Occurrences:** 2
- **Context:** `"total": 0,`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `total_pages`
- **Occurrences:** 2
- **Context:** `"total_pages": 0,`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `total_sessions`
- **Occurrences:** 3
- **Context:** `total_sessions = row["count"] if row else 0`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `try`
- **Occurrences:** 18
- **Context:** `try:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `type`
- **Occurrences:** 2
- **Context:** `where type='table' and name='podcast_sessions'`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## U

### `Untitled`
- **Occurrences:** 1
- **Context:** `title = session_state.get("title", "Untitled Podcast")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `untitled`
- **Occurrences:** 1
- **Context:** `title = session_state.get("title", "Untitled Podcast")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `updated_at`
- **Occurrences:** 6
- **Context:** `"SELECT session_id, session_data, updated_at FROM podcast_sessions ORDER BY updated_at DESC LIMIT ? ...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `user`
- **Occurrences:** 1
- **Context:** `if msg.get("role") in ["user", "assistant"] and "content" in msg:`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `utf`
- **Occurrences:** 1
- **Context:** `lock_data = json.loads(lock_info.decode("utf-8"))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `uuid`
- **Occurrences:** 2
- **Context:** `import uuid`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `uuid4`
- **Occurrences:** 1
- **Context:** `new_session_id = str(uuid.uuid4())`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## W

### `WHERE`
- **Occurrences:** 7
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `web_search_recording`
- **Occurrences:** 3
- **Context:** `web_search_recording = session_state.get("web_search_recording")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `webm`
- **Occurrences:** 1
- **Context:** `webm_files = glob.glob(os.path.join(recordings_dir, "*.webm"))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `webm_files`
- **Occurrences:** 3
- **Context:** `webm_files = glob.glob(os.path.join(recordings_dir, "*.webm"))`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `welcome`
- **Occurrences:** 1
- **Context:** `stage = session_state.get("stage", "welcome")`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `where`
- **Occurrences:** 7
- **Context:** `async with conn.execute("SELECT 1 FROM podcast_sessions WHERE session_id = ?", (session_id,)) as cur...`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `"response": f"I encountered an error while processing your request: {str(e)}. Please try again.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `wrong`
- **Occurrences:** 1
- **Context:** `"response": "Error: Received result for wrong session.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## Y

### `Your`
- **Occurrences:** 4
- **Context:** `"response": "Your request is already being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `your`
- **Occurrences:** 4
- **Context:** `"response": "Your request is already being processed.",`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)


## _

### `__init__`
- **Occurrences:** 1
- **Context:** `def __init__(self):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `_browser_recording`
- **Occurrences:** 3
- **Context:** `def _browser_recording(self, session_id):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

### `_get_chat_messages`
- **Occurrences:** 2
- **Context:** `async def _get_chat_messages(self, row, session_id):`
- **See:** [async_podcast_agent_service.py docs](./async_podcast_agent_service_docs.md)

