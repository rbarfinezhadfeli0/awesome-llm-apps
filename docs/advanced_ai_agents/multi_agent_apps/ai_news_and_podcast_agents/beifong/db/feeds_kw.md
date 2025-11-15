# feeds.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/feeds.py`

**Total Keywords:** 133


## .

### `.connection`
- **Occurrences:** 0
- **See:** [feeds.py docs](./feeds_docs.md)


## C

### `CASE`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `COUNT`
- **Occurrences:** 7
- **Context:** `SELECT COUNT(*) as count`
- **See:** [feeds.py docs](./feeds_docs.md)

### `case`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `categories`
- **Occurrences:** 1
- **Context:** `LEFT JOIN categories c ON sc.category_id = c.id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `category_id`
- **Occurrences:** 1
- **Context:** `LEFT JOIN categories c ON sc.category_id = c.id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `category_name`
- **Occurrences:** 1
- **Context:** `s.name as source_name, c.name as category_name`
- **See:** [feeds.py docs](./feeds_docs.md)

### `commit`
- **Occurrences:** 3
- **Context:** `conn.commit()`
- **See:** [feeds.py docs](./feeds_docs.md)

### `conn`
- **Occurrences:** 9
- **Context:** `with db_connection(tracking_db_path) as conn:`
- **See:** [feeds.py docs](./feeds_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `from .connection import db_connection, execute_query`
- **See:** [feeds.py docs](./feeds_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `(feed_id, source_id, entry_id, title, link, published_date, content, summary)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `count`
- **Occurrences:** 7
- **Context:** `SELECT COUNT(*) as count`
- **See:** [feeds.py docs](./feeds_docs.md)

### `count_active_feeds`
- **Occurrences:** 1
- **Context:** `def count_active_feeds(sources_db_path):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `crawl_attempts`
- **Occurrences:** 2
- **Context:** `e.crawl_attempts, e.entry_id as original_entry_id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `crawl_status`
- **Occurrences:** 9
- **Context:** `WHERE (e.crawl_status = 'pending' OR e.crawl_status = 'failed')`
- **See:** [feeds.py docs](./feeds_docs.md)

### `crawled_articles`
- **Occurrences:** 1
- **Context:** `SELECT 1 FROM crawled_articles ca WHERE ca.url = e.link`
- **See:** [feeds.py docs](./feeds_docs.md)

### `cursor`
- **Occurrences:** 10
- **Context:** `cursor = conn.cursor()`
- **See:** [feeds.py docs](./feeds_docs.md)


## D

### `DESC`
- **Occurrences:** 1
- **Context:** `ORDER BY e.published_date DESC`
- **See:** [feeds.py docs](./feeds_docs.md)

### `datetime`
- **Occurrences:** 4
- **Context:** `from datetime import datetime`
- **See:** [feeds.py docs](./feeds_docs.md)

### `db_connection`
- **Occurrences:** 4
- **Context:** `from .connection import db_connection, execute_query`
- **See:** [feeds.py docs](./feeds_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `desc`
- **Occurrences:** 1
- **Context:** `ORDER BY e.published_date DESC`
- **See:** [feeds.py docs](./feeds_docs.md)


## E

### `END`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `EXISTS`
- **Occurrences:** 1
- **Context:** `AND NOT EXISTS (`
- **See:** [feeds.py docs](./feeds_docs.md)

### `end`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `ensure_feed_tracking_exists`
- **Occurrences:** 1
- **Context:** `def ensure_feed_tracking_exists(tracking_db_path, feed_id, source_id, feed_url):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `entries`
- **Occurrences:** 6
- **Context:** `def store_feed_entries(tracking_db_path, feed_id, source_id, entries):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `entry`
- **Occurrences:** 7
- **Context:** `for entry in entries:`
- **See:** [feeds.py docs](./feeds_docs.md)

### `entry_hash`
- **Occurrences:** 3
- **Context:** `def update_feed_tracking(tracking_db_path, feed_id, etag, modified, entry_hash):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `entry_id`
- **Occurrences:** 3
- **Context:** `(feed_id, source_id, entry_id, title, link, published_date, content, summary)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `entry_ids`
- **Occurrences:** 6
- **Context:** `entry_ids = [e["id"] for e in entries]`
- **See:** [feeds.py docs](./feeds_docs.md)

### `etag`
- **Occurrences:** 2
- **Context:** `def update_feed_tracking(tracking_db_path, feed_id, etag, modified, entry_hash):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except sqlite3.IntegrityError:`
- **See:** [feeds.py docs](./feeds_docs.md)

### `execute`
- **Occurrences:** 3
- **Context:** `cursor.execute(`
- **See:** [feeds.py docs](./feeds_docs.md)

### `execute_query`
- **Occurrences:** 11
- **Context:** `from .connection import db_connection, execute_query`
- **See:** [feeds.py docs](./feeds_docs.md)

### `exists`
- **Occurrences:** 1
- **Context:** `AND NOT EXISTS (`
- **See:** [feeds.py docs](./feeds_docs.md)


## F

### `failed`
- **Occurrences:** 2
- **Context:** `WHERE (e.crawl_status = 'pending' OR e.crawl_status = 'failed')`
- **See:** [feeds.py docs](./feeds_docs.md)

### `failed_entries`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN crawl_status = 'failed' THEN 1 ELSE 0 END) as failed_entries`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feed`
- **Occurrences:** 4
- **Context:** `for feed in feeds:`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feed_entries`
- **Occurrences:** 5
- **Context:** `INSERT INTO feed_entries`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feed_id`
- **Occurrences:** 14
- **Context:** `def get_feed_tracking_info(tracking_db_path, feed_id):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feed_tracking`
- **Occurrences:** 4
- **Context:** `query = "SELECT * FROM feed_tracking WHERE feed_id = ?"`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feed_type`
- **Occurrences:** 3
- **Context:** `SELECT sf.id, sf.source_id, sf.feed_url, sf.feed_type, sf.last_crawled,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feed_url`
- **Occurrences:** 8
- **Context:** `SELECT sf.id, sf.source_id, sf.feed_url, sf.feed_type, sf.last_crawled,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `feeds`
- **Occurrences:** 2
- **Context:** `def update_tracking_info(tracking_db_path, feeds):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `fetch`
- **Occurrences:** 7
- **Context:** `return execute_query(sources_db_path, query, (limit, offset), fetch=True)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `fetch_one`
- **Occurrences:** 3
- **Context:** `result = execute_query(sources_db_path, query, fetch=True, fetch_one=True)`
- **See:** [feeds.py docs](./feeds_docs.md)


## G

### `get`
- **Occurrences:** 6
- **Context:** `entry.get("entry_id", ""),`
- **See:** [feeds.py docs](./feeds_docs.md)

### `get_active_feeds`
- **Occurrences:** 1
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `get_feed_sources_with_categories`
- **Occurrences:** 1
- **Context:** `def get_feed_sources_with_categories(sources_db_path):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `get_feed_stats`
- **Occurrences:** 1
- **Context:** `def get_feed_stats(tracking_db_path):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `get_feed_tracking_info`
- **Occurrences:** 1
- **Context:** `def get_feed_tracking_info(tracking_db_path, feed_id):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `get_uncrawled_entries`
- **Occurrences:** 1
- **Context:** `def get_uncrawled_entries(tracking_db_path, limit=20, max_attempts=3):`
- **See:** [feeds.py docs](./feeds_docs.md)


## I

### `IGNORE`
- **Occurrences:** 2
- **Context:** `INSERT OR IGNORE INTO feed_tracking`
- **See:** [feeds.py docs](./feeds_docs.md)

### `INSERT`
- **Occurrences:** 3
- **Context:** `INSERT INTO feed_entries`
- **See:** [feeds.py docs](./feeds_docs.md)

### `INTO`
- **Occurrences:** 3
- **Context:** `INSERT INTO feed_entries`
- **See:** [feeds.py docs](./feeds_docs.md)

### `IntegrityError`
- **Occurrences:** 1
- **Context:** `except sqlite3.IntegrityError:`
- **See:** [feeds.py docs](./feeds_docs.md)

### `ignore`
- **Occurrences:** 2
- **Context:** `INSERT OR IGNORE INTO feed_tracking`
- **See:** [feeds.py docs](./feeds_docs.md)

### `insert`
- **Occurrences:** 3
- **Context:** `INSERT INTO feed_entries`
- **See:** [feeds.py docs](./feeds_docs.md)

### `integrityerror`
- **Occurrences:** 1
- **Context:** `except sqlite3.IntegrityError:`
- **See:** [feeds.py docs](./feeds_docs.md)

### `into`
- **Occurrences:** 3
- **Context:** `INSERT INTO feed_entries`
- **See:** [feeds.py docs](./feeds_docs.md)

### `is_active`
- **Occurrences:** 8
- **Context:** `WHERE sf.is_active = 1 AND s.is_active = 1`
- **See:** [feeds.py docs](./feeds_docs.md)

### `isoformat`
- **Occurrences:** 2
- **Context:** `params = (datetime.now().isoformat(), etag, modified, entry_hash, feed_id)`
- **See:** [feeds.py docs](./feeds_docs.md)


## J

### `JOIN`
- **Occurrences:** 7
- **Context:** `JOIN sources s ON sf.source_id = s.id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `join`
- **Occurrences:** 7
- **Context:** `JOIN sources s ON sf.source_id = s.id`
- **See:** [feeds.py docs](./feeds_docs.md)


## L

### `LEFT`
- **Occurrences:** 2
- **Context:** `LEFT JOIN source_categories sc ON s.id = sc.source_id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `LIMIT`
- **Occurrences:** 7
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `last_crawled`
- **Occurrences:** 3
- **Context:** `SELECT sf.id, sf.source_id, sf.feed_url, sf.feed_type, sf.last_crawled,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `last_etag`
- **Occurrences:** 1
- **Context:** `SET last_processed = ?, last_etag = ?, last_modified = ?, entry_hash = ?`
- **See:** [feeds.py docs](./feeds_docs.md)

### `last_modified`
- **Occurrences:** 1
- **Context:** `SET last_processed = ?, last_etag = ?, last_modified = ?, entry_hash = ?`
- **See:** [feeds.py docs](./feeds_docs.md)

### `last_processed`
- **Occurrences:** 3
- **Context:** `SET last_processed = ?, last_etag = ?, last_modified = ?, entry_hash = ?`
- **See:** [feeds.py docs](./feeds_docs.md)

### `left`
- **Occurrences:** 2
- **Context:** `LEFT JOIN source_categories sc ON s.id = sc.source_id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `placeholders = ",".join(["?"] * len(entry_ids))`
- **See:** [feeds.py docs](./feeds_docs.md)

### `limit`
- **Occurrences:** 7
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `link`
- **Occurrences:** 6
- **Context:** `(feed_id, source_id, entry_id, title, link, published_date, content, summary)`
- **See:** [feeds.py docs](./feeds_docs.md)


## M

### `mark_entries_as_processing`
- **Occurrences:** 2
- **Context:** `mark_entries_as_processing(tracking_db_path, entry_ids)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `max_attempts`
- **Occurrences:** 2
- **Context:** `def get_uncrawled_entries(tracking_db_path, limit=20, max_attempts=3):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `modified`
- **Occurrences:** 2
- **Context:** `def update_feed_tracking(tracking_db_path, feed_id, etag, modified, entry_hash):`
- **See:** [feeds.py docs](./feeds_docs.md)


## N

### `NOT`
- **Occurrences:** 3
- **Context:** `AND e.link IS NOT NULL`
- **See:** [feeds.py docs](./feeds_docs.md)

### `name`
- **Occurrences:** 4
- **Context:** `s.name as source_name`
- **See:** [feeds.py docs](./feeds_docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `AND e.link IS NOT NULL`
- **See:** [feeds.py docs](./feeds_docs.md)

### `now`
- **Occurrences:** 2
- **Context:** `params = (datetime.now().isoformat(), etag, modified, entry_hash, feed_id)`
- **See:** [feeds.py docs](./feeds_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `ORDER`
- **Occurrences:** 1
- **Context:** `ORDER BY e.published_date DESC`
- **See:** [feeds.py docs](./feeds_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `ORDER BY e.published_date DESC`
- **See:** [feeds.py docs](./feeds_docs.md)

### `original_entry_id`
- **Occurrences:** 1
- **Context:** `e.crawl_attempts, e.entry_id as original_entry_id`
- **See:** [feeds.py docs](./feeds_docs.md)


## P

### `params`
- **Occurrences:** 2
- **Context:** `params = (datetime.now().isoformat(), etag, modified, entry_hash, feed_id)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [feeds.py docs](./feeds_docs.md)

### `pending`
- **Occurrences:** 3
- **Context:** `WHERE (e.crawl_status = 'pending' OR e.crawl_status = 'failed')`
- **See:** [feeds.py docs](./feeds_docs.md)

### `pending_entries`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `placeholders`
- **Occurrences:** 2
- **Context:** `placeholders = ",".join(["?"] * len(entry_ids))`
- **See:** [feeds.py docs](./feeds_docs.md)

### `processing`
- **Occurrences:** 3
- **Context:** `WHERE crawl_status = 'processing'`
- **See:** [feeds.py docs](./feeds_docs.md)

### `processing_entries`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN crawl_status = 'processing' THEN 1 ELSE 0 END) as processing_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `published_date`
- **Occurrences:** 4
- **Context:** `(feed_id, source_id, entry_id, title, link, published_date, content, summary)`
- **See:** [feeds.py docs](./feeds_docs.md)


## Q

### `query`
- **Occurrences:** 22
- **Context:** `query = """`
- **See:** [feeds.py docs](./feeds_docs.md)


## R

### `reset_stuck_entries`
- **Occurrences:** 2
- **Context:** `reset_stuck_entries(tracking_db_path)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `result`
- **Occurrences:** 3
- **Context:** `result = execute_query(sources_db_path, query, fetch=True, fetch_one=True)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `rowcount`
- **Occurrences:** 1
- **Context:** `return cursor.rowcount`
- **See:** [feeds.py docs](./feeds_docs.md)


## S

### `SELECT`
- **Occurrences:** 8
- **Context:** `SELECT sf.id, sf.source_id, sf.feed_url, sf.feed_type, sf.last_crawled,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `SET`
- **Occurrences:** 3
- **Context:** `SET last_processed = ?, last_etag = ?, last_modified = ?, entry_hash = ?`
- **See:** [feeds.py docs](./feeds_docs.md)

### `SUM`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `select`
- **Occurrences:** 8
- **Context:** `SELECT sf.id, sf.source_id, sf.feed_url, sf.feed_type, sf.last_crawled,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `set`
- **Occurrences:** 3
- **Context:** `SET last_processed = ?, last_etag = ?, last_modified = ?, entry_hash = ?`
- **See:** [feeds.py docs](./feeds_docs.md)

### `source_categories`
- **Occurrences:** 1
- **Context:** `LEFT JOIN source_categories sc ON s.id = sc.source_id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `source_feeds`
- **Occurrences:** 4
- **Context:** `FROM source_feeds sf`
- **See:** [feeds.py docs](./feeds_docs.md)

### `source_id`
- **Occurrences:** 17
- **Context:** `SELECT sf.id, sf.source_id, sf.feed_url, sf.feed_type, sf.last_crawled,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `source_name`
- **Occurrences:** 3
- **Context:** `s.name as source_name`
- **See:** [feeds.py docs](./feeds_docs.md)

### `sources`
- **Occurrences:** 4
- **Context:** `JOIN sources s ON sf.source_id = s.id`
- **See:** [feeds.py docs](./feeds_docs.md)

### `sources_db_path`
- **Occurrences:** 7
- **Context:** `def get_active_feeds(sources_db_path, limit=None, offset=0):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `sqlite3`
- **Occurrences:** 2
- **Context:** `import sqlite3`
- **See:** [feeds.py docs](./feeds_docs.md)

### `store_feed_entries`
- **Occurrences:** 1
- **Context:** `def store_feed_entries(tracking_db_path, feed_id, source_id, entries):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN crawl_status = 'success' THEN 1 ELSE 0 END) as success_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `success_entries`
- **Occurrences:** 1
- **Context:** `SUM(CASE WHEN crawl_status = 'success' THEN 1 ELSE 0 END) as success_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `sum`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `summary`
- **Occurrences:** 2
- **Context:** `(feed_id, source_id, entry_id, title, link, published_date, content, summary)`
- **See:** [feeds.py docs](./feeds_docs.md)


## T

### `THEN`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `then`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `title`
- **Occurrences:** 3
- **Context:** `(feed_id, source_id, entry_id, title, link, published_date, content, summary)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `total_entries`
- **Occurrences:** 1
- **Context:** `COUNT(*) as total_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `tracking_db_path`
- **Occurrences:** 20
- **Context:** `def get_feed_tracking_info(tracking_db_path, feed_id):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [feeds.py docs](./feeds_docs.md)


## U

### `UPDATE`
- **Occurrences:** 3
- **Context:** `UPDATE feed_tracking`
- **See:** [feeds.py docs](./feeds_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `UPDATE feed_tracking`
- **See:** [feeds.py docs](./feeds_docs.md)

### `update_feed_tracking`
- **Occurrences:** 1
- **Context:** `def update_feed_tracking(tracking_db_path, feed_id, etag, modified, entry_hash):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `update_tracking_info`
- **Occurrences:** 1
- **Context:** `def update_tracking_info(tracking_db_path, feeds):`
- **See:** [feeds.py docs](./feeds_docs.md)

### `url`
- **Occurrences:** 1
- **Context:** `SELECT 1 FROM crawled_articles ca WHERE ca.url = e.link`
- **See:** [feeds.py docs](./feeds_docs.md)


## V

### `VALUES`
- **Occurrences:** 3
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [feeds.py docs](./feeds_docs.md)

### `values`
- **Occurrences:** 3
- **Context:** `VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
- **See:** [feeds.py docs](./feeds_docs.md)


## W

### `WHEN`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `WHERE`
- **Occurrences:** 10
- **Context:** `WHERE sf.is_active = 1 AND s.is_active = 1`
- **See:** [feeds.py docs](./feeds_docs.md)

### `when`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN crawl_status = 'pending' THEN 1 ELSE 0 END) as pending_entries,`
- **See:** [feeds.py docs](./feeds_docs.md)

### `where`
- **Occurrences:** 10
- **Context:** `WHERE sf.is_active = 1 AND s.is_active = 1`
- **See:** [feeds.py docs](./feeds_docs.md)

