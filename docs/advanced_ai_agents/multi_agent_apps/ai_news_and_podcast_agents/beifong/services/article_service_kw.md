# article_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/article_service.py`

**Total Keywords:** 167


## A

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Article`
- **Occurrences:** 31
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)

### `ArticleService`
- **Occurrences:** 2
- **Context:** `class ArticleService:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `active`
- **Occurrences:** 1
- **Context:** `"""Get all available active sources."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `ai_status`
- **Occurrences:** 2
- **Context:** `"WHERE ca.processed = 1 AND ca.ai_status = 'success'",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `all`
- **Occurrences:** 2
- **Context:** `"""Get all available active sources."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `append`
- **Occurrences:** 10
- **Context:** `query_parts.append(f"AND ca.feed_id IN ({placeholders})")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article`
- **Occurrences:** 31
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article_categories`
- **Occurrences:** 3
- **Context:** `SELECT 1 FROM article_categories ac`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article_count`
- **Occurrences:** 2
- **Context:** `SELECT category_name, COUNT(DISTINCT article_id) as article_count`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article_id`
- **Occurrences:** 8
- **Context:** `WHERE ac.article_id = ca.id AND ac.category_name = ?`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article_query`
- **Occurrences:** 2
- **Context:** `article_query = """`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article_schemas`
- **Occurrences:** 1
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)

### `article_service`
- **Occurrences:** 1
- **Context:** `article_service = ArticleService()`
- **See:** [article_service.py docs](./article_service_docs.md)

### `articles`
- **Occurrences:** 6
- **Context:** `"""Get articles with pagination and filtering."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `articles_query`
- **Occurrences:** 2
- **Context:** `articles_query = " ".join(query_parts)`
- **See:** [article_service.py docs](./article_service_docs.md)

