# tasks.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/tasks.py`

**Total Keywords:** 138


## .

### `.connection`
- **Occurrences:** 0
- **See:** [tasks.py docs](./tasks_docs.md)


## A

### `AVG`
- **Occurrences:** 1
- **Context:** `COALESCE(AVG(CASE WHEN end_time IS NOT NULL`
- **See:** [tasks.py docs](./tasks_docs.md)

### `active_tasks`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `allowed_fields`
- **Occurrences:** 2
- **Context:** `allowed_fields = [`
- **See:** [tasks.py docs](./tasks_docs.md)

### `append`
- **Occurrences:** 3
- **Context:** `set_clauses.append(f"{field} = ?")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `avg`
- **Occurrences:** 1
- **Context:** `COALESCE(AVG(CASE WHEN end_time IS NOT NULL`
- **See:** [tasks.py docs](./tasks_docs.md)

### `avg_execution_time_seconds`
- **Occurrences:** 1
- **Context:** `ELSE NULL END), 0) as avg_execution_time_seconds`
- **See:** [tasks.py docs](./tasks_docs.md)


## C

### `CASE`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `COALESCE`
- **Occurrences:** 4
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `COUNT`
- **Occurrences:** 2
- **Context:** `COUNT(*) as total_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `case`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `checking`
- **Occurrences:** 1
- **Context:** `print(f"Database error checking running status for task {task_id}: {e}")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `coalesce`
- **Occurrences:** 4
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `command`
- **Occurrences:** 8
- **Context:** `command,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `commit`
- **Occurrences:** 1
- **Context:** `conn.commit()`
- **See:** [tasks.py docs](./tasks_docs.md)

