# source_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/source_service.py`

**Total Keywords:** 242


## A

### `Add`
- **Occurrences:** 2
- **Context:** `"""Add a category to a source, creating the category if it doesn't exist."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Any`
- **Occurrences:** 12
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Articles`
- **Occurrences:** 1
- **Context:** `category["description"] = f"Articles about {category.get('name', '')}"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `about`
- **Occurrences:** 1
- **Context:** `category["description"] = f"Articles about {category.get('name', '')}"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `add`
- **Occurrences:** 2
- **Context:** `"""Add a category to a source, creating the category if it doesn't exist."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `add_feed_to_source`
- **Occurrences:** 2
- **Context:** `await self.add_feed_to_source(source_id, feed)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `add_source_category`
- **Occurrences:** 5
- **Context:** `await self.add_source_category(source_id, category_name)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `adding`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error adding feed: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `all`
- **Occurrences:** 3
- **Context:** `"""Get all categories for a specific source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `already`
- **Occurrences:** 5
- **Context:** `raise HTTPException(status_code=409, detail="Source with this name already exists")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `another`
- **Occurrences:** 1
- **Context:** `source_name = source["name"] if source else "another source"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `any`
- **Occurrences:** 12
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `append`
- **Occurrences:** 22
- **Context:** `query_parts.append("AND s.is_active = 1")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `articles`
- **Occurrences:** 1
- **Context:** `category["description"] = f"Articles about {category.get('name', '')}"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `async`
- **Occurrences:** 16
- **Context:** `async def get_sources(`
- **See:** [source_service.py docs](./source_service_docs.md)

### `await`
- **Occurrences:** 49
- **Context:** `total_sources = await sources_db.execute_query(count_query, tuple(query_params), fetch=True, fetch_o...`
- **See:** [source_service.py docs](./source_service_docs.md)


## B

### `been`
- **Occurrences:** 2
- **Context:** `return {"message": f"Source '{source['name']}' has been permanently deleted"}`
- **See:** [source_service.py docs](./source_service_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)


## C

### `COUNT`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace("SELECT s.id, s.name, s.url, s.description, s.is_active,...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Create`
- **Occurrences:** 2
- **Context:** `"""Create a new source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `capitalize`
- **Occurrences:** 1
- **Context:** `feed["description"] = feed.get("feed_type", "Main feed").capitalize()`
- **See:** [source_service.py docs](./source_service_docs.md)

### `categories`
- **Occurrences:** 38
- **Context:** `JOIN categories c ON sc.category_id = c.id`
- **See:** [source_service.py docs](./source_service_docs.md)

### `category`
- **Occurrences:** 27
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `category_id`
- **Occurrences:** 4
- **Context:** `JOIN categories c ON sc.category_id = c.id`
- **See:** [source_service.py docs](./source_service_docs.md)

### `category_name`
- **Occurrences:** 10
- **Context:** `async def get_source_by_category(self, category_name: str) -> List[Dict[str, Any]]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `category_query`
- **Occurrences:** 2
- **Context:** `category_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=409, detail="This feed URL already exists. Please check your existin...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `check_query`
- **Occurrences:** 2
- **Context:** `check_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class SourceService:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `constraint`
- **Occurrences:** 4
- **Context:** `if "UNIQUE constraint failed" in str(e) and "name" in str(e):`
- **See:** [source_service.py docs](./source_service_docs.md)

