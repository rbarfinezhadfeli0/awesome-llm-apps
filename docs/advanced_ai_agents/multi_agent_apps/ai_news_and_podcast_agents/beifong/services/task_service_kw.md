# task_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/task_service.py`

**Total Keywords:** 232


## A

### `AVG`
- **Occurrences:** 1
- **Context:** `COALESCE(AVG(CASE WHEN end_time IS NOT NULL`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Any`
- **Occurrences:** 11
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `active_tasks`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `"""Get all tasks with optional filtering."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `allowed_fields`
- **Occurrences:** 2
- **Context:** `allowed_fields = [`
- **See:** [task_service.py docs](./task_service_docs.md)

### `already`
- **Occurrences:** 3
- **Context:** `"""Check if a task with the given type already exists."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `any`
- **Occurrences:** 11
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `append`
- **Occurrences:** 3
- **Context:** `set_clauses.append(f"{field} = ?")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `are`
- **Occurrences:** 1
- **Context:** `"""Get tasks that are due to run."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `async`
- **Occurrences:** 10
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `status_code=400, detail=f"Invalid task type: '{task_type}'. Please select a valid task type from the...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `avg`
- **Occurrences:** 1
- **Context:** `COALESCE(AVG(CASE WHEN end_time IS NOT NULL`
- **See:** [task_service.py docs](./task_service_docs.md)

### `avg_execution_time_seconds`
- **Occurrences:** 1
- **Context:** `ELSE NULL END), 0) as avg_execution_time_seconds`
- **See:** [task_service.py docs](./task_service_docs.md)

### `await`
- **Occurrences:** 21
- **Context:** `tasks = await tasks_db.execute_query(query, params, fetch=True)`
- **See:** [task_service.py docs](./task_service_docs.md)


## B

### `been`
- **Occurrences:** 1
- **Context:** `return {"message": f"Task '{task['name']}' has been deleted"}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `bool`
- **Occurrences:** 6
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)


## C

### `CASE`
- **Occurrences:** 8
- **Context:** `CASE frequency_unit`
- **See:** [task_service.py docs](./task_service_docs.md)

### `COALESCE`
- **Occurrences:** 4
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `COUNT`
- **Occurrences:** 7
- **Context:** `SELECT COUNT(*) as count`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Check`
- **Occurrences:** 1
- **Context:** `"""Check if a task with the given type already exists."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `"""Create a new task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `cannot`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{updates['task_type']}' already exists (Task: '{existing_task['name']}', ...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `case`
- **Occurrences:** 8
- **Context:** `CASE frequency_unit`
- **See:** [task_service.py docs](./task_service_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `"""Check if a task with the given type already exists."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `check_task_exists`
- **Occurrences:** 3
- **Context:** `async def check_task_exists(self, task_type: str) -> Optional[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `checking`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error checking task existence: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class TaskService:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `coalesce`
- **Occurrences:** 4
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `command`
- **Occurrences:** 11
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `count`
- **Occurrences:** 7
- **Context:** `SELECT COUNT(*) as count`
- **See:** [task_service.py docs](./task_service_docs.md)

### `count_params`
- **Occurrences:** 3
- **Context:** `count_params = (task_id,)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `count_query`
- **Occurrences:** 3
- **Context:** `count_query = """`
- **See:** [task_service.py docs](./task_service_docs.md)

### `count_result`
- **Occurrences:** 3
- **Context:** `count_result = await tasks_db.execute_query(count_query, count_params, fetch=True, fetch_one=True)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `"""Create a new task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `create_task`
- **Occurrences:** 1
- **Context:** `async def create_task(`
- **See:** [task_service.py docs](./task_service_docs.md)

### `created_at`
- **Occurrences:** 4
- **Context:** `enabled, last_run, created_at`
- **See:** [task_service.py docs](./task_service_docs.md)

### `creating`
- **Occurrences:** 2
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `current_task`
- **Occurrences:** 2
- **Context:** `current_task = await self.get_task(task_id)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `current_time`
- **Occurrences:** 2
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [task_service.py docs](./task_service_docs.md)

### `cutoff_date`
- **Occurrences:** 2
- **Context:** `cutoff_date = (datetime.now() - timedelta(days=7)).isoformat()`
- **See:** [task_service.py docs](./task_service_docs.md)


## D

### `DELETE`
- **Occurrences:** 2
- **Context:** `"""Delete a task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `DESC`
- **Occurrences:** 2
- **Context:** `ORDER BY start_time DESC`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Delete`
- **Occurrences:** 2
- **Context:** `"""Delete a task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Dict`
- **Occurrences:** 12
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `datetime`
- **Occurrences:** 12
- **Context:** `from datetime import datetime, timedelta`
- **See:** [task_service.py docs](./task_service_docs.md)

### `days`
- **Occurrences:** 3
- **Context:** `WHEN 'days' THEN datetime(last_run, '+' || frequency || ' days') <= datetime('now', 'localtime')`
- **See:** [task_service.py docs](./task_service_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import tasks_db`
- **See:** [task_service.py docs](./task_service_docs.md)

### `def`
- **Occurrences:** 10
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `delete`
- **Occurrences:** 2
- **Context:** `"""Delete a task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `delete_task`
- **Occurrences:** 1
- **Context:** `async def delete_task(self, task_id: int) -> Dict[str, str]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `deleted`
- **Occurrences:** 1
- **Context:** `return {"message": f"Task '{task['name']}' has been deleted"}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `deleting`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error deleting task: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `desc`
- **Occurrences:** 2
- **Context:** `ORDER BY start_time DESC`
- **See:** [task_service.py docs](./task_service_docs.md)

### `description`
- **Occurrences:** 8
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `detail`
- **Occurrences:** 14
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching tasks: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `dict`
- **Occurrences:** 12
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `disable`
- **Occurrences:** 1
- **Context:** `"""Enable or disable a task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `disabled_tasks`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN enabled = 0 THEN 1 ELSE 0 END) as disabled_tasks,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `due`
- **Occurrences:** 1
- **Context:** `"""Get tasks that are due to run."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `duplicate`
- **Occurrences:** 2
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)


## E

### `END`
- **Occurrences:** 8
- **Context:** `END`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Enable`
- **Occurrences:** 3
- **Context:** `async def toggle_task(self, task_id: int, enable: bool) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Error`
- **Occurrences:** 10
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching tasks: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Exception`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `edit`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `enable`
- **Occurrences:** 3
- **Context:** `async def toggle_task(self, task_id: int, enable: bool) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `enabled`
- **Occurrences:** 20
- **Context:** `enabled, last_run, created_at`
- **See:** [task_service.py docs](./task_service_docs.md)

### `end`
- **Occurrences:** 8
- **Context:** `END`
- **See:** [task_service.py docs](./task_service_docs.md)

### `end_time`
- **Occurrences:** 4
- **Context:** `SELECT id, task_id, start_time, end_time, status, error_message, output`
- **See:** [task_service.py docs](./task_service_docs.md)

### `error`
- **Occurrences:** 10
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching tasks: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `error_message`
- **Occurrences:** 2
- **Context:** `SELECT id, task_id, start_time, end_time, status, error_message, output`
- **See:** [task_service.py docs](./task_service_docs.md)

### `except`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `exception`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `exec_query`
- **Occurrences:** 2
- **Context:** `exec_query = """`
- **See:** [task_service.py docs](./task_service_docs.md)

### `exec_stats`
- **Occurrences:** 2
- **Context:** `exec_stats = await tasks_db.execute_query(exec_query, (cutoff_date,), fetch=True, fetch_one=True)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `execute_query`
- **Occurrences:** 12
- **Context:** `tasks = await tasks_db.execute_query(query, params, fetch=True)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `execution`
- **Occurrences:** 5
- **Context:** `for execution in executions:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `executions`
- **Occurrences:** 6
- **Context:** `"""Get paginated task executions."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `existence`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error checking task existence: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `existing`
- **Occurrences:** 2
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `existing_task`
- **Occurrences:** 9
- **Context:** `existing_task = await self.check_task_exists(task_type)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `exists`
- **Occurrences:** 3
- **Context:** `"""Check if a task with the given type already exists."""`
- **See:** [task_service.py docs](./task_service_docs.md)


## F

### `failed`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0) as failed_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `failed_executions`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0) as failed_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import HTTPException`
- **See:** [task_service.py docs](./task_service_docs.md)

### `fetch`
- **Occurrences:** 8
- **Context:** `tasks = await tasks_db.execute_query(query, params, fetch=True)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `fetch_one`
- **Occurrences:** 5
- **Context:** `task = await tasks_db.execute_query(query, (task_id,), fetch=True, fetch_one=True)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `fetching`
- **Occurrences:** 5
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching tasks: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `field`
- **Occurrences:** 4
- **Context:** `for field, value in updates.items():`
- **See:** [task_service.py docs](./task_service_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `"""Get all tasks with optional filtering."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Task not found")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `frequency`
- **Occurrences:** 12
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `frequency_unit`
- **Occurrences:** 9
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)


## G

### `Get`
- **Occurrences:** 11
- **Context:** `"""Get all tasks with optional filtering."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `get`
- **Occurrences:** 11
- **Context:** `"""Get all tasks with optional filtering."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `get_pending_tasks`
- **Occurrences:** 1
- **Context:** `async def get_pending_tasks(self) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `get_stats`
- **Occurrences:** 1
- **Context:** `async def get_stats(self) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `get_task`
- **Occurrences:** 8
- **Context:** `async def get_task(self, task_id: int) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `get_task_executions`
- **Occurrences:** 1
- **Context:** `async def get_task_executions(self, task_id: Optional[int] = None, page: int = 1, per_page: int = 10...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `get_tasks`
- **Occurrences:** 1
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `"""Check if a task with the given type already exists."""`
- **See:** [task_service.py docs](./task_service_docs.md)


## H

### `HTTPException`
- **Occurrences:** 25
- **Context:** `from fastapi import HTTPException`
- **See:** [task_service.py docs](./task_service_docs.md)

### `has`
- **Occurrences:** 1
- **Context:** `return {"message": f"Task '{task['name']}' has been deleted"}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `has_next`
- **Occurrences:** 3
- **Context:** `has_next = page < total_pages`
- **See:** [task_service.py docs](./task_service_docs.md)

### `has_prev`
- **Occurrences:** 3
- **Context:** `has_prev = page > 1`
- **See:** [task_service.py docs](./task_service_docs.md)

### `have`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{updates['task_type']}' already exists (Task: '{existing_task['name']}', ...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `hours`
- **Occurrences:** 2
- **Context:** `WHEN 'hours' THEN datetime(last_run, '+' || frequency || ' hours') <= datetime('now', 'localtime')`
- **See:** [task_service.py docs](./task_service_docs.md)

### `httpexception`
- **Occurrences:** 25
- **Context:** `from fastapi import HTTPException`
- **See:** [task_service.py docs](./task_service_docs.md)


## I

### `INSERT`
- **Occurrences:** 1
- **Context:** `INSERT INTO tasks`
- **See:** [task_service.py docs](./task_service_docs.md)

### `INTO`
- **Occurrences:** 1
- **Context:** `INSERT INTO tasks`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Invalid`
- **Occurrences:** 1
- **Context:** `status_code=400, detail=f"Invalid task type: '{task_type}'. Please select a valid task type from the...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `include_disabled`
- **Occurrences:** 2
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `INSERT INTO tasks`
- **See:** [task_service.py docs](./task_service_docs.md)

### `instead`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `async def get_task(self, task_id: int) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `INSERT INTO tasks`
- **See:** [task_service.py docs](./task_service_docs.md)

### `invalid`
- **Occurrences:** 1
- **Context:** `status_code=400, detail=f"Invalid task type: '{task_type}'. Please select a valid task type from the...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `isinstance`
- **Occurrences:** 10
- **Context:** `if isinstance(e, HTTPException):`
- **See:** [task_service.py docs](./task_service_docs.md)

### `isoformat`
- **Occurrences:** 2
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [task_service.py docs](./task_service_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `for field, value in updates.items():`
- **See:** [task_service.py docs](./task_service_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `julianday`
- **Occurrences:** 2
- **Context:** `THEN (julianday(end_time) - julianday(start_time)) * 86400.0`
- **See:** [task_service.py docs](./task_service_docs.md)


## L

### `LIMIT`
- **Occurrences:** 3
- **Context:** `LIMIT 1`
- **See:** [task_service.py docs](./task_service_docs.md)

### `List`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `last_run`
- **Occurrences:** 11
- **Context:** `enabled, last_run, created_at`
- **See:** [task_service.py docs](./task_service_docs.md)

### `limit`
- **Occurrences:** 3
- **Context:** `LIMIT 1`
- **See:** [task_service.py docs](./task_service_docs.md)

### `list`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `localtime`
- **Occurrences:** 4
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [task_service.py docs](./task_service_docs.md)


## M

### `managing`
- **Occurrences:** 1
- **Context:** `"""Service for managing scheduled tasks."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `message`
- **Occurrences:** 1
- **Context:** `return {"message": f"Task '{task['name']}' has been deleted"}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `minutes`
- **Occurrences:** 2
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.tasks_schemas import TASK_TYPES`
- **See:** [task_service.py docs](./task_service_docs.md)

### `models.tasks_schemas`
- **Occurrences:** 1
- **Context:** `from models.tasks_schemas import TASK_TYPES`
- **See:** [task_service.py docs](./task_service_docs.md)


## N

### `NOT`
- **Occurrences:** 5
- **Context:** `if not task:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `name`
- **Occurrences:** 15
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `never_run_tasks`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN last_run IS NULL THEN 1 ELSE 0 END) as never_run_tasks`
- **See:** [task_service.py docs](./task_service_docs.md)

### `new`
- **Occurrences:** 1
- **Context:** `"""Create a new task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `not`
- **Occurrences:** 5
- **Context:** `if not task:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `now`
- **Occurrences:** 6
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [task_service.py docs](./task_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 5
- **Context:** `offset = (page - 1) * per_page`
- **See:** [task_service.py docs](./task_service_docs.md)

### `ORDER`
- **Occurrences:** 5
- **Context:** `ORDER BY name`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Optional`
- **Occurrences:** 5
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `offset`
- **Occurrences:** 5
- **Context:** `offset = (page - 1) * per_page`
- **See:** [task_service.py docs](./task_service_docs.md)

### `optional`
- **Occurrences:** 5
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)

### `options`
- **Occurrences:** 1
- **Context:** `status_code=400, detail=f"Invalid task type: '{task_type}'. Please select a valid task type from the...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `order`
- **Occurrences:** 5
- **Context:** `ORDER BY name`
- **See:** [task_service.py docs](./task_service_docs.md)

### `output`
- **Occurrences:** 2
- **Context:** `SELECT id, task_id, start_time, end_time, status, error_message, output`
- **See:** [task_service.py docs](./task_service_docs.md)


## P

### `Please`
- **Occurrences:** 2
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `async def get_task_executions(self, task_id: Optional[int] = None, page: int = 1, per_page: int = 10...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `paginated`
- **Occurrences:** 1
- **Context:** `"""Get paginated task executions."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `params`
- **Occurrences:** 12
- **Context:** `params = ()`
- **See:** [task_service.py docs](./task_service_docs.md)

### `pending`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching pending tasks: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `per_page`
- **Occurrences:** 8
- **Context:** `async def get_task_executions(self, task_id: Optional[int] = None, page: int = 1, per_page: int = 10...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `please`
- **Occurrences:** 2
- **Context:** `detail=f"A task with type '{task_type}' already exists (Task: '{existing_task['name']}', ID: {existi...`
- **See:** [task_service.py docs](./task_service_docs.md)


## Q

### `query`
- **Occurrences:** 18
- **Context:** `query = """`
- **See:** [task_service.py docs](./task_service_docs.md)


## R

### `raise`
- **Occurrences:** 24
- **Context:** `raise e`
- **See:** [task_service.py docs](./task_service_docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `"""Get tasks that are due to run."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `running`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'running' THEN 1 ELSE 0 END), 0) as running_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `running_executions`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'running' THEN 1 ELSE 0 END), 0) as running_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 12
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `SET`
- **Occurrences:** 2
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `SUM`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Service`
- **Occurrences:** 1
- **Context:** `"""Service for managing scheduled tasks."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `scheduled`
- **Occurrences:** 1
- **Context:** `"""Service for managing scheduled tasks."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `seconds`
- **Occurrences:** 1
- **Context:** `ELSE datetime(last_run, '+' || frequency || ' seconds') <= datetime('now', 'localtime')`
- **See:** [task_service.py docs](./task_service_docs.md)

### `select`
- **Occurrences:** 12
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `self`
- **Occurrences:** 19
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `service`
- **Occurrences:** 1
- **Context:** `"""Service for managing scheduled tasks."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import tasks_db`
- **See:** [task_service.py docs](./task_service_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import tasks_db`
- **See:** [task_service.py docs](./task_service_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [task_service.py docs](./task_service_docs.md)

### `set_clauses`
- **Occurrences:** 4
- **Context:** `set_clauses = []`
- **See:** [task_service.py docs](./task_service_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `"""Get a specific task by ID."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `start_time`
- **Occurrences:** 6
- **Context:** `SELECT id, task_id, start_time, end_time, status, error_message, output`
- **See:** [task_service.py docs](./task_service_docs.md)

### `statistics`
- **Occurrences:** 2
- **Context:** `"""Get task statistics."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `status`
- **Occurrences:** 5
- **Context:** `SELECT id, task_id, start_time, end_time, status, error_message, output`
- **See:** [task_service.py docs](./task_service_docs.md)

### `status_code`
- **Occurrences:** 14
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching tasks: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `str`
- **Occurrences:** 27
- **Context:** `async def get_tasks(self, include_disabled: bool = False) -> List[Dict[str, Any]]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `successful_executions`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `sum`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `system`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{updates['task_type']}' already exists (Task: '{existing_task['name']}', ...`
- **See:** [task_service.py docs](./task_service_docs.md)


## T

### `TASK_TYPES`
- **Occurrences:** 5
- **Context:** `from models.tasks_schemas import TASK_TYPES`
- **See:** [task_service.py docs](./task_service_docs.md)

### `THEN`
- **Occurrences:** 10
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Task`
- **Occurrences:** 45
- **Context:** `for task in tasks:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `TaskService`
- **Occurrences:** 2
- **Context:** `class TaskService:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task`
- **Occurrences:** 45
- **Context:** `for task in tasks:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_executions`
- **Occurrences:** 5
- **Context:** `FROM task_executions`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_id`
- **Occurrences:** 26
- **Context:** `async def get_task(self, task_id: int) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_name`
- **Occurrences:** 2
- **Context:** `execution["task_name"] = task.get("name", "Unknown Task")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_query`
- **Occurrences:** 2
- **Context:** `task_query = """`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_service`
- **Occurrences:** 1
- **Context:** `task_service = TaskService()`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_stats`
- **Occurrences:** 2
- **Context:** `task_stats = await tasks_db.execute_query(task_query, fetch=True, fetch_one=True)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_type`
- **Occurrences:** 24
- **Context:** `SELECT id, name, description, command, task_type, frequency, frequency_unit,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `task_types`
- **Occurrences:** 5
- **Context:** `from models.tasks_schemas import TASK_TYPES`
- **See:** [task_service.py docs](./task_service_docs.md)

### `tasks`
- **Occurrences:** 22
- **Context:** `"""Service for managing scheduled tasks."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `tasks_db`
- **Occurrences:** 13
- **Context:** `from services.db_service import tasks_db`
- **See:** [task_service.py docs](./task_service_docs.md)

### `tasks_schemas`
- **Occurrences:** 1
- **Context:** `from models.tasks_schemas import TASK_TYPES`
- **See:** [task_service.py docs](./task_service_docs.md)

### `taskservice`
- **Occurrences:** 2
- **Context:** `class TaskService:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `"""Get tasks that are due to run."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `then`
- **Occurrences:** 10
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `timedelta`
- **Occurrences:** 2
- **Context:** `from datetime import datetime, timedelta`
- **See:** [task_service.py docs](./task_service_docs.md)

### `toggle_task`
- **Occurrences:** 1
- **Context:** `async def toggle_task(self, task_id: int, enable: bool) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `"total": total_items,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `total_executions`
- **Occurrences:** 1
- **Context:** `COUNT(*) as total_executions,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `total_items`
- **Occurrences:** 4
- **Context:** `total_items = count_result.get("count", 0) if count_result else 0`
- **See:** [task_service.py docs](./task_service_docs.md)

### `total_pages`
- **Occurrences:** 4
- **Context:** `total_pages = (total_items + per_page - 1) // per_page if total_items > 0 else 0`
- **See:** [task_service.py docs](./task_service_docs.md)

### `total_tasks`
- **Occurrences:** 1
- **Context:** `COUNT(*) as total_tasks,`
- **See:** [task_service.py docs](./task_service_docs.md)

### `try`
- **Occurrences:** 11
- **Context:** `try:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `await tasks_db.execute_query(update_query, tuple(params))`
- **See:** [task_service.py docs](./task_service_docs.md)

### `type`
- **Occurrences:** 5
- **Context:** `"""Check if a task with the given type already exists."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `types`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{updates['task_type']}' already exists (Task: '{existing_task['name']}', ...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [task_service.py docs](./task_service_docs.md)


## U

### `UPDATE`
- **Occurrences:** 3
- **Context:** `"""Update an existing task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Unknown`
- **Occurrences:** 2
- **Context:** `execution["task_name"] = task.get("name", "Unknown Task")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `Update`
- **Occurrences:** 3
- **Context:** `"""Update an existing task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `unknown`
- **Occurrences:** 2
- **Context:** `execution["task_name"] = task.get("name", "Unknown Task")`
- **See:** [task_service.py docs](./task_service_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `"""Update an existing task."""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `update_query`
- **Occurrences:** 2
- **Context:** `update_query = f"""`
- **See:** [task_service.py docs](./task_service_docs.md)

### `update_task`
- **Occurrences:** 1
- **Context:** `async def update_task(self, task_id: int, updates: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `updates`
- **Occurrences:** 9
- **Context:** `async def update_task(self, task_id: int, updates: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [task_service.py docs](./task_service_docs.md)

### `updating`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error updating task: {str(e)}")`
- **See:** [task_service.py docs](./task_service_docs.md)


## V

### `VALUES`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [task_service.py docs](./task_service_docs.md)

### `valid`
- **Occurrences:** 1
- **Context:** `status_code=400, detail=f"Invalid task type: '{task_type}'. Please select a valid task type from the...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `value`
- **Occurrences:** 4
- **Context:** `for field, value in updates.items():`
- **See:** [task_service.py docs](./task_service_docs.md)

### `values`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [task_service.py docs](./task_service_docs.md)


## W

### `WHEN`
- **Occurrences:** 10
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `WHERE`
- **Occurrences:** 10
- **Context:** `WHERE enabled = 1`
- **See:** [task_service.py docs](./task_service_docs.md)

### `when`
- **Occurrences:** 10
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `where`
- **Occurrences:** 10
- **Context:** `WHERE enabled = 1`
- **See:** [task_service.py docs](./task_service_docs.md)


## Y

### `You`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{updates['task_type']}' already exists (Task: '{existing_task['name']}', ...`
- **See:** [task_service.py docs](./task_service_docs.md)

### `you`
- **Occurrences:** 1
- **Context:** `detail=f"A task with type '{updates['task_type']}' already exists (Task: '{existing_task['name']}', ...`
- **See:** [task_service.py docs](./task_service_docs.md)

