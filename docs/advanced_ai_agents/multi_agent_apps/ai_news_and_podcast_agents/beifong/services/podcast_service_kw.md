# podcast_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/podcast_service.py`

**Total Keywords:** 243


## A

### `Any`
- **Occurrences:** 12
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `actually`
- **Occurrences:** 1
- **Context:** `"""Get a specific podcast by string identifier (which is actually the ID)."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `adapted`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `added`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `any`
- **Occurrences:** 12
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `append`
- **Occurrences:** 33
- **Context:** `where_conditions.append("(title LIKE ?)")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `async`
- **Occurrences:** 13
- **Context:** `async def get_podcasts(`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `audio`
- **Occurrences:** 5
- **Context:** `AUDIO_DIR = "podcasts/audio"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `audio_dir`
- **Occurrences:** 4
- **Context:** `AUDIO_DIR = "podcasts/audio"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `audio_generated`
- **Occurrences:** 13
- **Context:** `SELECT id, title, date, audio_generated, audio_path, banner_img_path,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `audio_path`
- **Occurrences:** 13
- **Context:** `SELECT id, title, date, audio_generated, audio_path, banner_img_path,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `available`
- **Occurrences:** 3
- **Context:** `"""Get the URL for the podcast audio file if available."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `await`
- **Occurrences:** 21
- **Context:** `total_result = await podcasts_db.execute_query(count_query, tuple(params[:-2] if params else ()), fe...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## B

### `banner`
- **Occurrences:** 2
- **Context:** `"""Upload a banner image for a podcast."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `banner_`
- **Occurrences:** 1
- **Context:** `filename = f"banner_{podcast_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `banner_images`
- **Occurrences:** 6
- **Context:** `language_code, tts_engine, created_at, banner_images`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `banner_img`
- **Occurrences:** 4
- **Context:** `podcast["banner_img"] = podcast.get("banner_img_path")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `banner_img_path`
- **Occurrences:** 14
- **Context:** `SELECT id, title, date, audio_generated, audio_path, banner_img_path,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `bool`
- **Occurrences:** 5
- **Context:** `has_audio: bool = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## C

### `COUNT`
- **Occurrences:** 3
- **Context:** `count_query = "SELECT COUNT(*) as count FROM podcasts"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `"""Create a new podcast in the database."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `ceil`
- **Occurrences:** 1
- **Context:** `total_pages = math.ceil(total_items / per_page) if total_items > 0 else 0`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class PodcastService:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `content`
- **Occurrences:** 13
- **Context:** `"""Get a specific podcast by ID without content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `content_json`
- **Occurrences:** 7
- **Context:** `SELECT content_json FROM podcasts WHERE id = ?`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `contents`
- **Occurrences:** 4
- **Context:** `contents = await file.read()`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `count`
- **Occurrences:** 3
- **Context:** `count_query = "SELECT COUNT(*) as count FROM podcasts"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `count_query`
- **Occurrences:** 3
- **Context:** `count_query = "SELECT COUNT(*) as count FROM podcasts"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `"""Create a new podcast in the database."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `create_podcast`
- **Occurrences:** 1
- **Context:** `async def create_podcast(`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `created_at`
- **Occurrences:** 4
- **Context:** `language_code, tts_engine, created_at`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `creating`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error creating podcast: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `current_time`
- **Occurrences:** 2
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## D

### `DELETE`
- **Occurrences:** 2
- **Context:** `"""Delete a podcast from the database."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `DESC`
- **Occurrences:** 2
- **Context:** `query += " ORDER BY date DESC, created_at DESC"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `DISTINCT`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT language_code FROM podcasts WHERE language_code IS NOT NULL`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Delete`
- **Occurrences:** 2
- **Context:** `"""Delete a podcast from the database."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Dict`
- **Occurrences:** 13
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `daily`
- **Occurrences:** 1
- **Context:** `return ["daily", "weekly", "tech", "news"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `database`
- **Occurrences:** 3
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `date`
- **Occurrences:** 11
- **Context:** `SELECT id, title, date, audio_generated, audio_path, banner_img_path,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `date_from`
- **Occurrences:** 3
- **Context:** `date_from: str = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `date_to`
- **Occurrences:** 3
- **Context:** `date_to: str = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `datetime`
- **Occurrences:** 5
- **Context:** `from datetime import datetime`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import podcasts_db`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `def`
- **Occurrences:** 14
- **Context:** `def __init__(self):`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `default_engines`
- **Occurrences:** 2
- **Context:** `default_engines = ["elevenlabs", "openai", "kokoro"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `delete`
- **Occurrences:** 2
- **Context:** `"""Delete a podcast from the database."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `delete_assets`
- **Occurrences:** 2
- **Context:** `async def delete_podcast(self, podcast_id: int, delete_assets: bool = False) -> bool:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `delete_podcast`
- **Occurrences:** 1
- **Context:** `async def delete_podcast(self, podcast_id: int, delete_assets: bool = False) -> bool:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `deleting`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error deleting podcast: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `desc`
- **Occurrences:** 2
- **Context:** `query += " ORDER BY date DESC, created_at DESC"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `detail`
- **Occurrences:** 15
- **Context:** `raise HTTPException(status_code=500, detail=f"Error loading podcasts: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `dict`
- **Occurrences:** 13
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `directories`
- **Occurrences:** 1
- **Context:** `"""Initialize the podcast service with directories."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `distinct`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT language_code FROM podcasts WHERE language_code IS NOT NULL`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `dumps`
- **Occurrences:** 4
- **Context:** `content_json = json.dumps(content)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## E

### `Error`
- **Occurrences:** 9
- **Context:** `raise HTTPException(status_code=500, detail=f"Error loading podcasts: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Exception`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `elevenlabs`
- **Occurrences:** 2
- **Context:** `default_engines = ["elevenlabs", "openai", "kokoro"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `engine`
- **Occurrences:** 3
- **Context:** `for engine in default_engines:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `engines`
- **Occurrences:** 1
- **Context:** `"""Get list of available TTS engines for filtering."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `error`
- **Occurrences:** 9
- **Context:** `raise HTTPException(status_code=500, detail=f"Error loading podcasts: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `except`
- **Occurrences:** 15
- **Context:** `except Exception as e:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `exception`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `execute_query`
- **Occurrences:** 10
- **Context:** `total_result = await podcasts_db.execute_query(count_query, tuple(params[:-2] if params else ()), fe...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `exist_ok`
- **Occurrences:** 2
- **Context:** `os.makedirs(AUDIO_DIR, exist_ok=True)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `existing`
- **Occurrences:** 9
- **Context:** `existing = await self.get_podcast(podcast_id)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `exists`
- **Occurrences:** 2
- **Context:** `if os.path.exists(audio_path):`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `ext`
- **Occurrences:** 4
- **Context:** `ext = os.path.splitext(file.filename)[1]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `extend`
- **Occurrences:** 1
- **Context:** `params.extend([per_page, offset])`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## F

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import HTTPException, UploadFile`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `fetch`
- **Occurrences:** 7
- **Context:** `total_result = await podcasts_db.execute_query(count_query, tuple(params[:-2] if params else ()), fe...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `fetch_one`
- **Occurrences:** 4
- **Context:** `total_result = await podcasts_db.execute_query(count_query, tuple(params[:-2] if params else ()), fe...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `field`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `fields`
- **Occurrences:** 12
- **Context:** `fields = []`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `file`
- **Occurrences:** 10
- **Context:** `"""Get the URL for the podcast audio file if available."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `file_path`
- **Occurrences:** 4
- **Context:** `file_path = os.path.join(AUDIO_DIR, filename)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `filename`
- **Occurrences:** 18
- **Context:** `filename = f"podcast_{podcast_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `filtering`
- **Occurrences:** 3
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `format`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail="Invalid podcast content format")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `formats`
- **Occurrences:** 1
- **Context:** `"""Get list of available podcast formats for filtering."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `found`
- **Occurrences:** 4
- **Context:** `raise HTTPException(status_code=404, detail="Podcast not found")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## G

### `Get`
- **Occurrences:** 24
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get`
- **Occurrences:** 24
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_language_codes`
- **Occurrences:** 1
- **Context:** `async def get_language_codes(self) -> List[str]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_podcast`
- **Occurrences:** 8
- **Context:** `async def get_podcast(self, podcast_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_podcast_audio_url`
- **Occurrences:** 1
- **Context:** `async def get_podcast_audio_url(self, podcast: Dict[str, Any]) -> Optional[str]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_podcast_by_identifier`
- **Occurrences:** 1
- **Context:** `async def get_podcast_by_identifier(self, identifier: str) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_podcast_content`
- **Occurrences:** 1
- **Context:** `async def get_podcast_content(self, podcast_id: int) -> Dict[str, Any]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_podcast_formats`
- **Occurrences:** 1
- **Context:** `async def get_podcast_formats(self) -> List[str]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_podcasts`
- **Occurrences:** 1
- **Context:** `async def get_podcasts(`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `get_tts_engines`
- **Occurrences:** 1
- **Context:** `async def get_tts_engines(self) -> List[str]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## H

### `HTTPException`
- **Occurrences:** 23
- **Context:** `from fastapi import HTTPException, UploadFile`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `has_audio`
- **Occurrences:** 3
- **Context:** `has_audio: bool = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `has_next`
- **Occurrences:** 3
- **Context:** `has_next = page < total_pages`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `has_prev`
- **Occurrences:** 3
- **Context:** `has_prev = page > 1`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `httpexception`
- **Occurrences:** 23
- **Context:** `from fastapi import HTTPException, UploadFile`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## I

### `INSERT`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `INTO`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Initialize`
- **Occurrences:** 1
- **Context:** `"""Initialize the podcast service with directories."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Invalid`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=404, detail="Invalid podcast identifier")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `identifier`
- **Occurrences:** 6
- **Context:** `podcast["identifier"] = str(podcast.get("id", ""))`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `image`
- **Occurrences:** 1
- **Context:** `"""Upload a banner image for a podcast."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `image_dir`
- **Occurrences:** 4
- **Context:** `IMAGE_DIR = "podcasts/images"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `images`
- **Occurrences:** 1
- **Context:** `IMAGE_DIR = "podcasts/images"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `img_path`
- **Occurrences:** 3
- **Context:** `img_path = os.path.join(IMAGE_DIR, existing["banner_img_path"])`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `initialize`
- **Occurrences:** 1
- **Context:** `"""Initialize the podcast service with directories."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `int`
- **Occurrences:** 9
- **Context:** `page: int = 1,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `INSERT INTO podcasts`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `invalid`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=404, detail="Invalid podcast identifier")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `isinstance`
- **Occurrences:** 9
- **Context:** `if isinstance(parsed_sources, list):`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `isoformat`
- **Occurrences:** 1
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `"items": podcasts,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## J

### `JSONDecodeError`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `join`
- **Occurrences:** 6
- **Context:** `where_clause = " WHERE " + " AND ".join(where_conditions)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `jpg`
- **Occurrences:** 1
- **Context:** `filename = f"{filename}.jpg"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `json`
- **Occurrences:** 11
- **Context:** `import json`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `jsondecodeerror`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## K

### `kokoro`
- **Occurrences:** 3
- **Context:** `default_engines = ["elevenlabs", "openai", "kokoro"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## L

### `LIKE`
- **Occurrences:** 1
- **Context:** `where_conditions.append("(title LIKE ?)")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `LIMIT`
- **Occurrences:** 1
- **Context:** `query += " LIMIT ? OFFSET ?"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `List`
- **Occurrences:** 9
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `language_code`
- **Occurrences:** 16
- **Context:** `language_code: str = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `language_codes`
- **Occurrences:** 4
- **Context:** `language_codes = [result["language_code"] for result in results if result["language_code"]]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `where_conditions.append("(title LIKE ?)")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `query += " LIMIT ? OFFSET ?"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `list`
- **Occurrences:** 9
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `loading`
- **Occurrences:** 4
- **Context:** `raise HTTPException(status_code=500, detail=f"Error loading podcasts: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `loads`
- **Occurrences:** 3
- **Context:** `parsed_sources = json.loads(sources_result["sources_json"])`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## M

### `makedirs`
- **Occurrences:** 2
- **Context:** `os.makedirs(AUDIO_DIR, exist_ok=True)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `managing`
- **Occurrences:** 1
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `math`
- **Occurrences:** 2
- **Context:** `import math`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `may`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `metadata`
- **Occurrences:** 1
- **Context:** `"""Update podcast metadata and content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `mp3`
- **Occurrences:** 1
- **Context:** `filename = f"{filename}.mp3"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## N

### `NOT`
- **Occurrences:** 15
- **Context:** `if has_audio is not None:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Note`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `need`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `new`
- **Occurrences:** 2
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `news`
- **Occurrences:** 1
- **Context:** `return ["daily", "weekly", "tech", "news"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `not`
- **Occurrences:** 15
- **Context:** `if has_audio is not None:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `note`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `now`
- **Occurrences:** 3
- **Context:** `current_time = datetime.now().isoformat()`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `ORDER`
- **Occurrences:** 1
- **Context:** `query += " ORDER BY date DESC, created_at DESC"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Optional`
- **Occurrences:** 5
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `open`
- **Occurrences:** 2
- **Context:** `with open(file_path, "wb") as f:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `openai`
- **Occurrences:** 2
- **Context:** `default_engines = ["elevenlabs", "openai", "kokoro"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `operations`
- **Occurrences:** 1
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `optional`
- **Occurrences:** 5
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `query += " ORDER BY date DESC, created_at DESC"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## P

### `Podcast`
- **Occurrences:** 53
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `PodcastService`
- **Occurrences:** 2
- **Context:** `class PodcastService:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `page: int = 1,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `paginated`
- **Occurrences:** 1
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `params`
- **Occurrences:** 25
- **Context:** `params = []`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `parsed_sources`
- **Occurrences:** 4
- **Context:** `parsed_sources = json.loads(sources_result["sources_json"])`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `path`
- **Occurrences:** 8
- **Context:** `audio_path = os.path.join(AUDIO_DIR, existing["audio_path"])`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `per_page`
- **Occurrences:** 6
- **Context:** `per_page: int = 10,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcast`
- **Occurrences:** 53
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcast_`
- **Occurrences:** 1
- **Context:** `filename = f"podcast_{podcast_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcast_data`
- **Occurrences:** 20
- **Context:** `async def update_podcast(self, podcast_id: int, podcast_data: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcast_id`
- **Occurrences:** 24
- **Context:** `async def get_podcast(self, podcast_id: int) -> Optional[Dict[str, Any]]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcast_service`
- **Occurrences:** 1
- **Context:** `podcast_service = PodcastService()`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcasts`
- **Occurrences:** 17
- **Context:** `AUDIO_DIR = "podcasts/audio"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcasts_db`
- **Occurrences:** 11
- **Context:** `from services.db_service import podcasts_db`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `podcastservice`
- **Occurrences:** 2
- **Context:** `class PodcastService:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `pop`
- **Occurrences:** 2
- **Context:** `podcast.pop("banner_img_path", None)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## Q

### `query`
- **Occurrences:** 19
- **Context:** `query = """`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## R

### `raise`
- **Occurrences:** 22
- **Context:** `raise HTTPException(status_code=500, detail=f"Error loading podcasts: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `read`
- **Occurrences:** 2
- **Context:** `contents = await file.read()`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `remove`
- **Occurrences:** 2
- **Context:** `os.remove(audio_path)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `result`
- **Occurrences:** 12
- **Context:** `result = await podcasts_db.execute_query(query, (podcast_id,), fetch=True, fetch_one=True)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `results`
- **Occurrences:** 4
- **Context:** `results = await podcasts_db.execute_query(query, (), fetch=True)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 7
- **Context:** `count_query = "SELECT COUNT(*) as count FROM podcasts"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `SET`
- **Occurrences:** 1
- **Context:** `UPDATE podcasts SET {", ".join(fields)}`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Service`
- **Occurrences:** 2
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `search`
- **Occurrences:** 3
- **Context:** `search: str = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `search_param`
- **Occurrences:** 2
- **Context:** `search_param = f"%{search}%"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `select`
- **Occurrences:** 7
- **Context:** `count_query = "SELECT COUNT(*) as count FROM podcasts"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `self`
- **Occurrences:** 23
- **Context:** `def __init__(self):`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `service`
- **Occurrences:** 2
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import podcasts_db`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import podcasts_db`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `UPDATE podcasts SET {", ".join(fields)}`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `sorted`
- **Occurrences:** 2
- **Context:** `return sorted(language_codes)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `sources`
- **Occurrences:** 11
- **Context:** `sources = []`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `sources_json`
- **Occurrences:** 7
- **Context:** `sources_query = "SELECT sources_json FROM podcasts WHERE id = ?"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `sources_query`
- **Occurrences:** 2
- **Context:** `sources_query = "SELECT sources_json FROM podcasts WHERE id = ?"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `sources_result`
- **Occurrences:** 4
- **Context:** `sources_result = await podcasts_db.execute_query(sources_query, (podcast_id,), fetch=True, fetch_one...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `specific`
- **Occurrences:** 3
- **Context:** `"""Get a specific podcast by ID without content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `splitext`
- **Occurrences:** 2
- **Context:** `ext = os.path.splitext(file.filename)[1]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `status_code`
- **Occurrences:** 15
- **Context:** `raise HTTPException(status_code=500, detail=f"Error loading podcasts: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `str`
- **Occurrences:** 37
- **Context:** `search: str = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `strftime`
- **Occurrences:** 2
- **Context:** `filename = f"podcast_{podcast_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}"`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `string`
- **Occurrences:** 1
- **Context:** `"""Get a specific podcast by string identifier (which is actually the ID)."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `structure`
- **Occurrences:** 1
- **Context:** `"""Service for managing podcast operations with the new database structure."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## T

### `TTS`
- **Occurrences:** 1
- **Context:** `"""Get list of available TTS engines for filtering."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `This`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `tech`
- **Occurrences:** 1
- **Context:** `return ["daily", "weekly", "tech", "news"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `# Note: This may need to be adapted if format field is added`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `title`
- **Occurrences:** 9
- **Context:** `SELECT id, title, date, audio_generated, audio_path, banner_img_path,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `"total": total_items,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `total_items`
- **Occurrences:** 4
- **Context:** `total_items = total_result.get("count", 0) if total_result else 0`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `total_pages`
- **Occurrences:** 4
- **Context:** `total_pages = math.ceil(total_items / per_page) if total_items > 0 else 0`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `total_result`
- **Occurrences:** 3
- **Context:** `total_result = await podcasts_db.execute_query(count_query, tuple(params[:-2] if params else ()), fe...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `try`
- **Occurrences:** 15
- **Context:** `try:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `tts`
- **Occurrences:** 1
- **Context:** `"""Get list of available TTS engines for filtering."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `tts_engine`
- **Occurrences:** 16
- **Context:** `tts_engine: str = None,`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `tts_engines`
- **Occurrences:** 4
- **Context:** `tts_engines = [result["tts_engine"] for result in results if result["tts_engine"]]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `tuple`
- **Occurrences:** 3
- **Context:** `total_result = await podcasts_db.execute_query(count_query, tuple(params[:-2] if params else ()), fe...`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Dict, Optional, Any`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## U

### `UPDATE`
- **Occurrences:** 2
- **Context:** `"""Update podcast metadata and content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `URL`
- **Occurrences:** 1
- **Context:** `"""Get the URL for the podcast audio file if available."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Update`
- **Occurrences:** 2
- **Context:** `"""Update podcast metadata and content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `Upload`
- **Occurrences:** 2
- **Context:** `"""Upload an audio file for a podcast."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `UploadFile`
- **Occurrences:** 3
- **Context:** `from fastapi import HTTPException, UploadFile`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `"""Update podcast metadata and content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `update_data`
- **Occurrences:** 4
- **Context:** `update_data = {"audio_generated": True, "audio_path": filename}`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `update_podcast`
- **Occurrences:** 3
- **Context:** `async def update_podcast(self, podcast_id: int, podcast_data: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `updating`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error updating podcast: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `upload`
- **Occurrences:** 2
- **Context:** `"""Upload an audio file for a podcast."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `upload_podcast_audio`
- **Occurrences:** 1
- **Context:** `async def upload_podcast_audio(self, podcast_id: int, file: UploadFile) -> Dict[str, Any]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `upload_podcast_banner`
- **Occurrences:** 1
- **Context:** `async def upload_podcast_banner(self, podcast_id: int, file: UploadFile) -> Dict[str, Any]:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `uploadfile`
- **Occurrences:** 3
- **Context:** `from fastapi import HTTPException, UploadFile`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `uploading`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error uploading audio: {str(e)}")`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `url`
- **Occurrences:** 1
- **Context:** `"""Get the URL for the podcast audio file if available."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## V

### `VALUES`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, 0, ?, ?, ?, ?)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `ValueError`
- **Occurrences:** 1
- **Context:** `except ValueError:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `valueerror`
- **Occurrences:** 1
- **Context:** `except ValueError:`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `values`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, 0, ?, ?, ?, ?)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## W

### `WHERE`
- **Occurrences:** 8
- **Context:** `where_clause = " WHERE " + " AND ".join(where_conditions)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `weekly`
- **Occurrences:** 1
- **Context:** `return ["daily", "weekly", "tech", "news"]`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `where`
- **Occurrences:** 8
- **Context:** `where_clause = " WHERE " + " AND ".join(where_conditions)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `where_clause`
- **Occurrences:** 3
- **Context:** `where_clause = " WHERE " + " AND ".join(where_conditions)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `where_conditions`
- **Occurrences:** 9
- **Context:** `where_conditions = []`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `which`
- **Occurrences:** 1
- **Context:** `"""Get a specific podcast by string identifier (which is actually the ID)."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `without`
- **Occurrences:** 1
- **Context:** `"""Get a specific podcast by ID without content."""`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

### `write`
- **Occurrences:** 2
- **Context:** `f.write(contents)`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)


## _

### `__init__`
- **Occurrences:** 1
- **Context:** `def __init__(self):`
- **See:** [podcast_service.py docs](./podcast_service_docs.md)

