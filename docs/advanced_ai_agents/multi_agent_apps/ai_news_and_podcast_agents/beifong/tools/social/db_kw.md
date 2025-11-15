# db.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social/db.py`

**Total Keywords:** 137


## A

### `analysis`
- **Occurrences:** 8
- **Context:** `for analysis in analysis_results:`
- **See:** [db.py docs](./db_docs.md)

### `analysis_by_id`
- **Occurrences:** 4
- **Context:** `analysis_by_id = {}`
- **See:** [db.py docs](./db_docs.md)

### `analysis_reasoning`
- **Occurrences:** 2
- **Context:** `analysis_reasoning TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `analysis_results`
- **Occurrences:** 3
- **Context:** `def update_posts_with_analysis(conn, post_ids, analysis_results):`
- **See:** [db.py docs](./db_docs.md)


## B

### `BOOLEAN`
- **Occurrences:** 1
- **Context:** `is_ad BOOLEAN,`
- **See:** [db.py docs](./db_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `needs_analysis = bool(data.get("post_text"))`
- **See:** [db.py docs](./db_docs.md)

### `boolean`
- **Occurrences:** 1
- **Context:** `is_ad BOOLEAN,`
- **See:** [db.py docs](./db_docs.md)


## C

### `CREATE`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `categories`
- **Occurrences:** 9
- **Context:** `categories TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `changes`
- **Occurrences:** 5
- **Context:** `changes = {}`
- **See:** [db.py docs](./db_docs.md)

### `check_and_store_post`
- **Occurrences:** 1
- **Context:** `def check_and_store_post(conn, post_data):`
- **See:** [db.py docs](./db_docs.md)

### `columns`
- **Occurrences:** 2
- **Context:** `columns = ", ".join(data.keys())`
- **See:** [db.py docs](./db_docs.md)

### `commit`
- **Occurrences:** 4
- **Context:** `conn.commit()`
- **See:** [db.py docs](./db_docs.md)

### `conn`
- **Occurrences:** 25
- **Context:** `conn = sqlite3.connect(db_file)`
- **See:** [db.py docs](./db_docs.md)

### `connect`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(db_file)`
- **See:** [db.py docs](./db_docs.md)

### `copy`
- **Occurrences:** 1
- **Context:** `data = post_data.copy()`
- **See:** [db.py docs](./db_docs.md)

### `count_str`
- **Occurrences:** 15
- **Context:** `def parse_engagement_count(count_str):`
- **See:** [db.py docs](./db_docs.md)

### `create`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `create_connection`
- **Occurrences:** 1
- **Context:** `def create_connection(db_file="x_posts.db"):`
- **See:** [db.py docs](./db_docs.md)

### `create_posts_table`
- **Occurrences:** 2
- **Context:** `create_posts_table = """`
- **See:** [db.py docs](./db_docs.md)

### `created_at`
- **Occurrences:** 1
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db.py docs](./db_docs.md)

### `current_timestamp`
- **Occurrences:** 4
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db.py docs](./db_docs.md)

### `cursor`
- **Occurrences:** 4
- **Context:** `cursor = conn.cursor()`
- **See:** [db.py docs](./db_docs.md)


## D

### `DEFAULT`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db.py docs](./db_docs.md)

### `data`
- **Occurrences:** 28
- **Context:** `data = post_data.copy()`
- **See:** [db.py docs](./db_docs.md)

### `db_file`
- **Occurrences:** 2
- **Context:** `def create_connection(db_file="x_posts.db"):`
- **See:** [db.py docs](./db_docs.md)

### `def`
- **Occurrences:** 9
- **Context:** `def create_connection(db_file="x_posts.db"):`
- **See:** [db.py docs](./db_docs.md)

### `default`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db.py docs](./db_docs.md)

### `dumps`
- **Occurrences:** 5
- **Context:** `data["media"] = json.dumps(data["media"])`
- **See:** [db.py docs](./db_docs.md)


## E

### `EXISTS`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `elif`
- **Occurrences:** 2
- **Context:** `elif "M" in count_str:`
- **See:** [db.py docs](./db_docs.md)

### `engagement_bookmark_count`
- **Occurrences:** 3
- **Context:** `engagement_bookmark_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `engagement_like_count`
- **Occurrences:** 3
- **Context:** `engagement_like_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `engagement_reply_count`
- **Occurrences:** 3
- **Context:** `engagement_reply_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `engagement_retweet_count`
- **Occurrences:** 3
- **Context:** `engagement_retweet_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `engagement_view_count`
- **Occurrences:** 3
- **Context:** `engagement_view_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError):`
- **See:** [db.py docs](./db_docs.md)

