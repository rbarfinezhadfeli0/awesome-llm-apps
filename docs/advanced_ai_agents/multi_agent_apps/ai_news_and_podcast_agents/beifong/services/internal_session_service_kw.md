# internal_session_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/internal_session_service.py`

**Total Keywords:** 156


## A

### `Any`
- **Occurrences:** 6
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `agent_config_v2`
- **Occurrences:** 1
- **Context:** `from db.agent_config_v2 import INITIAL_SESSION_STATE`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `any`
- **Occurrences:** 6
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `append`
- **Occurrences:** 4
- **Context:** `query_parts.append("WHERE session_id LIKE ?")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## B

### `BEGIN`
- **Occurrences:** 1
- **Context:** `conn.execute("BEGIN IMMEDIATE")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `begin`
- **Occurrences:** 1
- **Context:** `conn.execute("BEGIN IMMEDIATE")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## C

### `COUNT`
- **Occurrences:** 1
- **Context:** `"SELECT COUNT(*)",`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class SessionService:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `conn.close()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `commit`
- **Occurrences:** 3
- **Context:** `conn.commit()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_db_path`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `conn`
- **Occurrences:** 18
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `connect`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `contextlib`
- **Occurrences:** 1
- **Context:** `from contextlib import contextmanager`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `contextmanager`
- **Occurrences:** 2
- **Context:** `from contextlib import contextmanager`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `count`
- **Occurrences:** 1
- **Context:** `"SELECT COUNT(*)",`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `count_query`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace(`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `created_at`
- **Occurrences:** 7
- **Context:** `SELECT session_id, state, created_at`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `current_time`
- **Occurrences:** 5
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `cursor`
- **Occurrences:** 24
- **Context:** `cursor = conn.cursor()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## D

### `DELETE`
- **Occurrences:** 1
- **Context:** `delete_query = "DELETE FROM session_state WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `DESC`
- **Occurrences:** 1
- **Context:** `query_parts.append("ORDER BY created_at DESC")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `Dict`
- **Occurrences:** 9
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `database`
- **Occurrences:** 1
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `datetime`
- **Occurrences:** 4
- **Context:** `from datetime import datetime`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `db.agent_config_v2`
- **Occurrences:** 1
- **Context:** `from db.agent_config_v2 import INITIAL_SESSION_STATE`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_db_path`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `db_name`
- **Occurrences:** 2
- **Context:** `def get_db_connection(db_name: str):`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `db_path`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path(db_name)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `def`
- **Occurrences:** 6
- **Context:** `def get_db_connection(db_name: str):`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `delete_query = "DELETE FROM session_state WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `delete_query`
- **Occurrences:** 2
- **Context:** `delete_query = "DELETE FROM session_state WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `delete_session`
- **Occurrences:** 1
- **Context:** `def delete_session(session_id: str) -> Dict[str, str]:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `deleted`
- **Occurrences:** 1
- **Context:** `return {"message": f"Session with ID {session_id} successfully deleted"}`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `deleting`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error deleting session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `desc`
- **Occurrences:** 1
- **Context:** `query_parts.append("ORDER BY created_at DESC")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `detail`
- **Occurrences:** 6
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `dict`
- **Occurrences:** 9
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `dumps`
- **Occurrences:** 2
- **Context:** `state_json = json.dumps(INITIAL_SESSION_STATE)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## E

### `Error`
- **Occurrences:** 5
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `Exception`
- **Occurrences:** 5
- **Context:** `except Exception as e:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `each`
- **Occurrences:** 1
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `error`
- **Occurrences:** 5
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `except`
- **Occurrences:** 6
- **Context:** `except json.JSONDecodeError:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `exception`
- **Occurrences:** 5
- **Context:** `except Exception as e:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `execute`
- **Occurrences:** 10
- **Context:** `cursor.execute(query, (session_id,))`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `existing_query`
- **Occurrences:** 4
- **Context:** `existing_query = "SELECT session_id FROM session_state WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `existing_session`
- **Occurrences:** 4
- **Context:** `existing_session = cursor.fetchone()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `extend`
- **Occurrences:** 1
- **Context:** `query_params.extend([per_page, offset])`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## F

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import HTTPException`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `fetchall`
- **Occurrences:** 1
- **Context:** `sessions = [dict(row) for row in cursor.fetchall()]`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `fetching`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `fetchone`
- **Occurrences:** 4
- **Context:** `session = cursor.fetchone()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Session not found")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `fresh`
- **Occurrences:** 1
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## G

### `Get`
- **Occurrences:** 2
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `get`
- **Occurrences:** 2
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `get_db_connection`
- **Occurrences:** 6
- **Context:** `def get_db_connection(db_name: str):`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `get_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_db_path`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `get_session`
- **Occurrences:** 2
- **Context:** `def get_session(session_id: str) -> Dict[str, Any]:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## H

### `HTTPException`
- **Occurrences:** 11
- **Context:** `from fastapi import HTTPException`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `has_next`
- **Occurrences:** 3
- **Context:** `has_next = page < total_pages`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `has_prev`
- **Occurrences:** 3
- **Context:** `has_prev = page > 1`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `httpexception`
- **Occurrences:** 11
- **Context:** `from fastapi import HTTPException`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## I

### `IMMEDIATE`
- **Occurrences:** 1
- **Context:** `conn.execute("BEGIN IMMEDIATE")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `INITIAL_SESSION_STATE`
- **Occurrences:** 3
- **Context:** `from db.agent_config_v2 import INITIAL_SESSION_STATE`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `INSERT`
- **Occurrences:** 2
- **Context:** `INSERT INTO session_state (session_id, state, created_at)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `INTO`
- **Occurrences:** 2
- **Context:** `INSERT INTO session_state (session_id, state, created_at)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `immediate`
- **Occurrences:** 1
- **Context:** `conn.execute("BEGIN IMMEDIATE")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `initial_session_state`
- **Occurrences:** 3
- **Context:** `from db.agent_config_v2 import INITIAL_SESSION_STATE`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `initializing`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error initializing session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `insert`
- **Occurrences:** 2
- **Context:** `INSERT INTO session_state (session_id, state, created_at)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `insert_query`
- **Occurrences:** 4
- **Context:** `insert_query = """`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `int`
- **Occurrences:** 2
- **Context:** `def list_sessions(page: int = 1, per_page: int = 10, search: Optional[str] = None) -> Dict[str, Any]...`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `internal`
- **Occurrences:** 1
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `internal_sessions_db`
- **Occurrences:** 5
- **Context:** `with get_db_connection("internal_sessions_db") as conn:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `into`
- **Occurrences:** 2
- **Context:** `INSERT INTO session_state (session_id, state, created_at)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `isinstance`
- **Occurrences:** 4
- **Context:** `if isinstance(e, HTTPException):`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `isoformat`
- **Occurrences:** 2
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `"items": sessions,`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## J

### `JSONDecodeError`
- **Occurrences:** 1
- **Context:** `except json.JSONDecodeError:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `join`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace(`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `json`
- **Occurrences:** 5
- **Context:** `import json`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `jsondecodeerror`
- **Occurrences:** 1
- **Context:** `except json.JSONDecodeError:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## L

### `LIKE`
- **Occurrences:** 1
- **Context:** `query_parts.append("WHERE session_id LIKE ?")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `LIMIT`
- **Occurrences:** 1
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `query_parts.append("WHERE session_id LIKE ?")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `list_sessions`
- **Occurrences:** 1
- **Context:** `def list_sessions(page: int = 1, per_page: int = 10, search: Optional[str] = None) -> Dict[str, Any]...`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `listing`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error listing sessions: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `session_dict["state"] = json.loads(session_dict["state"])`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## M

### `managing`
- **Occurrences:** 1
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `message`
- **Occurrences:** 1
- **Context:** `return {"message": f"Session with ID {session_id} successfully deleted"}`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## N

### `not`
- **Occurrences:** 3
- **Context:** `if not session:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `now`
- **Occurrences:** 2
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `ORDER`
- **Occurrences:** 1
- **Context:** `query_parts.append("ORDER BY created_at DESC")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `Optional`
- **Occurrences:** 2
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `operations`
- **Occurrences:** 1
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `optional`
- **Occurrences:** 2
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `query_parts.append("ORDER BY created_at DESC")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## P

### `page`
- **Occurrences:** 6
- **Context:** `def list_sessions(page: int = 1, per_page: int = 10, search: Optional[str] = None) -> Dict[str, Any]...`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `per_page`
- **Occurrences:** 7
- **Context:** `def list_sessions(page: int = 1, per_page: int = 10, search: Optional[str] = None) -> Dict[str, Any]...`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## Q

### `query`
- **Occurrences:** 2
- **Context:** `query = """`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `query_params`
- **Occurrences:** 5
- **Context:** `query_params = []`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `query_parts`
- **Occurrences:** 6
- **Context:** `query_parts = [`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## R

### `Row`
- **Occurrences:** 3
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `raise`
- **Occurrences:** 10
- **Context:** `raise e`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `count_query = " ".join(query_parts).replace(`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `row`
- **Occurrences:** 3
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `row_factory`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 6
- **Context:** `SELECT session_id, state, created_at`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `SET`
- **Occurrences:** 1
- **Context:** `update_query = "UPDATE session_state SET state = ? WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `Service`
- **Occurrences:** 1
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `Session`
- **Occurrences:** 10
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `SessionService`
- **Occurrences:** 3
- **Context:** `class SessionService:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `save_session`
- **Occurrences:** 1
- **Context:** `def save_session(session_id: str, state: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `saving`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error saving session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `search`
- **Occurrences:** 3
- **Context:** `def list_sessions(page: int = 1, per_page: int = 10, search: Optional[str] = None) -> Dict[str, Any]...`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `search_param`
- **Occurrences:** 2
- **Context:** `search_param = f"%{search}%"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `select`
- **Occurrences:** 6
- **Context:** `SELECT session_id, state, created_at`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `service`
- **Occurrences:** 1
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `session`
- **Occurrences:** 10
- **Context:** `"""Service for managing internal session operations."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `session_dict`
- **Occurrences:** 6
- **Context:** `session_dict = dict(session)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `session_id`
- **Occurrences:** 29
- **Context:** `def get_session(session_id: str) -> Dict[str, Any]:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `session_state`
- **Occurrences:** 8
- **Context:** `FROM session_state`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `sessions`
- **Occurrences:** 3
- **Context:** `sessions = [dict(row) for row in cursor.fetchall()]`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `sessions_query`
- **Occurrences:** 2
- **Context:** `sessions_query = " ".join(query_parts)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `sessionservice`
- **Occurrences:** 3
- **Context:** `class SessionService:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `update_query = "UPDATE session_state SET state = ? WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `sqlite3`
- **Occurrences:** 3
- **Context:** `import sqlite3`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `state`
- **Occurrences:** 11
- **Context:** `SELECT session_id, state, created_at`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `state_json`
- **Occurrences:** 5
- **Context:** `state_json = json.dumps(INITIAL_SESSION_STATE)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `staticmethod`
- **Occurrences:** 5
- **Context:** `@staticmethod`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `status_code`
- **Occurrences:** 6
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching session: {str(e)}")`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `str`
- **Occurrences:** 18
- **Context:** `def get_db_connection(db_name: str):`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `successfully`
- **Occurrences:** 1
- **Context:** `return {"message": f"Session with ID {session_id} successfully deleted"}`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## T

### `time`
- **Occurrences:** 1
- **Context:** `"""Get a fresh database connection each time."""`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `"total": total_count,`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `total_count`
- **Occurrences:** 4
- **Context:** `total_count = cursor.fetchone()[0]`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `total_pages`
- **Occurrences:** 4
- **Context:** `total_pages = (total_count + per_page - 1) // per_page if total_count > 0 else 0`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `try`
- **Occurrences:** 7
- **Context:** `try:`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `tuple`
- **Occurrences:** 2
- **Context:** `cursor.execute(count_query, tuple(query_params))`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## U

### `UPDATE`
- **Occurrences:** 1
- **Context:** `update_query = "UPDATE session_state SET state = ? WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `update`
- **Occurrences:** 1
- **Context:** `update_query = "UPDATE session_state SET state = ? WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `update_query`
- **Occurrences:** 2
- **Context:** `update_query = "UPDATE session_state SET state = ? WHERE session_id = ?"`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## V

### `VALUES`
- **Occurrences:** 2
- **Context:** `VALUES (?, ?, ?)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `values`
- **Occurrences:** 2
- **Context:** `VALUES (?, ?, ?)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## W

### `WHERE`
- **Occurrences:** 6
- **Context:** `WHERE session_id = ?`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

### `where`
- **Occurrences:** 6
- **Context:** `WHERE session_id = ?`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## Y

### `yield`
- **Occurrences:** 1
- **Context:** `yield conn`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)


## _

### `_initialize_session`
- **Occurrences:** 2
- **Context:** `return SessionService._initialize_session(session_id)`
- **See:** [internal_session_service.py docs](./internal_session_service_docs.md)