### `articleservice`
- **Occurrences:** 2
- **Context:** `class ArticleService:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `async`
- **Occurrences:** 5
- **Context:** `async def get_articles(`
- **See:** [article_service.py docs](./article_service_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `"""Get all available active sources."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `await`
- **Occurrences:** 12
- **Context:** `source_id_result = await sources_db.execute_query(source_id_query, (source,), fetch=True, fetch_one=...`
- **See:** [article_service.py docs](./article_service_docs.md)


## C

### `COUNT`
- **Occurrences:** 3
- **Context:** `"SELECT COUNT(*)",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `categories`
- **Occurrences:** 6
- **Context:** `article["categories"] = await self.get_article_categories(article["id"])`
- **See:** [article_service.py docs](./article_service_docs.md)

### `category`
- **Occurrences:** 5
- **Context:** `category: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `category_name`
- **Occurrences:** 5
- **Context:** `WHERE ac.article_id = ca.id AND ac.category_name = ?`
- **See:** [article_service.py docs](./article_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class ArticleService:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `SELECT id, title, url, published_date, content, summary, feed_id,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `count`
- **Occurrences:** 3
- **Context:** `"SELECT COUNT(*)",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `count_query`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace(`
- **See:** [article_service.py docs](./article_service_docs.md)

### `counts`
- **Occurrences:** 1
- **Context:** `"""Get all categories with article counts."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `crawled_articles`
- **Occurrences:** 2
- **Context:** `"FROM crawled_articles ca",`
- **See:** [article_service.py docs](./article_service_docs.md)


## D

### `DESC`
- **Occurrences:** 3
- **Context:** `query_parts.append("ORDER BY datetime(ca.published_date) DESC, ca.id DESC")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `DISTINCT`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT name FROM sources`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Dict`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `database`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `date_from`
- **Occurrences:** 3
- **Context:** `date_from: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `date_to`
- **Occurrences:** 3
- **Context:** `date_to: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `datetime`
- **Occurrences:** 5
- **Context:** `query_parts.append("AND datetime(ca.published_date) >= datetime(?)")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import tracking_db, sources_db`
- **See:** [article_service.py docs](./article_service_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `async def get_articles(`
- **See:** [article_service.py docs](./article_service_docs.md)

### `desc`
- **Occurrences:** 3
- **Context:** `query_parts.append("ORDER BY datetime(ca.published_date) DESC, ca.id DESC")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `detail`
- **Occurrences:** 3
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching articles: {str(e)}")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `dict`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `distinct`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT name FROM sources`
- **See:** [article_service.py docs](./article_service_docs.md)


## E

### `EXISTS`
- **Occurrences:** 1
- **Context:** `AND EXISTS (`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Error`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching articles: {str(e)}")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `error`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching articles: {str(e)}")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `except`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `execute_query`
- **Occurrences:** 10
- **Context:** `source_id_result = await sources_db.execute_query(source_id_query, (source,), fetch=True, fetch_one=...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `exists`
- **Occurrences:** 1
- **Context:** `AND EXISTS (`
- **See:** [article_service.py docs](./article_service_docs.md)

### `extend`
- **Occurrences:** 3
- **Context:** `query_params.extend(feed_ids)`
- **See:** [article_service.py docs](./article_service_docs.md)


## F

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import HTTPException`
- **See:** [article_service.py docs](./article_service_docs.md)

### `feed_id`
- **Occurrences:** 15
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `feed_ids`
- **Occurrences:** 7
- **Context:** `feed_ids = [item["id"] for item in feed_ids_result]`
- **See:** [article_service.py docs](./article_service_docs.md)

### `feed_ids_query`
- **Occurrences:** 2
- **Context:** `feed_ids_query = "SELECT id FROM source_feeds WHERE source_id = ?"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `feed_ids_result`
- **Occurrences:** 3
- **Context:** `feed_ids_result = await sources_db.execute_query(feed_ids_query, (source_id_result["id"],), fetch=Tr...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `feed_ids_str`
- **Occurrences:** 2
- **Context:** `feed_ids_str = ",".join("?" for _ in feed_ids)`
- **See:** [article_service.py docs](./article_service_docs.md)

### `fetch`
- **Occurrences:** 10
- **Context:** `source_id_result = await sources_db.execute_query(source_id_query, (source,), fetch=True, fetch_one=...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `fetch_one`
- **Occurrences:** 4
- **Context:** `source_id_result = await sources_db.execute_query(source_id_query, (source,), fetch=True, fetch_one=...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `fetching`
- **Occurrences:** 2
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching articles: {str(e)}")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `"""Get articles with pagination and filtering."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Article not found")`
- **See:** [article_service.py docs](./article_service_docs.md)


## G

### `GROUP`
- **Occurrences:** 1
- **Context:** `GROUP BY category_name`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Get`
- **Occurrences:** 15
- **Context:** `"""Get articles with pagination and filtering."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `get`
- **Occurrences:** 15
- **Context:** `"""Get articles with pagination and filtering."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `get_article`
- **Occurrences:** 1
- **Context:** `async def get_article(self, article_id: int) -> Article:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `get_article_categories`
- **Occurrences:** 3
- **Context:** `article["categories"] = await self.get_article_categories(article["id"])`
- **See:** [article_service.py docs](./article_service_docs.md)

### `get_articles`
- **Occurrences:** 1
- **Context:** `async def get_articles(`
- **See:** [article_service.py docs](./article_service_docs.md)

### `get_categories`
- **Occurrences:** 1
- **Context:** `async def get_categories(self) -> List[Dict[str, Any]]:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `get_sources`
- **Occurrences:** 1
- **Context:** `async def get_sources(self) -> List[str]:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `group`
- **Occurrences:** 1
- **Context:** `GROUP BY category_name`
- **See:** [article_service.py docs](./article_service_docs.md)


## H

### `HTTPException`
- **Occurrences:** 6
- **Context:** `from fastapi import HTTPException`
- **See:** [article_service.py docs](./article_service_docs.md)

### `has_next`
- **Occurrences:** 3
- **Context:** `has_next = page < total_pages`
- **See:** [article_service.py docs](./article_service_docs.md)

### `has_prev`
- **Occurrences:** 3
- **Context:** `has_prev = page > 1`
- **See:** [article_service.py docs](./article_service_docs.md)

### `httpexception`
- **Occurrences:** 6
- **Context:** `from fastapi import HTTPException`
- **See:** [article_service.py docs](./article_service_docs.md)


## I

### `int`
- **Occurrences:** 4
- **Context:** `page: int = 1,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `is_active`
- **Occurrences:** 1
- **Context:** `WHERE is_active = 1`
- **See:** [article_service.py docs](./article_service_docs.md)

### `isinstance`
- **Occurrences:** 2
- **Context:** `if isinstance(e, HTTPException):`
- **See:** [article_service.py docs](./article_service_docs.md)

### `item`
- **Occurrences:** 5
- **Context:** `feed_ids = [item["id"] for item in feed_ids_result]`
- **See:** [article_service.py docs](./article_service_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `items=articles,`
- **See:** [article_service.py docs](./article_service_docs.md)


## J

### `JOIN`
- **Occurrences:** 6
- **Context:** `placeholders = ",".join(["?" for _ in feed_ids])`
- **See:** [article_service.py docs](./article_service_docs.md)

### `JSONDecodeError`
- **Occurrences:** 1
- **Context:** `except json.JSONDecodeError:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `join`
- **Occurrences:** 6
- **Context:** `placeholders = ",".join(["?" for _ in feed_ids])`
- **See:** [article_service.py docs](./article_service_docs.md)

### `json`
- **Occurrences:** 3
- **Context:** `import json`
- **See:** [article_service.py docs](./article_service_docs.md)

### `jsondecodeerror`
- **Occurrences:** 1
- **Context:** `except json.JSONDecodeError:`
- **See:** [article_service.py docs](./article_service_docs.md)


## L

### `LIKE`
- **Occurrences:** 2
- **Context:** `query_parts.append("AND (ca.title LIKE ? OR ca.summary LIKE ?)")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `LIMIT`
- **Occurrences:** 1
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `List`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `like`
- **Occurrences:** 2
- **Context:** `query_parts.append("AND (ca.title LIKE ? OR ca.summary LIKE ?)")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `list`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `article["metadata"] = json.loads(article["metadata"])`
- **See:** [article_service.py docs](./article_service_docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `query_params.append(category.lower())`
- **See:** [article_service.py docs](./article_service_docs.md)


## M

### `managing`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `metadata`
- **Occurrences:** 5
- **Context:** `metadata, ai_status`
- **See:** [article_service.py docs](./article_service_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)

### `models.article_schemas`
- **Occurrences:** 1
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)


## N

### `name`
- **Occurrences:** 7
- **Context:** `source_id_query = "SELECT id FROM sources WHERE name = ?"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `new`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `not`
- **Occurrences:** 2
- **Context:** `if not article:`
- **See:** [article_service.py docs](./article_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [article_service.py docs](./article_service_docs.md)

### `ORDER`
- **Occurrences:** 3
- **Context:** `query_parts.append("ORDER BY datetime(ca.published_date) DESC, ca.id DESC")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Optional`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [article_service.py docs](./article_service_docs.md)

### `operations`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `optional`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)

### `order`
- **Occurrences:** 3
- **Context:** `query_parts.append("ORDER BY datetime(ca.published_date) DESC, ca.id DESC")`
- **See:** [article_service.py docs](./article_service_docs.md)


## P

### `PaginatedArticles`
- **Occurrences:** 3
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `page: int = 1,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `paginatedarticles`
- **Occurrences:** 3
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_service.py docs](./article_service_docs.md)

### `pagination`
- **Occurrences:** 1
- **Context:** `"""Get articles with pagination and filtering."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `per_page`
- **Occurrences:** 7
- **Context:** `per_page: int = 10,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `placeholders`
- **Occurrences:** 2
- **Context:** `placeholders = ",".join(["?" for _ in feed_ids])`
- **See:** [article_service.py docs](./article_service_docs.md)

### `pop`
- **Occurrences:** 2
- **Context:** `article.pop("feed_id", None)`
- **See:** [article_service.py docs](./article_service_docs.md)

### `processed`
- **Occurrences:** 2
- **Context:** `"WHERE ca.processed = 1 AND ca.ai_status = 'success'",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `published_date`
- **Occurrences:** 6
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)


## Q

### `query`
- **Occurrences:** 6
- **Context:** `query = """`
- **See:** [article_service.py docs](./article_service_docs.md)

### `query_params`
- **Occurrences:** 9
- **Context:** `query_params = []`
- **See:** [article_service.py docs](./article_service_docs.md)

### `query_parts`
- **Occurrences:** 10
- **Context:** `query_parts = [`
- **See:** [article_service.py docs](./article_service_docs.md)


## R

### `raise`
- **Occurrences:** 5
- **Context:** `raise e`
- **See:** [article_service.py docs](./article_service_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `count_query = " ".join(query_parts).replace(`
- **See:** [article_service.py docs](./article_service_docs.md)

### `result`
- **Occurrences:** 2
- **Context:** `result = await sources_db.execute_query(query, fetch=True)`
- **See:** [article_service.py docs](./article_service_docs.md)

### `row`
- **Occurrences:** 3
- **Context:** `return [row.get("name", "") for row in result if row.get("name")]`
- **See:** [article_service.py docs](./article_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 12
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Service`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `Source`
- **Occurrences:** 6
- **Context:** `source: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `search`
- **Occurrences:** 3
- **Context:** `search: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `search_param`
- **Occurrences:** 3
- **Context:** `search_param = f"%{search}%"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `select`
- **Occurrences:** 12
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `self`
- **Occurrences:** 7
- **Context:** `self,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `service`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import tracking_db, sources_db`
- **See:** [article_service.py docs](./article_service_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import tracking_db, sources_db`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source`
- **Occurrences:** 6
- **Context:** `source: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_feeds`
- **Occurrences:** 3
- **Context:** `feed_ids_query = "SELECT id FROM source_feeds WHERE source_id = ?"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_id`
- **Occurrences:** 3
- **Context:** `feed_ids_query = "SELECT id FROM source_feeds WHERE source_id = ?"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_id_query`
- **Occurrences:** 2
- **Context:** `source_id_query = "SELECT id FROM sources WHERE name = ?"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_id_result`
- **Occurrences:** 4
- **Context:** `source_id_result = await sources_db.execute_query(source_id_query, (source,), fetch=True, fetch_one=...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_name`
- **Occurrences:** 8
- **Context:** `SELECT sf.id as feed_id, s.name as source_name`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_names`
- **Occurrences:** 3
- **Context:** `source_names = {}`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_query`
- **Occurrences:** 4
- **Context:** `source_query = f"""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `source_result`
- **Occurrences:** 3
- **Context:** `source_result = await sources_db.execute_query(source_query, (article["feed_id"],), fetch=True, fetc...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `sources`
- **Occurrences:** 5
- **Context:** `source_id_query = "SELECT id FROM sources WHERE name = ?"`
- **See:** [article_service.py docs](./article_service_docs.md)

### `sources_db`
- **Occurrences:** 6
- **Context:** `from services.db_service import tracking_db, sources_db`
- **See:** [article_service.py docs](./article_service_docs.md)

### `sources_result`
- **Occurrences:** 2
- **Context:** `sources_result = await sources_db.execute_query(source_query, tuple(feed_ids), fetch=True)`
- **See:** [article_service.py docs](./article_service_docs.md)

### `specific`
- **Occurrences:** 2
- **Context:** `"""Get a specific article by ID."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `status_code`
- **Occurrences:** 3
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching articles: {str(e)}")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `str`
- **Occurrences:** 10
- **Context:** `source: Optional[str] = None,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `structure`
- **Occurrences:** 1
- **Context:** `"""Service for managing article operations with the new database structure."""`
- **See:** [article_service.py docs](./article_service_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `"WHERE ca.processed = 1 AND ca.ai_status = 'success'",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `summary`
- **Occurrences:** 4
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)


## T

### `title`
- **Occurrences:** 4
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `total=total_count,`
- **See:** [article_service.py docs](./article_service_docs.md)

### `total_articles`
- **Occurrences:** 3
- **Context:** `total_articles = await tracking_db.execute_query(count_query, tuple(query_params), fetch=True, fetch...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `total_count`
- **Occurrences:** 4
- **Context:** `total_count = total_articles.get("COUNT(*)", 0) if total_articles else 0`
- **See:** [article_service.py docs](./article_service_docs.md)

### `total_pages`
- **Occurrences:** 4
- **Context:** `total_pages = (total_count + per_page - 1) // per_page if total_count > 0 else 0`
- **See:** [article_service.py docs](./article_service_docs.md)

### `tracking_db`
- **Occurrences:** 6
- **Context:** `from services.db_service import tracking_db, sources_db`
- **See:** [article_service.py docs](./article_service_docs.md)

### `try`
- **Occurrences:** 3
- **Context:** `try:`
- **See:** [article_service.py docs](./article_service_docs.md)

### `tuple`
- **Occurrences:** 3
- **Context:** `total_articles = await tracking_db.execute_query(count_query, tuple(query_params), fetch=True, fetch...`
- **See:** [article_service.py docs](./article_service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_service.py docs](./article_service_docs.md)


## U

### `Unknown`
- **Occurrences:** 3
- **Context:** `article["source_name"] = source_names.get(feed_id, "Unknown Source")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `unknown`
- **Occurrences:** 3
- **Context:** `article["source_name"] = source_names.get(feed_id, "Unknown Source")`
- **See:** [article_service.py docs](./article_service_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `"SELECT ca.id, ca.title, ca.url, ca.published_date, ca.summary, ca.feed_id",`
- **See:** [article_service.py docs](./article_service_docs.md)


## W

### `WHERE`
- **Occurrences:** 9
- **Context:** `"WHERE ca.processed = 1 AND ca.ai_status = 'success'",`
- **See:** [article_service.py docs](./article_service_docs.md)

### `where`
- **Occurrences:** 9
- **Context:** `"WHERE ca.processed = 1 AND ca.ai_status = 'success'",`
- **See:** [article_service.py docs](./article_service_docs.md)