### `count`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace("SELECT s.id, s.name, s.url, s.description, s.is_active,...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `count_query`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace("SELECT s.id, s.name, s.url, s.description, s.is_active,...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `crawl`
- **Occurrences:** 1
- **Context:** `"""Get the last crawl time for a source's feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `create`
- **Occurrences:** 2
- **Context:** `"""Create a new source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `create_source`
- **Occurrences:** 1
- **Context:** `async def create_source(self, source_data: SourceCreate) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `created_at`
- **Occurrences:** 8
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `creating`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error creating source: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)


## D

### `DELETE`
- **Occurrences:** 10
- **Context:** `delete_categories_query = "DELETE FROM source_categories WHERE source_id = ?"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Delete`
- **Occurrences:** 10
- **Context:** `delete_categories_query = "DELETE FROM source_categories WHERE source_id = ?"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Dict`
- **Occurrences:** 14
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `database`
- **Occurrences:** 1
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `datetime`
- **Occurrences:** 5
- **Context:** `from datetime import datetime`
- **See:** [source_service.py docs](./source_service_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import sources_db, tracking_db`
- **See:** [source_service.py docs](./source_service_docs.md)

### `def`
- **Occurrences:** 16
- **Context:** `async def get_sources(`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete`
- **Occurrences:** 10
- **Context:** `delete_categories_query = "DELETE FROM source_categories WHERE source_id = ?"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete_categories_query`
- **Occurrences:** 6
- **Context:** `delete_categories_query = "DELETE FROM source_categories WHERE source_id = ?"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete_feed`
- **Occurrences:** 1
- **Context:** `async def delete_feed(self, feed_id: int) -> Dict[str, str]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete_feeds_query`
- **Occurrences:** 2
- **Context:** `delete_feeds_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete_query`
- **Occurrences:** 2
- **Context:** `delete_query = "DELETE FROM source_feeds WHERE id = ?"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete_source`
- **Occurrences:** 1
- **Context:** `async def delete_source(self, source_id: int) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `delete_source_query`
- **Occurrences:** 2
- **Context:** `delete_source_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `deleted`
- **Occurrences:** 2
- **Context:** `return {"message": f"Source '{source['name']}' has been permanently deleted"}`
- **See:** [source_service.py docs](./source_service_docs.md)

### `deleting`
- **Occurrences:** 3
- **Context:** `raise HTTPException(status_code=500, detail=f"Error deleting source: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `description`
- **Occurrences:** 13
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `detail`
- **Occurrences:** 18
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching sources: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `dict`
- **Occurrences:** 14
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `different`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=409, detail="This feed URL already exists. Please check your existin...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `doesn`
- **Occurrences:** 1
- **Context:** `"""Add a category to a source, creating the category if it doesn't exist."""`
- **See:** [source_service.py docs](./source_service_docs.md)


## E