### `execute`
- **Occurrences:** 9
- **Context:** `conn.execute(create_posts_table)`
- **See:** [db.py docs](./db_docs.md)

### `existing_post`
- **Occurrences:** 7
- **Context:** `existing_post = get_post(conn, post_id)`
- **See:** [db.py docs](./db_docs.md)

### `exists`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)


## F

### `fetchone`
- **Occurrences:** 1
- **Context:** `return cursor.fetchone()`
- **See:** [db.py docs](./db_docs.md)

### `float`
- **Occurrences:** 1
- **Context:** `return int(float(count_str) * multiplier)`
- **See:** [db.py docs](./db_docs.md)


## G

### `get`
- **Occurrences:** 8
- **Context:** `post_id = post_data.get("post_id")`
- **See:** [db.py docs](./db_docs.md)

### `get_post`
- **Occurrences:** 2
- **Context:** `def get_post(conn, post_id):`
- **See:** [db.py docs](./db_docs.md)


## I

### `INDEX`
- **Occurrences:** 4
- **Context:** `conn.execute("CREATE INDEX IF NOT EXISTS idx_posts_platform ON posts(platform)")`
- **See:** [db.py docs](./db_docs.md)

### `INSERT`
- **Occurrences:** 1
- **Context:** `sql = f"INSERT INTO posts ({columns}) VALUES ({placeholders})"`
- **See:** [db.py docs](./db_docs.md)

### `INTEGER`
- **Occurrences:** 6
- **Context:** `engagement_reply_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `INTO`
- **Occurrences:** 1
- **Context:** `sql = f"INSERT INTO posts ({columns}) VALUES ({placeholders})"`
- **See:** [db.py docs](./db_docs.md)

### `idx_posts_platform`
- **Occurrences:** 1
- **Context:** `conn.execute("CREATE INDEX IF NOT EXISTS idx_posts_platform ON posts(platform)")`
- **See:** [db.py docs](./db_docs.md)

### `idx_posts_post_timestamp`
- **Occurrences:** 1
- **Context:** `conn.execute("CREATE INDEX IF NOT EXISTS idx_posts_post_timestamp ON posts(post_timestamp)")`
- **See:** [db.py docs](./db_docs.md)

### `idx_posts_sentiment`
- **Occurrences:** 1
- **Context:** `conn.execute("CREATE INDEX IF NOT EXISTS idx_posts_sentiment ON posts(sentiment)")`
- **See:** [db.py docs](./db_docs.md)

### `idx_posts_user_handle`
- **Occurrences:** 1
- **Context:** `conn.execute("CREATE INDEX IF NOT EXISTS idx_posts_user_handle ON posts(user_handle)")`
- **See:** [db.py docs](./db_docs.md)

### `index`
- **Occurrences:** 4
- **Context:** `conn.execute("CREATE INDEX IF NOT EXISTS idx_posts_platform ON posts(platform)")`
- **See:** [db.py docs](./db_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `sql = f"INSERT INTO posts ({columns}) VALUES ({placeholders})"`
- **See:** [db.py docs](./db_docs.md)

### `insert_post`
- **Occurrences:** 2
- **Context:** `def insert_post(conn, post_data):`
- **See:** [db.py docs](./db_docs.md)

### `int`
- **Occurrences:** 1
- **Context:** `return int(float(count_str) * multiplier)`
- **See:** [db.py docs](./db_docs.md)

### `integer`
- **Occurrences:** 6
- **Context:** `engagement_reply_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `sql = f"INSERT INTO posts ({columns}) VALUES ({placeholders})"`
- **See:** [db.py docs](./db_docs.md)

### `is_ad`
- **Occurrences:** 5
- **Context:** `is_ad BOOLEAN,`
- **See:** [db.py docs](./db_docs.md)

### `isinstance`
- **Occurrences:** 3
- **Context:** `if "media" in data and isinstance(data["media"], list):`
- **See:** [db.py docs](./db_docs.md)


## J

### `JSON`
- **Occurrences:** 7
- **Context:** `import json`
- **See:** [db.py docs](./db_docs.md)

### `join`
- **Occurrences:** 3
- **Context:** `columns = ", ".join(data.keys())`
- **See:** [db.py docs](./db_docs.md)

### `json`
- **Occurrences:** 7
- **Context:** `import json`
- **See:** [db.py docs](./db_docs.md)


## K

### `KEY`
- **Occurrences:** 1
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `key`
- **Occurrences:** 1
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `keys`
- **Occurrences:** 1
- **Context:** `columns = ", ".join(data.keys())`
- **See:** [db.py docs](./db_docs.md)


