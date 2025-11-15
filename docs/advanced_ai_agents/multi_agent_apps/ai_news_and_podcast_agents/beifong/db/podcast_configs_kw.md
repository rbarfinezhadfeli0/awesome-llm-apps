# podcast_configs.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/podcast_configs.py`

**Total Keywords:** 101


## A

### `Any`
- **Occurrences:** 4
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `active_only`
- **Occurrences:** 2
- **Context:** `def get_all_podcast_configs(db_path: str, active_only: bool = False) -> List[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `allowed_fields`
- **Occurrences:** 2
- **Context:** `allowed_fields = [`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `any`
- **Occurrences:** 4
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `append`
- **Occurrences:** 6
- **Context:** `configs.append(config)`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## B

### `bool`
- **Occurrences:** 8
- **Context:** `config["is_active"] = bool(config.get("is_active", 0))`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## C

### `close`
- **Occurrences:** 6
- **Context:** `conn.close()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `commit`
- **Occurrences:** 4
- **Context:** `conn.commit()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `config`
- **Occurrences:** 13
- **Context:** `config = dict(row)`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `config_id`
- **Occurrences:** 9
- **Context:** `def get_podcast_config(db_path: str, config_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `configs`
- **Occurrences:** 4
- **Context:** `configs = []`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `conn`
- **Occurrences:** 28
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `connect`
- **Occurrences:** 6
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `create_podcast_config`
- **Occurrences:** 1
- **Context:** `def create_podcast_config(`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `created_at`
- **Occurrences:** 4
- **Context:** `image_prompt, created_at, updated_at`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `creating`
- **Occurrences:** 1
- **Context:** `print(f"Error creating podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `cursor`
- **Occurrences:** 26
- **Context:** `cursor = conn.cursor()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## D

### `DELETE`
- **Occurrences:** 1
- **Context:** `cursor.execute("DELETE FROM podcast_configs WHERE id = ?", (config_id,))`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `Dict`
- **Occurrences:** 6
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `datetime`
- **Occurrences:** 5
- **Context:** `from datetime import datetime`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `db_path`
- **Occurrences:** 12
- **Context:** `def get_podcast_config(db_path: str, config_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `def`
- **Occurrences:** 6
- **Context:** `def get_podcast_config(db_path: str, config_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `cursor.execute("DELETE FROM podcast_configs WHERE id = ?", (config_id,))`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `delete_podcast_config`
- **Occurrences:** 1
- **Context:** `def delete_podcast_config(db_path: str, config_id: int) -> bool:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `deleting`
- **Occurrences:** 1
- **Context:** `print(f"Error deleting podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `description`
- **Occurrences:** 7
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `dict`
- **Occurrences:** 6
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## E

### `Error`
- **Occurrences:** 6
- **Context:** `print(f"Error fetching podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `Exception`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `error`
- **Occurrences:** 6
- **Context:** `print(f"Error fetching podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `except`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `exception`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `execute`
- **Occurrences:** 8
- **Context:** `cursor.execute(`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## F

### `fetchall`
- **Occurrences:** 1
- **Context:** `for row in cursor.fetchall():`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `fetching`
- **Occurrences:** 2
- **Context:** `print(f"Error fetching podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `fetchone`
- **Occurrences:** 2
- **Context:** `row = cursor.fetchone()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `field`
- **Occurrences:** 4
- **Context:** `for field, value in updates.items():`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `finally`
- **Occurrences:** 6
- **Context:** `finally:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## G

### `get`
- **Occurrences:** 2
- **Context:** `config["is_active"] = bool(config.get("is_active", 0))`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `get_all_podcast_configs`
- **Occurrences:** 1
- **Context:** `def get_all_podcast_configs(db_path: str, active_only: bool = False) -> List[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `get_podcast_config`
- **Occurrences:** 1
- **Context:** `def get_podcast_config(db_path: str, config_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## I

### `INSERT`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `INTO`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `image_prompt`
- **Occurrences:** 7
- **Context:** `image_prompt, created_at, updated_at`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `int`
- **Occurrences:** 7
- **Context:** `def get_podcast_config(db_path: str, config_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `is_active`
- **Occurrences:** 16
- **Context:** `is_active, tts_engine, language_code, podcast_script_prompt,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `isoformat`
- **Occurrences:** 3
- **Context:** `now = datetime.now().isoformat()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `for field, value in updates.items():`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## K

### `kokoro`
- **Occurrences:** 1
- **Context:** `tts_engine: str = "kokoro",`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## L

### `List`
- **Occurrences:** 2
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `language_code`
- **Occurrences:** 7
- **Context:** `is_active, tts_engine, language_code, podcast_script_prompt,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `lastrowid`
- **Occurrences:** 1
- **Context:** `return cursor.lastrowid`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `limit_articles`
- **Occurrences:** 7
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## N

### `name`
- **Occurrences:** 9
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `if not row:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `now`
- **Occurrences:** 8
- **Context:** `now = datetime.now().isoformat()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## O

### `ORDER`
- **Occurrences:** 2
- **Context:** `ORDER BY name`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `Optional`
- **Occurrences:** 6
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `optional`
- **Occurrences:** 6
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `order`
- **Occurrences:** 2
- **Context:** `ORDER BY name`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## P

### `params`
- **Occurrences:** 5
- **Context:** `params = []`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `podcast`
- **Occurrences:** 6
- **Context:** `print(f"Error fetching podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `podcast_configs`
- **Occurrences:** 8
- **Context:** `FROM podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `podcast_script_prompt`
- **Occurrences:** 7
- **Context:** `is_active, tts_engine, language_code, podcast_script_prompt,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `print`
- **Occurrences:** 6
- **Context:** `print(f"Error fetching podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `prompt`
- **Occurrences:** 7
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## Q

### `query`
- **Occurrences:** 6
- **Context:** `query = """`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## R

### `Row`
- **Occurrences:** 7
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `rollback`
- **Occurrences:** 4
- **Context:** `conn.rollback()`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `row`
- **Occurrences:** 7
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `row_factory`
- **Occurrences:** 2
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `rowcount`
- **Occurrences:** 2
- **Context:** `return cursor.rowcount > 0`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## S

### `SELECT`
- **Occurrences:** 4
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `SET`
- **Occurrences:** 2
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `select`
- **Occurrences:** 4
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `SET {", ".join(set_clauses)}`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `set_clauses`
- **Occurrences:** 4
- **Context:** `set_clauses = []`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `sqlite3`
- **Occurrences:** 9
- **Context:** `import sqlite3`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `str`
- **Occurrences:** 16
- **Context:** `def get_podcast_config(db_path: str, config_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## T

### `time_range_hours`
- **Occurrences:** 7
- **Context:** `SELECT id, name, description, prompt, time_range_hours, limit_articles,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `toggle_podcast_config`
- **Occurrences:** 1
- **Context:** `def toggle_podcast_config(db_path: str, config_id: int, is_active: bool) -> bool:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `toggling`
- **Occurrences:** 1
- **Context:** `print(f"Error toggling podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `try`
- **Occurrences:** 6
- **Context:** `try:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `tts_engine`
- **Occurrences:** 7
- **Context:** `is_active, tts_engine, language_code, podcast_script_prompt,`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `cursor.execute(query, tuple(params))`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Dict, Any, Optional`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## U

### `UPDATE`
- **Occurrences:** 2
- **Context:** `UPDATE podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `UPDATE podcast_configs`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `update_podcast_config`
- **Occurrences:** 1
- **Context:** `def update_podcast_config(db_path: str, config_id: int, updates: Dict[str, Any]) -> bool:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `updated_at`
- **Occurrences:** 6
- **Context:** `image_prompt, created_at, updated_at`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `updates`
- **Occurrences:** 3
- **Context:** `def update_podcast_config(db_path: str, config_id: int, updates: Dict[str, Any]) -> bool:`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `updating`
- **Occurrences:** 1
- **Context:** `print(f"Error updating podcast config: {e}")`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## V

### `VALUES`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `value`
- **Occurrences:** 4
- **Context:** `for field, value in updates.items():`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `values`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)


## W

### `WHERE`
- **Occurrences:** 6
- **Context:** `WHERE id = ?`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

### `where`
- **Occurrences:** 6
- **Context:** `WHERE id = ?`
- **See:** [podcast_configs.py docs](./podcast_configs_docs.md)

