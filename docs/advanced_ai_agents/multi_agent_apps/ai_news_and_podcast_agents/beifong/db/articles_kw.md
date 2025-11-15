# articles.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/articles.py`

**Total Keywords:** 155


## .

### `.connection`
- **Occurrences:** 0
- **See:** [articles.py docs](./articles_docs.md)


## A

### `ai_attempts`
- **Occurrences:** 6
- **Context:** `SELECT id, entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata, ai_attem...`
- **See:** [articles.py docs](./articles_docs.md)

### `ai_error`
- **Occurrences:** 2
- **Context:** `SET ai_status = 'error', ai_error = ?`
- **See:** [articles.py docs](./articles_docs.md)

### `ai_status`
- **Occurrences:** 17
- **Context:** `WHERE (ai_status = 'pending' OR ai_status = 'error')`
- **See:** [articles.py docs](./articles_docs.md)

### `append`
- **Occurrences:** 8
- **Context:** `query_parts.append("AND ca.published_date >= ?")`
- **See:** [articles.py docs](./articles_docs.md)

### `article`
- **Occurrences:** 13
- **Context:** `for article in articles:`
- **See:** [articles.py docs](./articles_docs.md)

### `article_categories`
- **Occurrences:** 5
- **Context:** `DELETE FROM article_categories`
- **See:** [articles.py docs](./articles_docs.md)

### `article_count`
- **Occurrences:** 2
- **Context:** `SELECT category_name, COUNT(*) as article_count`
- **See:** [articles.py docs](./articles_docs.md)

### `article_id`
- **Occurrences:** 18
- **Context:** `def save_article_categories(tracking_db_path, article_id, categories):`
- **See:** [articles.py docs](./articles_docs.md)

### `article_ids`
- **Occurrences:** 6
- **Context:** `article_ids = [a["id"] for a in articles]`
- **See:** [articles.py docs](./articles_docs.md)

### `articles`
- **Occurrences:** 5
- **Context:** `articles = execute_query(tracking_db_path, query, (max_attempts, limit), fetch=True)`
- **See:** [articles.py docs](./articles_docs.md)


## C

### `CASE`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `COUNT`
- **Occurrences:** 5
- **Context:** `count = 0`
- **See:** [articles.py docs](./articles_docs.md)

### `case`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `categories`
- **Occurrences:** 16
- **Context:** `def save_article_categories(tracking_db_path, article_id, categories):`
- **See:** [articles.py docs](./articles_docs.md)

### `category`
- **Occurrences:** 4
- **Context:** `for category in categories:`
- **See:** [articles.py docs](./articles_docs.md)

### `category_name`
- **Occurrences:** 6
- **Context:** `INSERT INTO article_categories (article_id, category_name)`
- **See:** [articles.py docs](./articles_docs.md)

### `commit`
- **Occurrences:** 4
- **Context:** `conn.commit()`
- **See:** [articles.py docs](./articles_docs.md)