## L

### `len`
- **Occurrences:** 1
- **Context:** `placeholders = ", ".join(["?"] * len(data))`
- **See:** [db.py docs](./db_docs.md)

### `list`
- **Occurrences:** 5
- **Context:** `if "media" in data and isinstance(data["media"], list):`
- **See:** [db.py docs](./db_docs.md)


## M

### `media`
- **Occurrences:** 5
- **Context:** `media TEXT,  -- Stored as JSON`
- **See:** [db.py docs](./db_docs.md)

### `media_count`
- **Occurrences:** 1
- **Context:** `media_count INTEGER,`
- **See:** [db.py docs](./db_docs.md)

### `metric`
- **Occurrences:** 13
- **Context:** `for metric in metrics:`
- **See:** [db.py docs](./db_docs.md)

### `metrics`
- **Occurrences:** 4
- **Context:** `metrics = ["engagement_reply_count", "engagement_retweet_count", "engagement_like_count", "engagemen...`
- **See:** [db.py docs](./db_docs.md)

### `multiplier`
- **Occurrences:** 5
- **Context:** `multiplier = 1`
- **See:** [db.py docs](./db_docs.md)


## N

### `NOT`
- **Occurrences:** 10
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `needs_analysis`
- **Occurrences:** 2
- **Context:** `needs_analysis = bool(data.get("post_text"))`
- **See:** [db.py docs](./db_docs.md)

### `new_data`
- **Occurrences:** 4
- **Context:** `def update_changed_metrics(conn, existing_post, new_data):`
- **See:** [db.py docs](./db_docs.md)

### `not`
- **Occurrences:** 10
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)


## P

### `PRIMARY`
- **Occurrences:** 1
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `params`
- **Occurrences:** 2
- **Context:** `params = list(changes.values()) + [existing_post["post_id"]]`
- **See:** [db.py docs](./db_docs.md)

### `parse_engagement_count`
- **Occurrences:** 2
- **Context:** `def parse_engagement_count(count_str):`
- **See:** [db.py docs](./db_docs.md)

### `placeholders`
- **Occurrences:** 2
- **Context:** `placeholders = ", ".join(["?"] * len(data))`
- **See:** [db.py docs](./db_docs.md)

### `platform`
- **Occurrences:** 2
- **Context:** `platform TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `post_data`
- **Occurrences:** 8
- **Context:** `def process_post_data(post_data):`
- **See:** [db.py docs](./db_docs.md)

### `post_display_time`
- **Occurrences:** 1
- **Context:** `post_display_time TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `post_id`
- **Occurrences:** 19
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `post_ids`
- **Occurrences:** 2
- **Context:** `def update_posts_with_analysis(conn, post_ids, analysis_results):`
- **See:** [db.py docs](./db_docs.md)

### `post_mentions`
- **Occurrences:** 1
- **Context:** `post_mentions TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `post_text`
- **Occurrences:** 2
- **Context:** `post_text TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `post_timestamp`
- **Occurrences:** 2
- **Context:** `post_timestamp TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `post_url`
- **Occurrences:** 1
- **Context:** `post_url TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `posts`
- **Occurrences:** 9
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `primary`
- **Occurrences:** 1
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `process_post_data`
- **Occurrences:** 3
- **Context:** `def process_post_data(post_data):`
- **See:** [db.py docs](./db_docs.md)


## R

### `Row`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [db.py docs](./db_docs.md)

### `reasoning`
- **Occurrences:** 1
- **Context:** `(analysis.get("sentiment"), categories, tags, analysis.get("reasoning"), post_id),`
- **See:** [db.py docs](./db_docs.md)

### `replace`
- **Occurrences:** 3
- **Context:** `count_str = count_str.replace("K", "")`
- **See:** [db.py docs](./db_docs.md)

### `row`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [db.py docs](./db_docs.md)

### `row_factory`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [db.py docs](./db_docs.md)


## S

### `SELECT`
- **Occurrences:** 1
- **Context:** `cursor.execute("SELECT * FROM posts WHERE post_id = ?", (post_id,))`
- **See:** [db.py docs](./db_docs.md)

### `SET`
- **Occurrences:** 2
- **Context:** `sql = f"UPDATE posts SET {set_sql} WHERE post_id = ?"`
- **See:** [db.py docs](./db_docs.md)

### `Stored`
- **Occurrences:** 1
- **Context:** `media TEXT,  -- Stored as JSON`
- **See:** [db.py docs](./db_docs.md)

### `select`
- **Occurrences:** 1
- **Context:** `cursor.execute("SELECT * FROM posts WHERE post_id = ?", (post_id,))`
- **See:** [db.py docs](./db_docs.md)