### `conn`
- **Occurrences:** 3
- **Context:** `with db_connection(tasks_db_path) as conn:`
- **See:** [tasks.py docs](./tasks_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `from .connection import execute_query, db_connection`
- **See:** [tasks.py docs](./tasks_docs.md)

### `count`
- **Occurrences:** 2
- **Context:** `COUNT(*) as total_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `create_task`
- **Occurrences:** 1
- **Context:** `def create_task(`
- **See:** [tasks.py docs](./tasks_docs.md)

### `create_task_execution`
- **Occurrences:** 2
- **Context:** `def create_task_execution(tasks_db_path, task_id, status, error_message=None, output=None):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `created_at`
- **Occurrences:** 4
- **Context:** `(name, description, command, frequency, frequency_unit, enabled, created_at)`
- **See:** [tasks.py docs](./tasks_docs.md)

### `cursor`
- **Occurrences:** 4
- **Context:** `cursor = conn.cursor()`
- **See:** [tasks.py docs](./tasks_docs.md)

### `cutoff_date`
- **Occurrences:** 2
- **Context:** `cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()`
- **See:** [tasks.py docs](./tasks_docs.md)


## D

### `DELETE`
- **Occurrences:** 1
- **Context:** `DELETE FROM tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `DESC`
- **Occurrences:** 2
- **Context:** `ORDER BY start_time DESC`
- **See:** [tasks.py docs](./tasks_docs.md)

### `Database`
- **Occurrences:** 2
- **Context:** `print(f"Database error checking running status for task {task_id}: {e}")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `database`
- **Occurrences:** 2
- **Context:** `print(f"Database error checking running status for task {task_id}: {e}")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `datetime`
- **Occurrences:** 15
- **Context:** `from datetime import datetime, timedelta`
- **See:** [tasks.py docs](./tasks_docs.md)

### `days`
- **Occurrences:** 5
- **Context:** `def get_execution_stats(tasks_db_path, days=7):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `db_connection`
- **Occurrences:** 2
- **Context:** `from .connection import execute_query, db_connection`
- **See:** [tasks.py docs](./tasks_docs.md)

### `def`
- **Occurrences:** 16
- **Context:** `def create_task(`
- **See:** [tasks.py docs](./tasks_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `DELETE FROM tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `delete_task`
- **Occurrences:** 1
- **Context:** `def delete_task(tasks_db_path, task_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `desc`
- **Occurrences:** 2
- **Context:** `ORDER BY start_time DESC`
- **See:** [tasks.py docs](./tasks_docs.md)

### `description`
- **Occurrences:** 8
- **Context:** `description=None,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `disabled_tasks`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN enabled = 0 THEN 1 ELSE 0 END) as disabled_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)


## E

### `END`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `Exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [tasks.py docs](./tasks_docs.md)

### `enabled`
- **Occurrences:** 15
- **Context:** `enabled=True,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `end`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `end_time`
- **Occurrences:** 8
- **Context:** `end_time = datetime.now().isoformat()`
- **See:** [tasks.py docs](./tasks_docs.md)

### `entry`
- **Occurrences:** 1
- **Context:** `return result is not None  # True if a running entry exists`
- **See:** [tasks.py docs](./tasks_docs.md)

### `error`
- **Occurrences:** 2
- **Context:** `print(f"Database error checking running status for task {task_id}: {e}")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `error_message`
- **Occurrences:** 9
- **Context:** `def create_task_execution(tasks_db_path, task_id, status, error_message=None, output=None):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `except`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [tasks.py docs](./tasks_docs.md)

### `exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [tasks.py docs](./tasks_docs.md)

### `execute`
- **Occurrences:** 1
- **Context:** `cursor.execute(query, params)`
- **See:** [tasks.py docs](./tasks_docs.md)

### `execute_query`
- **Occurrences:** 18
- **Context:** `from .connection import execute_query, db_connection`
- **See:** [tasks.py docs](./tasks_docs.md)

### `execution_id`
- **Occurrences:** 4
- **Context:** `def update_task_execution(tasks_db_path, execution_id, status, error_message=None, output=None):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `exists`
- **Occurrences:** 1
- **Context:** `return result is not None  # True if a running entry exists`
- **See:** [tasks.py docs](./tasks_docs.md)


## F

### `failed`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0) as failed_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `failed_executions`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0) as failed_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `fetch`
- **Occurrences:** 9
- **Context:** `result = execute_query(tasks_db_path, query, (task_id,), fetch=True, fetch_one=True)`
- **See:** [tasks.py docs](./tasks_docs.md)

### `fetch_one`
- **Occurrences:** 5
- **Context:** `result = execute_query(tasks_db_path, query, (task_id,), fetch=True, fetch_one=True)`
- **See:** [tasks.py docs](./tasks_docs.md)

### `field`
- **Occurrences:** 4
- **Context:** `for field, value in updates.items():`
- **See:** [tasks.py docs](./tasks_docs.md)

### `frequency`
- **Occurrences:** 12
- **Context:** `frequency,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `frequency_unit`
- **Occurrences:** 9
- **Context:** `frequency_unit,`
- **See:** [tasks.py docs](./tasks_docs.md)


## G

### `get_all_tasks`
- **Occurrences:** 1
- **Context:** `def get_all_tasks(tasks_db_path, include_disabled=False):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `get_execution_stats`
- **Occurrences:** 1
- **Context:** `def get_execution_stats(tasks_db_path, days=7):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `get_pending_tasks`
- **Occurrences:** 1
- **Context:** `def get_pending_tasks(tasks_db_path):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `get_recent_task_executions`
- **Occurrences:** 1
- **Context:** `def get_recent_task_executions(tasks_db_path, task_id=None, limit=10):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `get_task`
- **Occurrences:** 1
- **Context:** `def get_task(tasks_db_path, task_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `get_task_execution`
- **Occurrences:** 1
- **Context:** `def get_task_execution(tasks_db_path, execution_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `get_task_stats`
- **Occurrences:** 1
- **Context:** `def get_task_stats(tasks_db_path):`
- **See:** [tasks.py docs](./tasks_docs.md)


## H

### `hours`
- **Occurrences:** 2
- **Context:** `WHEN 'hours' THEN datetime(last_run, '+' || frequency || ' hours') <= datetime('now', 'localtime')`
- **See:** [tasks.py docs](./tasks_docs.md)


## I

### `INSERT`
- **Occurrences:** 2
- **Context:** `INSERT INTO tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `INTO`
- **Occurrences:** 2
- **Context:** `INSERT INTO tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `include_disabled`
- **Occurrences:** 2
- **Context:** `def get_all_tasks(tasks_db_path, include_disabled=False):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `insert`
- **Occurrences:** 2
- **Context:** `INSERT INTO tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `inserted`
- **Occurrences:** 1
- **Context:** `return cursor.lastrowid  # Return the ID of the inserted row`
- **See:** [tasks.py docs](./tasks_docs.md)

### `into`
- **Occurrences:** 2
- **Context:** `INSERT INTO tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `is_task_running`
- **Occurrences:** 1
- **Context:** `def is_task_running(tasks_db_path, task_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `isoformat`
- **Occurrences:** 4
- **Context:** `datetime.now().isoformat(),`
- **See:** [tasks.py docs](./tasks_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `for field, value in updates.items():`
- **See:** [tasks.py docs](./tasks_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [tasks.py docs](./tasks_docs.md)

### `julianday`
- **Occurrences:** 2
- **Context:** `THEN (julianday(end_time) - julianday(start_time)) * 86400.0`
- **See:** [tasks.py docs](./tasks_docs.md)


## L

### `LIMIT`
- **Occurrences:** 6
- **Context:** `LIMIT 1`
- **See:** [tasks.py docs](./tasks_docs.md)

### `last_run`
- **Occurrences:** 12
- **Context:** `SELECT id, name, description, command, frequency, frequency_unit, enabled, last_run, created_at`
- **See:** [tasks.py docs](./tasks_docs.md)

### `lastrowid`
- **Occurrences:** 1
- **Context:** `return cursor.lastrowid  # Return the ID of the inserted row`
- **See:** [tasks.py docs](./tasks_docs.md)

### `limit`
- **Occurrences:** 6
- **Context:** `LIMIT 1`
- **See:** [tasks.py docs](./tasks_docs.md)

### `localtime`
- **Occurrences:** 4
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [tasks.py docs](./tasks_docs.md)


## M

### `mark_task_disabled`
- **Occurrences:** 1
- **Context:** `def mark_task_disabled(tasks_db_path, task_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `mark_task_enabled`
- **Occurrences:** 1
- **Context:** `def mark_task_enabled(tasks_db_path, task_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `minutes`
- **Occurrences:** 2
- **Context:** `WHEN 'minutes' THEN datetime(last_run, '+' || frequency || ' minutes') <= datetime('now', 'localtime...`
- **See:** [tasks.py docs](./tasks_docs.md)


## N

### `NOT`
- **Occurrences:** 3
- **Context:** `return result is not None  # True if a running entry exists`
- **See:** [tasks.py docs](./tasks_docs.md)

### `name`
- **Occurrences:** 10
- **Context:** `name,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `never_run_tasks`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN last_run IS NULL THEN 1 ELSE 0 END) as never_run_tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `return result is not None  # True if a running entry exists`
- **See:** [tasks.py docs](./tasks_docs.md)

### `now`
- **Occurrences:** 9
- **Context:** `datetime.now().isoformat(),`
- **See:** [tasks.py docs](./tasks_docs.md)


## O

### `ORDER`
- **Occurrences:** 5
- **Context:** `ORDER BY name`
- **See:** [tasks.py docs](./tasks_docs.md)

### `order`
- **Occurrences:** 5
- **Context:** `ORDER BY name`
- **See:** [tasks.py docs](./tasks_docs.md)

### `output`
- **Occurrences:** 9
- **Context:** `def create_task_execution(tasks_db_path, task_id, status, error_message=None, output=None):`
- **See:** [tasks.py docs](./tasks_docs.md)


## P

### `params`
- **Occurrences:** 14
- **Context:** `params = (`
- **See:** [tasks.py docs](./tasks_docs.md)

### `print`
- **Occurrences:** 2
- **Context:** `print(f"Database error checking running status for task {task_id}: {e}")`
- **See:** [tasks.py docs](./tasks_docs.md)


## Q

### `query`
- **Occurrences:** 36
- **Context:** `query = """`
- **See:** [tasks.py docs](./tasks_docs.md)


## R

### `result`
- **Occurrences:** 2
- **Context:** `result = execute_query(tasks_db_path, query, (task_id,), fetch=True, fetch_one=True)`
- **See:** [tasks.py docs](./tasks_docs.md)

### `row`
- **Occurrences:** 1
- **Context:** `return cursor.lastrowid  # Return the ID of the inserted row`
- **See:** [tasks.py docs](./tasks_docs.md)

### `running`
- **Occurrences:** 4
- **Context:** `WHERE task_id = ? AND status = 'running'`
- **See:** [tasks.py docs](./tasks_docs.md)

### `running_executions`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'running' THEN 1 ELSE 0 END), 0) as running_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)


## S

### `SELECT`
- **Occurrences:** 10
- **Context:** `SELECT 1`
- **See:** [tasks.py docs](./tasks_docs.md)

### `SET`
- **Occurrences:** 5
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [tasks.py docs](./tasks_docs.md)

### `SUM`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `seconds`
- **Occurrences:** 1
- **Context:** `ELSE datetime(last_run, '+' || frequency || ' seconds') <= datetime('now', 'localtime')`
- **See:** [tasks.py docs](./tasks_docs.md)

### `select`
- **Occurrences:** 10
- **Context:** `SELECT 1`
- **See:** [tasks.py docs](./tasks_docs.md)

### `set`
- **Occurrences:** 5
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [tasks.py docs](./tasks_docs.md)

### `set_clauses`
- **Occurrences:** 4
- **Context:** `set_clauses = []`
- **See:** [tasks.py docs](./tasks_docs.md)

### `start_time`
- **Occurrences:** 10
- **Context:** `start_time = datetime.now().isoformat()`
- **See:** [tasks.py docs](./tasks_docs.md)

### `status`
- **Occurrences:** 14
- **Context:** `WHERE task_id = ? AND status = 'running'`
- **See:** [tasks.py docs](./tasks_docs.md)

### `strftime`
- **Occurrences:** 1
- **Context:** `timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `successful_executions`
- **Occurrences:** 1
- **Context:** `COALESCE(SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END), 0) as successful_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `sum`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)


## T

### `THEN`
- **Occurrences:** 10
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `task`
- **Occurrences:** 1
- **Context:** `print(f"Database error checking running status for task {task_id}: {e}")`
- **See:** [tasks.py docs](./tasks_docs.md)

### `task_executions`
- **Occurrences:** 7
- **Context:** `FROM task_executions`
- **See:** [tasks.py docs](./tasks_docs.md)

### `task_id`
- **Occurrences:** 26
- **Context:** `def is_task_running(tasks_db_path, task_id):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `tasks`
- **Occurrences:** 13
- **Context:** `INSERT INTO tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `tasks_db_path`
- **Occurrences:** 34
- **Context:** `tasks_db_path,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `then`
- **Occurrences:** 10
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `timedelta`
- **Occurrences:** 2
- **Context:** `from datetime import datetime, timedelta`
- **See:** [tasks.py docs](./tasks_docs.md)

### `timestamp`
- **Occurrences:** 4
- **Context:** `def update_task_last_run(tasks_db_path, task_id, timestamp=None):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `total_executions`
- **Occurrences:** 1
- **Context:** `COUNT(*) as total_executions,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `total_tasks`
- **Occurrences:** 1
- **Context:** `COUNT(*) as total_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `try`
- **Occurrences:** 2
- **Context:** `try:`
- **See:** [tasks.py docs](./tasks_docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `return execute_query(tasks_db_path, query, tuple(params))`
- **See:** [tasks.py docs](./tasks_docs.md)


## U

### `UPDATE`
- **Occurrences:** 5
- **Context:** `UPDATE tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `update`
- **Occurrences:** 5
- **Context:** `UPDATE tasks`
- **See:** [tasks.py docs](./tasks_docs.md)

### `update_task`
- **Occurrences:** 1
- **Context:** `def update_task(tasks_db_path, task_id, updates):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `update_task_execution`
- **Occurrences:** 1
- **Context:** `def update_task_execution(tasks_db_path, execution_id, status, error_message=None, output=None):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `update_task_last_run`
- **Occurrences:** 1
- **Context:** `def update_task_last_run(tasks_db_path, task_id, timestamp=None):`
- **See:** [tasks.py docs](./tasks_docs.md)

### `updates`
- **Occurrences:** 2
- **Context:** `def update_task(tasks_db_path, task_id, updates):`
- **See:** [tasks.py docs](./tasks_docs.md)


## V

### `VALUES`
- **Occurrences:** 2
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?)`
- **See:** [tasks.py docs](./tasks_docs.md)

### `value`
- **Occurrences:** 4
- **Context:** `for field, value in updates.items():`
- **See:** [tasks.py docs](./tasks_docs.md)

### `values`
- **Occurrences:** 2
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?)`
- **See:** [tasks.py docs](./tasks_docs.md)


## W

### `WHEN`
- **Occurrences:** 10
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `WHERE`
- **Occurrences:** 13
- **Context:** `WHERE task_id = ? AND status = 'running'`
- **See:** [tasks.py docs](./tasks_docs.md)

### `when`
- **Occurrences:** 10
- **Context:** `SUM(CASE WHEN enabled = 1 THEN 1 ELSE 0 END) as active_tasks,`
- **See:** [tasks.py docs](./tasks_docs.md)

### `where`
- **Occurrences:** 13
- **Context:** `WHERE task_id = ? AND status = 'running'`
- **See:** [tasks.py docs](./tasks_docs.md)