### `EXISTS`
- **Occurrences:** 6
- **Context:** `AND EXISTS (`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Error`
- **Occurrences:** 8
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching sources: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Exception`
- **Occurrences:** 8
- **Context:** `except Exception as e:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `edit`
- **Occurrences:** 1
- **Context:** `detail=f"A feed with this URL already exists for {source_name}. Please edit the existing feed (ID: {...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `elif`
- **Occurrences:** 2
- **Context:** `elif hasattr(source_data, "category") and source_data.category:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `error`
- **Occurrences:** 8
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching sources: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `except`
- **Occurrences:** 8
- **Context:** `except Exception as e:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `exception`
- **Occurrences:** 8
- **Context:** `except Exception as e:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `execute_query`
- **Occurrences:** 28
- **Context:** `total_sources = await sources_db.execute_query(count_query, tuple(query_params), fetch=True, fetch_o...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `exist`
- **Occurrences:** 1
- **Context:** `"""Add a category to a source, creating the category if it doesn't exist."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `existing`
- **Occurrences:** 5
- **Context:** `"""Update an existing source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `existing_feed`
- **Occurrences:** 4
- **Context:** `existing_feed = await sources_db.execute_query(check_query, (feed_data.feed_url,), fetch=True, fetch...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `exists`
- **Occurrences:** 6
- **Context:** `AND EXISTS (`
- **See:** [source_service.py docs](./source_service_docs.md)

### `extend`
- **Occurrences:** 2
- **Context:** `query_params.extend([search_param, search_param])`
- **See:** [source_service.py docs](./source_service_docs.md)


## F

### `Failed`
- **Occurrences:** 5
- **Context:** `if "UNIQUE constraint failed" in str(e) and "name" in str(e):`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Feed`
- **Occurrences:** 25
- **Context:** `for feed in feeds:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `failed`
- **Occurrences:** 5
- **Context:** `if "UNIQUE constraint failed" in str(e) and "name" in str(e):`
- **See:** [source_service.py docs](./source_service_docs.md)

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import HTTPException`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed`
- **Occurrences:** 25
- **Context:** `for feed in feeds:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_data`
- **Occurrences:** 12
- **Context:** `async def add_feed_to_source(self, source_id: int, feed_data: SourceFeedCreate) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_id`
- **Occurrences:** 6
- **Context:** `async def update_feed(self, feed_id: int, feed_data: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_params`
- **Occurrences:** 2
- **Context:** `feed_params = (source_id, feed_data.feed_url, feed_data.feed_type, feed_data.is_active, datetime.now...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_query`
- **Occurrences:** 6
- **Context:** `feed_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_tracking`
- **Occurrences:** 1
- **Context:** `FROM feed_tracking ft`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_type`
- **Occurrences:** 8
- **Context:** `SELECT id, feed_url, feed_type, is_active, created_at, last_crawled`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feed_url`
- **Occurrences:** 10
- **Context:** `SELECT id, feed_url, feed_type, is_active, created_at, last_crawled`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feeds`
- **Occurrences:** 9
- **Context:** `"""Get the last crawl time for a source's feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `feeds_query`
- **Occurrences:** 2
- **Context:** `feeds_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `fetch`
- **Occurrences:** 14
- **Context:** `total_sources = await sources_db.execute_query(count_query, tuple(query_params), fetch=True, fetch_o...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `fetch_one`
- **Occurrences:** 9
- **Context:** `total_sources = await sources_db.execute_query(count_query, tuple(query_params), fetch=True, fetch_o...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `fetching`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching sources: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `"""Get sources with pagination and filtering."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `final_query`
- **Occurrences:** 2
- **Context:** `final_query = " ".join(query_parts)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `find`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Failed to find or create category: {category_name}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `found`
- **Occurrences:** 4
- **Context:** `raise HTTPException(status_code=404, detail="Source not found")`
- **See:** [source_service.py docs](./source_service_docs.md)


## G

### `Get`
- **Occurrences:** 14
- **Context:** `"""Get sources with pagination and filtering."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get`
- **Occurrences:** 14
- **Context:** `"""Get sources with pagination and filtering."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_categories`
- **Occurrences:** 1
- **Context:** `async def get_categories(self) -> List[Dict[str, Any]]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_category_id_query`
- **Occurrences:** 2
- **Context:** `get_category_id_query = "SELECT id FROM categories WHERE name = ?"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_source`
- **Occurrences:** 7
- **Context:** `async def get_source(self, source_id: int) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_source_by_category`
- **Occurrences:** 1
- **Context:** `async def get_source_by_category(self, category_name: str) -> List[Dict[str, Any]]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_source_by_name`
- **Occurrences:** 1
- **Context:** `async def get_source_by_name(self, name: str) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_source_categories`
- **Occurrences:** 5
- **Context:** `source["categories"] = await self.get_source_categories(source["id"])`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_source_feeds`
- **Occurrences:** 4
- **Context:** `async def get_source_feeds(self, source_id: int) -> List[Dict[str, Any]]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_source_last_crawled`
- **Occurrences:** 4
- **Context:** `source["last_crawled"] = await self.get_source_last_crawled(source["id"])`
- **See:** [source_service.py docs](./source_service_docs.md)

### `get_sources`
- **Occurrences:** 1
- **Context:** `async def get_sources(`
- **See:** [source_service.py docs](./source_service_docs.md)


## H

### `HTTPException`
- **Occurrences:** 27
- **Context:** `from fastapi import HTTPException`
- **See:** [source_service.py docs](./source_service_docs.md)

### `hard_delete_source`
- **Occurrences:** 1
- **Context:** `async def hard_delete_source(self, source_id: int) -> Dict[str, str]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `has`
- **Occurrences:** 2
- **Context:** `return {"message": f"Source '{source['name']}' has been permanently deleted"}`
- **See:** [source_service.py docs](./source_service_docs.md)

### `has_next`
- **Occurrences:** 3
- **Context:** `has_next = page < total_pages`
- **See:** [source_service.py docs](./source_service_docs.md)

### `has_prev`
- **Occurrences:** 3
- **Context:** `has_prev = page > 1`
- **See:** [source_service.py docs](./source_service_docs.md)

### `hasattr`
- **Occurrences:** 2
- **Context:** `elif hasattr(source_data, "category") and source_data.category:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `httpexception`
- **Occurrences:** 27
- **Context:** `from fastapi import HTTPException`
- **See:** [source_service.py docs](./source_service_docs.md)


## I

### `IGNORE`
- **Occurrences:** 2
- **Context:** `INSERT OR IGNORE INTO categories (name, created_at)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `INSERT`
- **Occurrences:** 4
- **Context:** `INSERT INTO sources (name, url, description, is_active, created_at)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `INTO`
- **Occurrences:** 4
- **Context:** `INSERT INTO sources (name, url, description, is_active, created_at)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `ignore`
- **Occurrences:** 2
- **Context:** `INSERT OR IGNORE INTO categories (name, created_at)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `include_inactive`
- **Occurrences:** 2
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `insert`
- **Occurrences:** 4
- **Context:** `INSERT INTO sources (name, url, description, is_active, created_at)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `instead`
- **Occurrences:** 1
- **Context:** `detail=f"A feed with this URL already exists for {source_name}. Please edit the existing feed (ID: {...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `int`
- **Occurrences:** 13
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `into`
- **Occurrences:** 4
- **Context:** `INSERT INTO sources (name, url, description, is_active, created_at)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `is_active`
- **Occurrences:** 22
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `isinstance`
- **Occurrences:** 12
- **Context:** `if source["categories"] and isinstance(source["categories"], list):`
- **See:** [source_service.py docs](./source_service_docs.md)

### `isoformat`
- **Occurrences:** 3
- **Context:** `source_params = (source_data.name, source_data.url, source_data.description, source_data.is_active, ...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `items=sources, total=total_count, page=page, per_page=per_page, total_pages=total_pages, has_next=ha...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `its`
- **Occurrences:** 1
- **Context:** `"""Permanently delete a source and its feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)


## J

### `JOIN`
- **Occurrences:** 8
- **Context:** `JOIN categories c ON sc.category_id = c.id`
- **See:** [source_service.py docs](./source_service_docs.md)

### `join`
- **Occurrences:** 8
- **Context:** `JOIN categories c ON sc.category_id = c.id`
- **See:** [source_service.py docs](./source_service_docs.md)

### `junction`
- **Occurrences:** 1
- **Context:** `"""Get sources by category using the junction table."""`
- **See:** [source_service.py docs](./source_service_docs.md)


## L

### `LIKE`
- **Occurrences:** 2
- **Context:** `query_parts.append("AND (s.name LIKE ? OR s.description LIKE ?)")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `LIMIT`
- **Occurrences:** 1
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `List`
- **Occurrences:** 9
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `last`
- **Occurrences:** 1
- **Context:** `"""Get the last crawl time for a source's feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `last_crawled`
- **Occurrences:** 6
- **Context:** `source["last_crawled"] = await self.get_source_last_crawled(source["id"])`
- **See:** [source_service.py docs](./source_service_docs.md)

### `last_processed`
- **Occurrences:** 1
- **Context:** `SELECT MAX(ft.last_processed) as last_crawled`
- **See:** [source_service.py docs](./source_service_docs.md)

### `like`
- **Occurrences:** 2
- **Context:** `query_parts.append("AND (s.name LIKE ? OR s.description LIKE ?)")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `link_query`
- **Occurrences:** 2
- **Context:** `link_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `list`
- **Occurrences:** 9
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)


## M

### `MAX`
- **Occurrences:** 1
- **Context:** `SELECT MAX(ft.last_processed) as last_crawled`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Main`
- **Occurrences:** 1
- **Context:** `feed["description"] = feed.get("feed_type", "Main feed").capitalize()`
- **See:** [source_service.py docs](./source_service_docs.md)

### `main`
- **Occurrences:** 1
- **Context:** `feed["description"] = feed.get("feed_type", "Main feed").capitalize()`
- **See:** [source_service.py docs](./source_service_docs.md)

### `managing`
- **Occurrences:** 1
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `max`
- **Occurrences:** 1
- **Context:** `SELECT MAX(ft.last_processed) as last_crawled`
- **See:** [source_service.py docs](./source_service_docs.md)

### `message`
- **Occurrences:** 2
- **Context:** `return {"message": f"Source '{source['name']}' has been permanently deleted"}`
- **See:** [source_service.py docs](./source_service_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `models.source_schemas`
- **Occurrences:** 1
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)


## N

### `name`
- **Occurrences:** 35
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `new`
- **Occurrences:** 3
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `not`
- **Occurrences:** 17
- **Context:** `if not include_inactive:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `now`
- **Occurrences:** 3
- **Context:** `source_params = (source_data.name, source_data.url, source_data.description, source_data.is_active, ...`
- **See:** [source_service.py docs](./source_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [source_service.py docs](./source_service_docs.md)

### `ORDER`
- **Occurrences:** 5
- **Context:** `query_parts.append("ORDER BY s.name")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Optional`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [source_service.py docs](./source_service_docs.md)

### `operations`
- **Occurrences:** 1
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `optional`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)

### `order`
- **Occurrences:** 5
- **Context:** `query_parts.append("ORDER BY s.name")`
- **See:** [source_service.py docs](./source_service_docs.md)


## P

### `PaginatedSources`
- **Occurrences:** 3
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Permanently`
- **Occurrences:** 2
- **Context:** `"""Permanently delete a source and its feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Please`
- **Occurrences:** 2
- **Context:** `detail=f"A feed with this URL already exists for {source_name}. Please edit the existing feed (ID: {...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `paginatedsources`
- **Occurrences:** 3
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `pagination`
- **Occurrences:** 1
- **Context:** `"""Get sources with pagination and filtering."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `per_page`
- **Occurrences:** 7
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `permanently`
- **Occurrences:** 2
- **Context:** `"""Permanently delete a source and its feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `please`
- **Occurrences:** 2
- **Context:** `detail=f"A feed with this URL already exists for {source_name}. Please edit the existing feed (ID: {...`
- **See:** [source_service.py docs](./source_service_docs.md)


## Q

### `query`
- **Occurrences:** 14
- **Context:** `query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `query_params`
- **Occurrences:** 6
- **Context:** `query_params = []`
- **See:** [source_service.py docs](./source_service_docs.md)

### `query_parts`
- **Occurrences:** 8
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)


## R

### `raise`
- **Occurrences:** 26
- **Context:** `raise e`
- **See:** [source_service.py docs](./source_service_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `count_query = " ".join(query_parts).replace("SELECT s.id, s.name, s.url, s.description, s.is_active,...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `result`
- **Occurrences:** 3
- **Context:** `result = await tracking_db.execute_query(query, (source_id,), fetch=True, fetch_one=True)`
- **See:** [source_service.py docs](./source_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 16
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `SET`
- **Occurrences:** 4
- **Context:** `SET {", ".join(update_fields)}`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Service`
- **Occurrences:** 1
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Source`
- **Occurrences:** 80
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `SourceCreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `SourceFeedCreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `SourceService`
- **Occurrences:** 2
- **Context:** `class SourceService:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `SourceUpdate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `search`
- **Occurrences:** 3
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `search_param`
- **Occurrences:** 3
- **Context:** `search_param = f"%{search}%"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `select`
- **Occurrences:** 16
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `self`
- **Occurrences:** 37
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `service`
- **Occurrences:** 1
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import sources_db, tracking_db`
- **See:** [source_service.py docs](./source_service_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import sources_db, tracking_db`
- **See:** [source_service.py docs](./source_service_docs.md)

### `set`
- **Occurrences:** 4
- **Context:** `SET {", ".join(update_fields)}`
- **See:** [source_service.py docs](./source_service_docs.md)

### `setting`
- **Occurrences:** 1
- **Context:** `"""Delete a source (soft delete by setting is_active to false)."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `soft`
- **Occurrences:** 1
- **Context:** `"""Delete a source (soft delete by setting is_active to false)."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source`
- **Occurrences:** 80
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_categories`
- **Occurrences:** 7
- **Context:** `SELECT 1 FROM source_categories sc`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_data`
- **Occurrences:** 28
- **Context:** `async def create_source(self, source_data: SourceCreate) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_feeds`
- **Occurrences:** 9
- **Context:** `FROM source_feeds`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_id`
- **Occurrences:** 53
- **Context:** `WHERE sc.source_id = s.id AND c.name = ?`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_name`
- **Occurrences:** 2
- **Context:** `source_name = source["name"] if source else "another source"`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_params`
- **Occurrences:** 2
- **Context:** `source_params = (source_data.name, source_data.url, source_data.description, source_data.is_active, ...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_query`
- **Occurrences:** 4
- **Context:** `source_query = """`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_schemas`
- **Occurrences:** 1
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `source_service`
- **Occurrences:** 1
- **Context:** `source_service = SourceService()`
- **See:** [source_service.py docs](./source_service_docs.md)

### `sourcecreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `sourcefeedcreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `sources`
- **Occurrences:** 18
- **Context:** `"""Get sources with pagination and filtering."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `sources_db`
- **Occurrences:** 28
- **Context:** `from services.db_service import sources_db, tracking_db`
- **See:** [source_service.py docs](./source_service_docs.md)

### `sourceservice`
- **Occurrences:** 2
- **Context:** `class SourceService:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `sourceupdate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import SourceCreate, SourceUpdate, SourceFeedCreate, PaginatedSources`
- **See:** [source_service.py docs](./source_service_docs.md)

### `specific`
- **Occurrences:** 4
- **Context:** `"""Get a specific source by ID."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `status_code`
- **Occurrences:** 18
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching sources: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `str`
- **Occurrences:** 38
- **Context:** `self, page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = Non...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `structure`
- **Occurrences:** 1
- **Context:** `"""Service for managing source operations with the new database structure."""`
- **See:** [source_service.py docs](./source_service_docs.md)


## T

### `This`
- **Occurrences:** 4
- **Context:** `raise HTTPException(status_code=409, detail="Source with this name already exists")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `table`
- **Occurrences:** 1
- **Context:** `"""Get sources by category using the junction table."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `this`
- **Occurrences:** 4
- **Context:** `raise HTTPException(status_code=409, detail="Source with this name already exists")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `time`
- **Occurrences:** 1
- **Context:** `"""Get the last crawl time for a source's feeds."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `items=sources, total=total_count, page=page, per_page=per_page, total_pages=total_pages, has_next=ha...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `total_count`
- **Occurrences:** 4
- **Context:** `total_count = total_sources.get("COUNT(*)", 0) if total_sources else 0`
- **See:** [source_service.py docs](./source_service_docs.md)

### `total_pages`
- **Occurrences:** 4
- **Context:** `total_pages = (total_count + per_page - 1) // per_page if total_count > 0 else 0`
- **See:** [source_service.py docs](./source_service_docs.md)

### `total_sources`
- **Occurrences:** 3
- **Context:** `total_sources = await sources_db.execute_query(count_query, tuple(query_params), fetch=True, fetch_o...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `tracking_db`
- **Occurrences:** 2
- **Context:** `from services.db_service import sources_db, tracking_db`
- **See:** [source_service.py docs](./source_service_docs.md)

### `try`
- **Occurrences:** 9
- **Context:** `try:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `tuple`
- **Occurrences:** 4
- **Context:** `total_sources = await sources_db.execute_query(count_query, tuple(query_params), fetch=True, fetch_o...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_service.py docs](./source_service_docs.md)


## U

### `UNIQUE`
- **Occurrences:** 4
- **Context:** `if "UNIQUE constraint failed" in str(e) and "name" in str(e):`
- **See:** [source_service.py docs](./source_service_docs.md)

### `UPDATE`
- **Occurrences:** 6
- **Context:** `"""Update an existing source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `URL`
- **Occurrences:** 18
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `Update`
- **Occurrences:** 6
- **Context:** `"""Update an existing source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `unique`
- **Occurrences:** 4
- **Context:** `if "UNIQUE constraint failed" in str(e) and "name" in str(e):`
- **See:** [source_service.py docs](./source_service_docs.md)

### `update`
- **Occurrences:** 6
- **Context:** `"""Update an existing source."""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `update_feed`
- **Occurrences:** 1
- **Context:** `async def update_feed(self, feed_id: int, feed_data: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `update_fields`
- **Occurrences:** 13
- **Context:** `update_fields = []`
- **See:** [source_service.py docs](./source_service_docs.md)

### `update_params`
- **Occurrences:** 13
- **Context:** `update_params = []`
- **See:** [source_service.py docs](./source_service_docs.md)

### `update_query`
- **Occurrences:** 6
- **Context:** `update_query = f"""`
- **See:** [source_service.py docs](./source_service_docs.md)

### `update_source`
- **Occurrences:** 1
- **Context:** `async def update_source(self, source_id: int, source_data: SourceUpdate) -> Dict[str, Any]:`
- **See:** [source_service.py docs](./source_service_docs.md)

### `updating`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error updating source: {str(e)}")`
- **See:** [source_service.py docs](./source_service_docs.md)

### `url`
- **Occurrences:** 18
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `"""Get sources by category using the junction table."""`
- **See:** [source_service.py docs](./source_service_docs.md)


## V

### `VALUES`
- **Occurrences:** 4
- **Context:** `VALUES (?, ?, ?, ?, ?)`
- **See:** [source_service.py docs](./source_service_docs.md)

### `values`
- **Occurrences:** 4
- **Context:** `VALUES (?, ?, ?, ?, ?)`
- **See:** [source_service.py docs](./source_service_docs.md)


## W

### `WHERE`
- **Occurrences:** 23
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)

### `website`
- **Occurrences:** 4
- **Context:** `source["website"] = source["url"]`
- **See:** [source_service.py docs](./source_service_docs.md)

### `where`
- **Occurrences:** 23
- **Context:** `query_parts = ["SELECT s.id, s.name, s.url, s.description, s.is_active, s.created_at", "FROM sources...`
- **See:** [source_service.py docs](./source_service_docs.md)


## Y

### `your`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=409, detail="This feed URL already exists. Please check your existin...`
- **See:** [source_service.py docs](./source_service_docs.md)