### `sentiment`
- **Occurrences:** 4
- **Context:** `sentiment TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `sql = f"UPDATE posts SET {set_sql} WHERE post_id = ?"`
- **See:** [db.py docs](./db_docs.md)

### `set_clauses`
- **Occurrences:** 2
- **Context:** `set_clauses = [f"{metric} = ?" for metric in changes]`
- **See:** [db.py docs](./db_docs.md)

### `set_sql`
- **Occurrences:** 3
- **Context:** `set_sql = ", ".join(set_clauses)`
- **See:** [db.py docs](./db_docs.md)

### `setup_database`
- **Occurrences:** 1
- **Context:** `def setup_database(conn):`
- **See:** [db.py docs](./db_docs.md)

### `sql`
- **Occurrences:** 4
- **Context:** `sql = f"INSERT INTO posts ({columns}) VALUES ({placeholders})"`
- **See:** [db.py docs](./db_docs.md)

### `sqlite3`
- **Occurrences:** 3
- **Context:** `import sqlite3`
- **See:** [db.py docs](./db_docs.md)

### `stored`
- **Occurrences:** 1
- **Context:** `media TEXT,  -- Stored as JSON`
- **See:** [db.py docs](./db_docs.md)

### `str`
- **Occurrences:** 1
- **Context:** `count_str = str(count_str).strip()`
- **See:** [db.py docs](./db_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `count_str = str(count_str).strip()`
- **See:** [db.py docs](./db_docs.md)


## T

### `TABLE`
- **Occurrences:** 1
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `TEXT`
- **Occurrences:** 15
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `TIMESTAMP`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db.py docs](./db_docs.md)

### `TypeError`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError):`
- **See:** [db.py docs](./db_docs.md)

### `table`
- **Occurrences:** 1
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db.py docs](./db_docs.md)

### `tags`
- **Occurrences:** 9
- **Context:** `tags TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `text`
- **Occurrences:** 15
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db.py docs](./db_docs.md)

### `timestamp`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db.py docs](./db_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [db.py docs](./db_docs.md)

### `typeerror`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError):`
- **See:** [db.py docs](./db_docs.md)


## U

### `UPDATE`
- **Occurrences:** 2
- **Context:** `sql = f"UPDATE posts SET {set_sql} WHERE post_id = ?"`
- **See:** [db.py docs](./db_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `sql = f"UPDATE posts SET {set_sql} WHERE post_id = ?"`
- **See:** [db.py docs](./db_docs.md)

### `update_changed_metrics`
- **Occurrences:** 2
- **Context:** `update_changed_metrics(conn, existing_post, data)`
- **See:** [db.py docs](./db_docs.md)

### `update_posts_with_analysis`
- **Occurrences:** 1
- **Context:** `def update_posts_with_analysis(conn, post_ids, analysis_results):`
- **See:** [db.py docs](./db_docs.md)

### `updated_at`
- **Occurrences:** 3
- **Context:** `updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP`
- **See:** [db.py docs](./db_docs.md)

### `user_display_name`
- **Occurrences:** 1
- **Context:** `user_display_name TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `user_handle`
- **Occurrences:** 2
- **Context:** `user_handle TEXT,`
- **See:** [db.py docs](./db_docs.md)

### `user_profile_pic_url`
- **Occurrences:** 1
- **Context:** `user_profile_pic_url TEXT,`
- **See:** [db.py docs](./db_docs.md)


## V

### `VALUES`
- **Occurrences:** 5
- **Context:** `values = list(data.values())`
- **See:** [db.py docs](./db_docs.md)

### `ValueError`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError):`
- **See:** [db.py docs](./db_docs.md)

### `valueerror`
- **Occurrences:** 1
- **Context:** `except (ValueError, TypeError):`
- **See:** [db.py docs](./db_docs.md)

### `values`
- **Occurrences:** 5
- **Context:** `values = list(data.values())`
- **See:** [db.py docs](./db_docs.md)


## W

### `WHERE`
- **Occurrences:** 3
- **Context:** `cursor.execute("SELECT * FROM posts WHERE post_id = ?", (post_id,))`
- **See:** [db.py docs](./db_docs.md)

### `where`
- **Occurrences:** 3
- **Context:** `cursor.execute("SELECT * FROM posts WHERE post_id = ?", (post_id,))`
- **See:** [db.py docs](./db_docs.md)


## X

### `x_posts`
- **Occurrences:** 1
- **Context:** `def create_connection(db_file="x_posts.db"):`
- **See:** [db.py docs](./db_docs.md)