### `conn`
- **Occurrences:** 10
- **Context:** `with db_connection(tracking_db_path) as conn:`
- **See:** [articles.py docs](./articles_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `from .connection import db_connection, execute_query`
- **See:** [articles.py docs](./articles_docs.md)

### `content`
- **Occurrences:** 4
- **Context:** `SET summary = ?, content = ?, processed = 1, ai_status = 'success'`
- **See:** [articles.py docs](./articles_docs.md)

### `count`
- **Occurrences:** 5
- **Context:** `count = 0`
- **See:** [articles.py docs](./articles_docs.md)

### `crawl_attempts`
- **Occurrences:** 2
- **Context:** `SET crawl_attempts = crawl_attempts + 1, crawl_status = ?`
- **See:** [articles.py docs](./articles_docs.md)

### `crawl_status`
- **Occurrences:** 1
- **Context:** `SET crawl_attempts = crawl_attempts + 1, crawl_status = ?`
- **See:** [articles.py docs](./articles_docs.md)

### `crawled_articles`
- **Occurrences:** 13
- **Context:** `INSERT INTO crawled_articles`
- **See:** [articles.py docs](./articles_docs.md)

### `crawled_date`
- **Occurrences:** 1
- **Context:** `ai_attempts, crawled_date, processed`
- **See:** [articles.py docs](./articles_docs.md)

### `cursor`
- **Occurrences:** 15
- **Context:** `cursor = conn.cursor()`
- **See:** [articles.py docs](./articles_docs.md)


## D

### `DELETE`
- **Occurrences:** 1
- **Context:** `DELETE FROM article_categories`
- **See:** [articles.py docs](./articles_docs.md)

### `DESC`
- **Occurrences:** 5
- **Context:** `ORDER BY published_date DESC`
- **See:** [articles.py docs](./articles_docs.md)

### `datetime`
- **Occurrences:** 3
- **Context:** `from datetime import datetime`
- **See:** [articles.py docs](./articles_docs.md)

### `db_connection`
- **Occurrences:** 4
- **Context:** `from .connection import db_connection, execute_query`
- **See:** [articles.py docs](./articles_docs.md)

### `def`
- **Occurrences:** 14
- **Context:** `def store_crawled_article(tracking_db_path, entry, raw_content, metadata):`
- **See:** [articles.py docs](./articles_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `DELETE FROM article_categories`
- **See:** [articles.py docs](./articles_docs.md)

### `desc`
- **Occurrences:** 5
- **Context:** `ORDER BY published_date DESC`
- **See:** [articles.py docs](./articles_docs.md)

### `dumps`
- **Occurrences:** 1
- **Context:** `metadata_json = json.dumps(metadata)`
- **See:** [articles.py docs](./articles_docs.md)


## E

### `END`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `Exception`
- **Occurrences:** 2
- **Context:** `except Exception:`
- **See:** [articles.py docs](./articles_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif isinstance(results["categories"], list):`
- **See:** [articles.py docs](./articles_docs.md)

### `end`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `end_date`
- **Occurrences:** 3
- **Context:** `def get_articles_by_date_range(tracking_db_path, start_date=None, end_date=None, limit=None, offset=...`
- **See:** [articles.py docs](./articles_docs.md)

### `entry`
- **Occurrences:** 7
- **Context:** `def store_crawled_article(tracking_db_path, entry, raw_content, metadata):`
- **See:** [articles.py docs](./articles_docs.md)

### `entry_id`
- **Occurrences:** 5
- **Context:** `(entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata)`
- **See:** [articles.py docs](./articles_docs.md)

### `error`
- **Occurrences:** 3
- **Context:** `WHERE (ai_status = 'pending' OR ai_status = 'error')`
- **See:** [articles.py docs](./articles_docs.md)

### `error_articles`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN ai_status = 'error' THEN 1 ELSE 0 END) as error_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `error_message`
- **Occurrences:** 2
- **Context:** `def update_article_status(tracking_db_path, article_id, results=None, success=False, error_message=N...`
- **See:** [articles.py docs](./articles_docs.md)

### `except`
- **Occurrences:** 5
- **Context:** `except Exception:`
- **See:** [articles.py docs](./articles_docs.md)

### `exception`
- **Occurrences:** 2
- **Context:** `except Exception:`
- **See:** [articles.py docs](./articles_docs.md)

### `execute`
- **Occurrences:** 7
- **Context:** `cursor.execute(query, article_ids)`
- **See:** [articles.py docs](./articles_docs.md)

### `execute_query`
- **Occurrences:** 12
- **Context:** `from .connection import db_connection, execute_query`
- **See:** [articles.py docs](./articles_docs.md)


## F

### `failed`
- **Occurrences:** 2
- **Context:** `SET ai_status = 'failed'`
- **See:** [articles.py docs](./articles_docs.md)

### `failed_articles`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN ai_status = 'failed' THEN 1 ELSE 0 END) as failed_articles`
- **See:** [articles.py docs](./articles_docs.md)

### `feed_entries`
- **Occurrences:** 1
- **Context:** `UPDATE feed_entries`
- **See:** [articles.py docs](./articles_docs.md)

### `feed_id`
- **Occurrences:** 8
- **Context:** `(entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata)`
- **See:** [articles.py docs](./articles_docs.md)

### `feed_tracking`
- **Occurrences:** 1
- **Context:** `LEFT JOIN feed_tracking ft ON ca.feed_id = ft.feed_id`
- **See:** [articles.py docs](./articles_docs.md)

### `feed_url`
- **Occurrences:** 1
- **Context:** `ft.feed_url, s.name as source_name`
- **See:** [articles.py docs](./articles_docs.md)

### `fetch`
- **Occurrences:** 8
- **Context:** `articles = execute_query(tracking_db_path, query, (max_attempts, limit), fetch=True)`
- **See:** [articles.py docs](./articles_docs.md)

### `fetch_one`
- **Occurrences:** 2
- **Context:** `article = execute_query(tracking_db_path, query, (article_id,), fetch=True, fetch_one=True)`
- **See:** [articles.py docs](./articles_docs.md)


## G

### `GROUP`
- **Occurrences:** 1
- **Context:** `GROUP BY category_name`
- **See:** [articles.py docs](./articles_docs.md)

### `get`
- **Occurrences:** 9
- **Context:** `entry.get("source_id"),`
- **See:** [articles.py docs](./articles_docs.md)

### `get_article_by_id`
- **Occurrences:** 1
- **Context:** `def get_article_by_id(tracking_db_path, article_id):`
- **See:** [articles.py docs](./articles_docs.md)

### `get_article_categories`
- **Occurrences:** 2
- **Context:** `def get_article_categories(tracking_db_path, article_id):`
- **See:** [articles.py docs](./articles_docs.md)

### `get_article_stats`
- **Occurrences:** 1
- **Context:** `def get_article_stats(tracking_db_path):`
- **See:** [articles.py docs](./articles_docs.md)

### `get_articles_by_category`
- **Occurrences:** 1
- **Context:** `def get_articles_by_category(tracking_db_path, category, limit=20, offset=0):`
- **See:** [articles.py docs](./articles_docs.md)

### `get_articles_by_date_range`
- **Occurrences:** 1
- **Context:** `def get_articles_by_date_range(tracking_db_path, start_date=None, end_date=None, limit=None, offset=...`
- **See:** [articles.py docs](./articles_docs.md)

### `get_articles_with_source_info`
- **Occurrences:** 1
- **Context:** `def get_articles_with_source_info(tracking_db_path, limit=20, offset=0):`
- **See:** [articles.py docs](./articles_docs.md)

### `get_categories_with_counts`
- **Occurrences:** 1
- **Context:** `def get_categories_with_counts(tracking_db_path, limit=20):`
- **See:** [articles.py docs](./articles_docs.md)

### `get_unprocessed_articles`
- **Occurrences:** 1
- **Context:** `def get_unprocessed_articles(tracking_db_path, limit=5, max_attempts=1):`
- **See:** [articles.py docs](./articles_docs.md)

### `group`
- **Occurrences:** 1
- **Context:** `GROUP BY category_name`
- **See:** [articles.py docs](./articles_docs.md)


## I

### `INSERT`
- **Occurrences:** 2
- **Context:** `INSERT INTO crawled_articles`
- **See:** [articles.py docs](./articles_docs.md)

### `INTO`
- **Occurrences:** 2
- **Context:** `INSERT INTO crawled_articles`
- **See:** [articles.py docs](./articles_docs.md)

### `insert`
- **Occurrences:** 2
- **Context:** `INSERT INTO crawled_articles`
- **See:** [articles.py docs](./articles_docs.md)

### `into`
- **Occurrences:** 2
- **Context:** `INSERT INTO crawled_articles`
- **See:** [articles.py docs](./articles_docs.md)

### `isinstance`
- **Occurrences:** 2
- **Context:** `if isinstance(results["categories"], str):`
- **See:** [articles.py docs](./articles_docs.md)

### `isoformat`
- **Occurrences:** 1
- **Context:** `entry.get("published_date", datetime.now().isoformat()),`
- **See:** [articles.py docs](./articles_docs.md)


## J

### `JOIN`
- **Occurrences:** 6
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [articles.py docs](./articles_docs.md)

### `JSONDecodeError`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [articles.py docs](./articles_docs.md)

### `join`
- **Occurrences:** 6
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [articles.py docs](./articles_docs.md)

### `json`
- **Occurrences:** 8
- **Context:** `import json`
- **See:** [articles.py docs](./articles_docs.md)

### `jsondecodeerror`
- **Occurrences:** 3
- **Context:** `except json.JSONDecodeError:`
- **See:** [articles.py docs](./articles_docs.md)


## L

### `LEFT`
- **Occurrences:** 3
- **Context:** `LEFT JOIN feed_tracking ft ON ca.feed_id = ft.feed_id`
- **See:** [articles.py docs](./articles_docs.md)

### `LIMIT`
- **Occurrences:** 16
- **Context:** `def get_unprocessed_articles(tracking_db_path, limit=5, max_attempts=1):`
- **See:** [articles.py docs](./articles_docs.md)

### `left`
- **Occurrences:** 3
- **Context:** `LEFT JOIN feed_tracking ft ON ca.feed_id = ft.feed_id`
- **See:** [articles.py docs](./articles_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [articles.py docs](./articles_docs.md)

### `limit`
- **Occurrences:** 16
- **Context:** `def get_unprocessed_articles(tracking_db_path, limit=5, max_attempts=1):`
- **See:** [articles.py docs](./articles_docs.md)

### `link`
- **Occurrences:** 1
- **Context:** `entry.get("link", ""),`
- **See:** [articles.py docs](./articles_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `elif isinstance(results["categories"], list):`
- **See:** [articles.py docs](./articles_docs.md)

### `loads`
- **Occurrences:** 3
- **Context:** `article["metadata"] = json.loads(article["metadata"])`
- **See:** [articles.py docs](./articles_docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `(article_id, category.lower().strip()),`
- **See:** [articles.py docs](./articles_docs.md)


## M

### `mark_articles_as_processing`
- **Occurrences:** 2
- **Context:** `mark_articles_as_processing(tracking_db_path, article_ids)`
- **See:** [articles.py docs](./articles_docs.md)

### `max_attempts`
- **Occurrences:** 2
- **Context:** `def get_unprocessed_articles(tracking_db_path, limit=5, max_attempts=1):`
- **See:** [articles.py docs](./articles_docs.md)

### `metadata`
- **Occurrences:** 13
- **Context:** `def store_crawled_article(tracking_db_path, entry, raw_content, metadata):`
- **See:** [articles.py docs](./articles_docs.md)

### `metadata_json`
- **Occurrences:** 2
- **Context:** `metadata_json = json.dumps(metadata)`
- **See:** [articles.py docs](./articles_docs.md)


## N

### `name`
- **Occurrences:** 1
- **Context:** `ft.feed_url, s.name as source_name`
- **See:** [articles.py docs](./articles_docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `if not article_ids:`
- **See:** [articles.py docs](./articles_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `entry.get("published_date", datetime.now().isoformat()),`
- **See:** [articles.py docs](./articles_docs.md)


## O

### `OFFSET`
- **Occurrences:** 9
- **Context:** `def get_articles_by_date_range(tracking_db_path, start_date=None, end_date=None, limit=None, offset=...`
- **See:** [articles.py docs](./articles_docs.md)

### `ORDER`
- **Occurrences:** 5
- **Context:** `ORDER BY published_date DESC`
- **See:** [articles.py docs](./articles_docs.md)

### `offset`
- **Occurrences:** 9
- **Context:** `def get_articles_by_date_range(tracking_db_path, start_date=None, end_date=None, limit=None, offset=...`
- **See:** [articles.py docs](./articles_docs.md)

### `order`
- **Occurrences:** 5
- **Context:** `ORDER BY published_date DESC`
- **See:** [articles.py docs](./articles_docs.md)


## P

### `params`
- **Occurrences:** 2
- **Context:** `params = (`
- **See:** [articles.py docs](./articles_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [articles.py docs](./articles_docs.md)

### `pending`
- **Occurrences:** 3
- **Context:** `WHERE (ai_status = 'pending' OR ai_status = 'error')`
- **See:** [articles.py docs](./articles_docs.md)

### `pending_articles`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN ai_status = 'pending' THEN 1 ELSE 0 END) as pending_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `placeholders`
- **Occurrences:** 2
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [articles.py docs](./articles_docs.md)

### `processed`
- **Occurrences:** 7
- **Context:** `AND processed = 0`
- **See:** [articles.py docs](./articles_docs.md)

### `processed_articles`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `processing`
- **Occurrences:** 3
- **Context:** `WHERE ai_status = 'processing'`
- **See:** [articles.py docs](./articles_docs.md)

### `processing_articles`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN ai_status = 'processing' THEN 1 ELSE 0 END) as processing_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `published_date`
- **Occurrences:** 13
- **Context:** `(entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata)`
- **See:** [articles.py docs](./articles_docs.md)


## Q

### `query`
- **Occurrences:** 24
- **Context:** `query = """`
- **See:** [articles.py docs](./articles_docs.md)

### `query_params`
- **Occurrences:** 6
- **Context:** `query_params = []`
- **See:** [articles.py docs](./articles_docs.md)

### `query_parts`
- **Occurrences:** 6
- **Context:** `query_parts = [`
- **See:** [articles.py docs](./articles_docs.md)


## R

### `raw_content`
- **Occurrences:** 5
- **Context:** `def store_crawled_article(tracking_db_path, entry, raw_content, metadata):`
- **See:** [articles.py docs](./articles_docs.md)

### `reset_stuck_articles`
- **Occurrences:** 2
- **Context:** `reset_stuck_articles(tracking_db_path)`
- **See:** [articles.py docs](./articles_docs.md)

### `results`
- **Occurrences:** 12
- **Context:** `results = execute_query(tracking_db_path, query, (article_id,), fetch=True)`
- **See:** [articles.py docs](./articles_docs.md)

### `row`
- **Occurrences:** 2
- **Context:** `return [row["category_name"] for row in results]`
- **See:** [articles.py docs](./articles_docs.md)

### `rowcount`
- **Occurrences:** 2
- **Context:** `return cursor.rowcount`
- **See:** [articles.py docs](./articles_docs.md)


## S

### `SELECT`
- **Occurrences:** 8
- **Context:** `SELECT id, entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata, ai_attem...`
- **See:** [articles.py docs](./articles_docs.md)

### `SET`
- **Occurrences:** 7
- **Context:** `SET crawl_attempts = crawl_attempts + 1, crawl_status = ?`
- **See:** [articles.py docs](./articles_docs.md)

### `SUM`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `save_article_categories`
- **Occurrences:** 2
- **Context:** `def save_article_categories(tracking_db_path, article_id, categories):`
- **See:** [articles.py docs](./articles_docs.md)

### `select`
- **Occurrences:** 8
- **Context:** `SELECT id, entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata, ai_attem...`
- **See:** [articles.py docs](./articles_docs.md)

### `set`
- **Occurrences:** 7
- **Context:** `SET crawl_attempts = crawl_attempts + 1, crawl_status = ?`
- **See:** [articles.py docs](./articles_docs.md)

### `source_feeds`
- **Occurrences:** 1
- **Context:** `LEFT JOIN source_feeds sf ON ca.feed_id = sf.id`
- **See:** [articles.py docs](./articles_docs.md)

### `source_id`
- **Occurrences:** 6
- **Context:** `(entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata)`
- **See:** [articles.py docs](./articles_docs.md)

### `source_name`
- **Occurrences:** 1
- **Context:** `ft.feed_url, s.name as source_name`
- **See:** [articles.py docs](./articles_docs.md)

### `sources`
- **Occurrences:** 1
- **Context:** `LEFT JOIN sources s ON sf.source_id = s.id`
- **See:** [articles.py docs](./articles_docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `categories = [c.strip() for c in results["categories"].split(",") if c.strip()]`
- **See:** [articles.py docs](./articles_docs.md)

### `start_date`
- **Occurrences:** 3
- **Context:** `def get_articles_by_date_range(tracking_db_path, start_date=None, end_date=None, limit=None, offset=...`
- **See:** [articles.py docs](./articles_docs.md)

### `status`
- **Occurrences:** 2
- **Context:** `def update_entry_status(tracking_db_path, entry_id, status):`
- **See:** [articles.py docs](./articles_docs.md)

### `store_crawled_article`
- **Occurrences:** 1
- **Context:** `def store_crawled_article(tracking_db_path, entry, raw_content, metadata):`
- **See:** [articles.py docs](./articles_docs.md)

### `str`
- **Occurrences:** 1
- **Context:** `if isinstance(results["categories"], str):`
- **See:** [articles.py docs](./articles_docs.md)

### `strip`
- **Occurrences:** 3
- **Context:** `(article_id, category.lower().strip()),`
- **See:** [articles.py docs](./articles_docs.md)

### `success`
- **Occurrences:** 7
- **Context:** `def update_article_status(tracking_db_path, article_id, results=None, success=False, error_message=N...`
- **See:** [articles.py docs](./articles_docs.md)

### `success_articles`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN ai_status = 'success' THEN 1 ELSE 0 END) as success_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `sum`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `summary`
- **Occurrences:** 6
- **Context:** `SET summary = ?, content = ?, processed = 1, ai_status = 'success'`
- **See:** [articles.py docs](./articles_docs.md)


## T

### `THEN`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `then`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `title`
- **Occurrences:** 7
- **Context:** `(entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata)`
- **See:** [articles.py docs](./articles_docs.md)

### `total_articles`
- **Occurrences:** 1
- **Context:** `COUNT(*) as total_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `tracking_db_path`
- **Occurrences:** 32
- **Context:** `def store_crawled_article(tracking_db_path, entry, raw_content, metadata):`
- **See:** [articles.py docs](./articles_docs.md)

### `try`
- **Occurrences:** 5
- **Context:** `try:`
- **See:** [articles.py docs](./articles_docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `return execute_query(tracking_db_path, query, tuple(query_params), fetch=True)`
- **See:** [articles.py docs](./articles_docs.md)


## U

### `UPDATE`
- **Occurrences:** 7
- **Context:** `UPDATE feed_entries`
- **See:** [articles.py docs](./articles_docs.md)

### `update`
- **Occurrences:** 7
- **Context:** `UPDATE feed_entries`
- **See:** [articles.py docs](./articles_docs.md)

### `update_article_status`
- **Occurrences:** 1
- **Context:** `def update_article_status(tracking_db_path, article_id, results=None, success=False, error_message=N...`
- **See:** [articles.py docs](./articles_docs.md)

### `update_entry_status`
- **Occurrences:** 1
- **Context:** `def update_entry_status(tracking_db_path, entry_id, status):`
- **See:** [articles.py docs](./articles_docs.md)

### `url`
- **Occurrences:** 6
- **Context:** `(entry_id, source_id, feed_id, title, url, published_date, raw_content, metadata)`
- **See:** [articles.py docs](./articles_docs.md)


## V

### `VALUES`
- **Occurrences:** 2
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [articles.py docs](./articles_docs.md)

### `values`
- **Occurrences:** 2
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [articles.py docs](./articles_docs.md)


## W

### `WHEN`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `WHERE`
- **Occurrences:** 14
- **Context:** `WHERE id = ?`
- **See:** [articles.py docs](./articles_docs.md)

### `when`
- **Occurrences:** 6
- **Context:** `SUM(CASE WHEN processed = 1 THEN 1 ELSE 0 END) as processed_articles,`
- **See:** [articles.py docs](./articles_docs.md)

### `where`
- **Occurrences:** 14
- **Context:** `WHERE id = ?`
- **See:** [articles.py docs](./articles_docs.md)

