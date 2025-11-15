# podcasts.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/podcasts.py`

**Total Keywords:** 85


## .

### `.connection`
- **Occurrences:** 0
- **See:** [podcasts.py docs](./podcasts_docs.md)


## A

### `Any`
- **Occurrences:** 3
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `any`
- **Occurrences:** 3
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `append`
- **Occurrences:** 7
- **Context:** `update_parts.append("tts_engine = ?")`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `audio_generated`
- **Occurrences:** 6
- **Context:** `audio_generated = 1 if audio_path else 0`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `audio_path`
- **Occurrences:** 9
- **Context:** `audio_path: Optional[str],`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## B

### `banner_img_path`
- **Occurrences:** 4
- **Context:** `(title, date, content_json, audio_generated, audio_path, banner_img_path,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `banner_path`
- **Occurrences:** 4
- **Context:** `banner_path: Optional[str],`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `bool`
- **Occurrences:** 3
- **Context:** `def update_podcast_audio(podcasts_db_path: str, podcast_id: int, audio_path: str) -> bool:`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## C

### `connection`
- **Occurrences:** 1
- **Context:** `from .connection import execute_query`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `podcast["content"] = json.loads(podcast["content_json"])`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `content_json`
- **Occurrences:** 4
- **Context:** `(title, date, content_json, audio_generated, audio_path, banner_img_path,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `created_at`
- **Occurrences:** 4
- **Context:** `tts_engine, language_code, sources_json, created_at)`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## D

### `DESC`
- **Occurrences:** 2
- **Context:** `ORDER BY date DESC, created_at DESC`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `Dict`
- **Occurrences:** 3
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `date`
- **Occurrences:** 4
- **Context:** `(title, date, content_json, audio_generated, audio_path, banner_img_path,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `datetime`
- **Occurrences:** 4
- **Context:** `from datetime import datetime`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `def`
- **Occurrences:** 6
- **Context:** `def store_podcast(`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `desc`
- **Occurrences:** 2
- **Context:** `ORDER BY date DESC, created_at DESC`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `dict`
- **Occurrences:** 3
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `dumps`
- **Occurrences:** 2
- **Context:** `podcast_json = json.dumps(podcast_data)`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## E

### `except`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `execute_query`
- **Occurrences:** 7
- **Context:** `from .connection import execute_query`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## F

### `fetch`
- **Occurrences:** 2
- **Context:** `podcast = execute_query(podcasts_db_path, query, (podcast_id,), fetch=True, fetch_one=True)`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `fetch_one`
- **Occurrences:** 1
- **Context:** `podcast = execute_query(podcasts_db_path, query, (podcast_id,), fetch=True, fetch_one=True)`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## G

### `get`
- **Occurrences:** 5
- **Context:** `sources_json = json.dumps(podcast_data.get("sources", []))`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `get_podcast`
- **Occurrences:** 1
- **Context:** `def get_podcast(podcasts_db_path: str, podcast_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `get_recent_podcasts`
- **Occurrences:** 1
- **Context:** `def get_recent_podcasts(podcasts_db_path: str, limit: int = 10) -> list:`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## I

### `INSERT`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `INTO`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `int`
- **Occurrences:** 6
- **Context:** `) -> int:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `isoformat`
- **Occurrences:** 1
- **Context:** `datetime.now().isoformat(),`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## J

### `JSONDecodeError`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `join`
- **Occurrences:** 1
- **Context:** `SET {", ".join(update_parts)}`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `json`
- **Occurrences:** 9
- **Context:** `import json`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `jsondecodeerror`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## K

### `kokoro`
- **Occurrences:** 1
- **Context:** `tts_engine: str = "kokoro",`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## L

### `LIMIT`
- **Occurrences:** 3
- **Context:** `def get_recent_podcasts(podcasts_db_path: str, limit: int = 10) -> list:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `language_code`
- **Occurrences:** 9
- **Context:** `language_code: str = "en",`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `limit`
- **Occurrences:** 3
- **Context:** `def get_recent_podcasts(podcasts_db_path: str, limit: int = 10) -> list:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `def get_recent_podcasts(podcasts_db_path: str, limit: int = 10) -> list:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `loads`
- **Occurrences:** 3
- **Context:** `podcast["content"] = json.loads(podcast["content_json"])`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## N

### `not`
- **Occurrences:** 4
- **Context:** `if tts_engine is not None:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `now`
- **Occurrences:** 2
- **Context:** `today = datetime.now().strftime("%Y-%m-%d")`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## O

### `ORDER`
- **Occurrences:** 1
- **Context:** `ORDER BY date DESC, created_at DESC`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `Optional`
- **Occurrences:** 7
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `optional`
- **Occurrences:** 7
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `ORDER BY date DESC, created_at DESC`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## P

### `Podcast`
- **Occurrences:** 17
- **Context:** `podcast_data.get("title", f"Podcast {today}"),`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `params`
- **Occurrences:** 8
- **Context:** `params = (`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `podcast`
- **Occurrences:** 17
- **Context:** `podcast_data.get("title", f"Podcast {today}"),`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `podcast_data`
- **Occurrences:** 4
- **Context:** `podcast_data: Dict[str, Any],`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `podcast_id`
- **Occurrences:** 8
- **Context:** `def get_podcast(podcasts_db_path: str, podcast_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `podcast_json`
- **Occurrences:** 2
- **Context:** `podcast_json = json.dumps(podcast_data)`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `podcasts`
- **Occurrences:** 9
- **Context:** `INSERT INTO podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `podcasts_db_path`
- **Occurrences:** 12
- **Context:** `podcasts_db_path: str,`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## Q

### `query`
- **Occurrences:** 12
- **Context:** `query = """`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## R

### `rows_affected`
- **Occurrences:** 6
- **Context:** `rows_affected = execute_query(podcasts_db_path, query, (audio_path, podcast_id))`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## S

### `SELECT`
- **Occurrences:** 2
- **Context:** `SELECT id, title, date, content_json, audio_generated, audio_path, banner_img_path,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `SET`
- **Occurrences:** 3
- **Context:** `SET audio_path = ?, audio_generated = 1`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `select`
- **Occurrences:** 2
- **Context:** `SELECT id, title, date, content_json, audio_generated, audio_path, banner_img_path,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `set`
- **Occurrences:** 3
- **Context:** `SET audio_path = ?, audio_generated = 1`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `sources`
- **Occurrences:** 5
- **Context:** `sources_json = json.dumps(podcast_data.get("sources", []))`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `sources_json`
- **Occurrences:** 13
- **Context:** `sources_json = json.dumps(podcast_data.get("sources", []))`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `store_podcast`
- **Occurrences:** 1
- **Context:** `def store_podcast(`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `str`
- **Occurrences:** 17
- **Context:** `podcasts_db_path: str,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `strftime`
- **Occurrences:** 1
- **Context:** `today = datetime.now().strftime("%Y-%m-%d")`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## T

### `title`
- **Occurrences:** 4
- **Context:** `(title, date, content_json, audio_generated, audio_path, banner_img_path,`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `today`
- **Occurrences:** 3
- **Context:** `today = datetime.now().strftime("%Y-%m-%d")`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `try`
- **Occurrences:** 3
- **Context:** `try:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `tts_engine`
- **Occurrences:** 9
- **Context:** `tts_engine: str = "kokoro",`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `rows_affected = execute_query(podcasts_db_path, query, tuple(params))`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Dict, Any, Optional`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## U

### `UPDATE`
- **Occurrences:** 3
- **Context:** `UPDATE podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `UPDATE podcasts`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `update_parts`
- **Occurrences:** 6
- **Context:** `update_parts = []`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `update_podcast_audio`
- **Occurrences:** 1
- **Context:** `def update_podcast_audio(podcasts_db_path: str, podcast_id: int, audio_path: str) -> bool:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `update_podcast_banner`
- **Occurrences:** 1
- **Context:** `def update_podcast_banner(podcasts_db_path: str, podcast_id: int, banner_path: str) -> bool:`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `update_podcast_metadata`
- **Occurrences:** 1
- **Context:** `def update_podcast_metadata(`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## V

### `VALUES`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `values`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [podcasts.py docs](./podcasts_docs.md)


## W

### `WHERE`
- **Occurrences:** 4
- **Context:** `WHERE id = ?`
- **See:** [podcasts.py docs](./podcasts_docs.md)

### `where`
- **Occurrences:** 4
- **Context:** `WHERE id = ?`
- **See:** [podcasts.py docs](./podcasts_docs.md)

