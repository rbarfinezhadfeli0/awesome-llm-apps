# db_init.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/db_init.py`

**Total Keywords:** 279


## A

### `AUTOINCREMENT`
- **Occurrences:** 10
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `All`
- **Occurrences:** 2
- **Context:** `print("Initializing all databases...")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `agent`
- **Occurrences:** 1
- **Context:** `"""Initialize the agent session database. auto generated"""`
- **See:** [db_init.py docs](./db_init_docs.md)

### `ai_attempts`
- **Occurrences:** 1
- **Context:** `ai_attempts INTEGER DEFAULT 0,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `ai_error`
- **Occurrences:** 1
- **Context:** `ai_error TEXT DEFAULT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `ai_status`
- **Occurrences:** 2
- **Context:** `ai_status TEXT DEFAULT 'pending',`
- **See:** [db_init.py docs](./db_init_docs.md)

### `all`
- **Occurrences:** 2
- **Context:** `print("Initializing all databases...")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `analysis_reasoning`
- **Occurrences:** 1
- **Context:** `analysis_reasoning TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `article_categories`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS article_categories (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `article_embeddings`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS article_embeddings (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `article_id`
- **Occurrences:** 7
- **Context:** `article_id INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `async`
- **Occurrences:** 2
- **Context:** `async def init_agent_session_db():`
- **See:** [db_init.py docs](./db_init_docs.md)

### `asyncio`
- **Occurrences:** 4
- **Context:** `import asyncio`
- **See:** [db_init.py docs](./db_init_docs.md)

### `audio_generated`
- **Occurrences:** 2
- **Context:** `audio_generated BOOLEAN DEFAULT 0,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `audio_path`
- **Occurrences:** 1
- **Context:** `audio_path TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `auto`
- **Occurrences:** 1
- **Context:** `"""Initialize the agent session database. auto generated"""`
- **See:** [db_init.py docs](./db_init_docs.md)

### `autoincrement`
- **Occurrences:** 10
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `await`
- **Occurrences:** 1
- **Context:** `await asyncio.gather(*tasks)`
- **See:** [db_init.py docs](./db_init_docs.md)


## B

### `BEGIN`
- **Occurrences:** 6
- **Context:** `cursor.execute("BEGIN TRANSACTION")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `BLOB`
- **Occurrences:** 1
- **Context:** `embedding BLOB NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `BOOLEAN`
- **Occurrences:** 7
- **Context:** `is_active BOOLEAN DEFAULT 1,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `banner_images`
- **Occurrences:** 1
- **Context:** `banner_images TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `banner_img_path`
- **Occurrences:** 1
- **Context:** `banner_img_path TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `begin`
- **Occurrences:** 6
- **Context:** `cursor.execute("BEGIN TRANSACTION")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `blob`
- **Occurrences:** 1
- **Context:** `embedding BLOB NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `boolean`
- **Occurrences:** 7
- **Context:** `is_active BOOLEAN DEFAULT 1,`
- **See:** [db_init.py docs](./db_init_docs.md)


## C

### `CREATE`
- **Occurrences:** 49
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `cache_size`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA cache_size=10000")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `categories`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS categories (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `category_id`
- **Occurrences:** 4
- **Context:** `category_id INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `category_name`
- **Occurrences:** 3
- **Context:** `category_name TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `conn.close()`
- **See:** [db_init.py docs](./db_init_docs.md)

### `command`
- **Occurrences:** 1
- **Context:** `command TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `commit`
- **Occurrences:** 6
- **Context:** `conn.commit()`
- **See:** [db_init.py docs](./db_init_docs.md)

### `concurrent`
- **Occurrences:** 1
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [db_init.py docs](./db_init_docs.md)

### `concurrent.futures`
- **Occurrences:** 1
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [db_init.py docs](./db_init_docs.md)

### `conn`
- **Occurrences:** 26
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [db_init.py docs](./db_init_docs.md)

### `connect`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [db_init.py docs](./db_init_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `content TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `content_json`
- **Occurrences:** 1
- **Context:** `content_json TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `contextlib`
- **Occurrences:** 1
- **Context:** `from contextlib import contextmanager`
- **See:** [db_init.py docs](./db_init_docs.md)

### `contextmanager`
- **Occurrences:** 2
- **Context:** `from contextlib import contextmanager`
- **See:** [db_init.py docs](./db_init_docs.md)

### `crawl_attempts`
- **Occurrences:** 1
- **Context:** `crawl_attempts INTEGER DEFAULT 0,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `crawl_status`
- **Occurrences:** 2
- **Context:** `crawl_status TEXT DEFAULT 'pending',`
- **See:** [db_init.py docs](./db_init_docs.md)

### `crawled_articles`
- **Occurrences:** 8
- **Context:** `CREATE TABLE IF NOT EXISTS crawled_articles (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `crawled_date`
- **Occurrences:** 1
- **Context:** `crawled_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `create`
- **Occurrences:** 49
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `created_at`
- **Occurrences:** 9
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP`
- **See:** [db_init.py docs](./db_init_docs.md)

### `current_timestamp`
- **Occurrences:** 12
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP`
- **See:** [db_init.py docs](./db_init_docs.md)

### `cursor`
- **Occurrences:** 43
- **Context:** `cursor = conn.cursor()`
- **See:** [db_init.py docs](./db_init_docs.md)


## D

### `DEFAULT`
- **Occurrences:** 31
- **Context:** `is_active BOOLEAN DEFAULT 1,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `database`
- **Occurrences:** 7
- **Context:** `print(f"Sources database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `databases`
- **Occurrences:** 2
- **Context:** `print("Initializing all databases...")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `date`
- **Occurrences:** 2
- **Context:** `date TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `db_connection`
- **Occurrences:** 7
- **Context:** `def db_connection(db_path):`
- **See:** [db_init.py docs](./db_init_docs.md)

### `db_name`
- **Occurrences:** 2
- **Context:** `for db_name in ["sources_db", "tracking_db", "podcasts_db", "tasks_db"]:`
- **See:** [db_init.py docs](./db_init_docs.md)

### `db_path`
- **Occurrences:** 16
- **Context:** `def db_connection(db_path):`
- **See:** [db_init.py docs](./db_init_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_path`
- **See:** [db_init.py docs](./db_init_docs.md)

### `def`
- **Occurrences:** 10
- **Context:** `def db_connection(db_path):`
- **See:** [db_init.py docs](./db_init_docs.md)

### `default`
- **Occurrences:** 31
- **Context:** `is_active BOOLEAN DEFAULT 1,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `description`
- **Occurrences:** 3
- **Context:** `description TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `dirname`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_path), exist_ok=True)`
- **See:** [db_init.py docs](./db_init_docs.md)


## E

### `EXISTS`
- **Occurrences:** 49
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `elapsed`
- **Occurrences:** 12
- **Context:** `elapsed = time.time() - start_time`
- **See:** [db_init.py docs](./db_init_docs.md)

### `elevenlabs`
- **Occurrences:** 2
- **Context:** `tts_engine TEXT DEFAULT 'elevenlabs',`
- **See:** [db_init.py docs](./db_init_docs.md)

### `embedding`
- **Occurrences:** 1
- **Context:** `embedding BLOB NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `embedding_model`
- **Occurrences:** 1
- **Context:** `embedding_model TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `embedding_status`
- **Occurrences:** 2
- **Context:** `embedding_status TEXT DEFAULT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `enabled`
- **Occurrences:** 2
- **Context:** `enabled BOOLEAN DEFAULT 1,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `end_time`
- **Occurrences:** 1
- **Context:** `end_time TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `engagement_bookmark_count`
- **Occurrences:** 1
- **Context:** `engagement_bookmark_count INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `engagement_like_count`
- **Occurrences:** 1
- **Context:** `engagement_like_count INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `engagement_reply_count`
- **Occurrences:** 1
- **Context:** `engagement_reply_count INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `engagement_retweet_count`
- **Occurrences:** 1
- **Context:** `engagement_retweet_count INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `engagement_view_count`
- **Occurrences:** 1
- **Context:** `engagement_view_count INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `entry_hash`
- **Occurrences:** 1
- **Context:** `entry_hash TEXT`
- **See:** [db_init.py docs](./db_init_docs.md)

### `entry_id`
- **Occurrences:** 5
- **Context:** `entry_id TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `error_message`
- **Occurrences:** 1
- **Context:** `error_message TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `execute`
- **Occurrences:** 35
- **Context:** `conn.execute("PRAGMA journal_mode=WAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `executor`
- **Occurrences:** 7
- **Context:** `with ThreadPoolExecutor(max_workers=4) as executor:`
- **See:** [db_init.py docs](./db_init_docs.md)

### `exist_ok`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_path), exist_ok=True)`
- **See:** [db_init.py docs](./db_init_docs.md)

### `exists`
- **Occurrences:** 49
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)


## F

### `FOREIGN`
- **Occurrences:** 7
- **Context:** `FOREIGN KEY (source_id) REFERENCES sources(id),`
- **See:** [db_init.py docs](./db_init_docs.md)

### `feed_entries`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS feed_entries (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `feed_id`
- **Occurrences:** 5
- **Context:** `feed_id INTEGER PRIMARY KEY,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `feed_tracking`
- **Occurrences:** 1
- **Context:** `CREATE TABLE IF NOT EXISTS feed_tracking (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `feed_type`
- **Occurrences:** 1
- **Context:** `feed_type TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `feed_url`
- **Occurrences:** 2
- **Context:** `feed_url TEXT UNIQUE,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [db_init.py docs](./db_init_docs.md)

### `foreign`
- **Occurrences:** 7
- **Context:** `FOREIGN KEY (source_id) REFERENCES sources(id),`
- **See:** [db_init.py docs](./db_init_docs.md)

### `frequency`
- **Occurrences:** 2
- **Context:** `frequency INTEGER NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `frequency_unit`
- **Occurrences:** 2
- **Context:** `frequency_unit TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `futures`
- **Occurrences:** 1
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [db_init.py docs](./db_init_docs.md)


## G

### `gather`
- **Occurrences:** 1
- **Context:** `await asyncio.gather(*tasks)`
- **See:** [db_init.py docs](./db_init_docs.md)

### `generated`
- **Occurrences:** 1
- **Context:** `"""Initialize the agent session database. auto generated"""`
- **See:** [db_init.py docs](./db_init_docs.md)

### `get_db_path`
- **Occurrences:** 8
- **Context:** `from services.db_service import get_db_path`
- **See:** [db_init.py docs](./db_init_docs.md)

### `get_event_loop`
- **Occurrences:** 1
- **Context:** `loop = asyncio.get_event_loop()`
- **See:** [db_init.py docs](./db_init_docs.md)


## I

### `INDEX`
- **Occurrences:** 34
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_feeds_source_id ON source_feeds(source_id)")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `INTEGER`
- **Occurrences:** 35
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Initialize`
- **Occurrences:** 1
- **Context:** `"""Initialize the agent session database. auto generated"""`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Initializing`
- **Occurrences:** 1
- **Context:** `print("Initializing all databases...")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Internal`
- **Occurrences:** 1
- **Context:** `print(f"Internal sessions database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_article_categories_article_id`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_article_categories_article_id ON article_categories(article_id)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_article_categories_category_name`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_article_categories_category_name ON article_categories(category_name...`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_article_embeddings_article_id`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_article_embeddings_article_id ON article_embeddings(article_id)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_article_embeddings_in_faiss`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_article_embeddings_in_faiss ON article_embeddings(in_faiss_index)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_crawled_articles_ai_status`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_crawled_articles_ai_status ON crawled_articles(ai_status)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_crawled_articles_embedding_status`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_crawled_articles_embedding_status ON crawled_articles(embedding_stat...`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_crawled_articles_entry_id`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_crawled_articles_entry_id ON crawled_articles(entry_id)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_crawled_articles_processed`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_crawled_articles_processed ON crawled_articles(processed)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_crawled_articles_url`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_crawled_articles_url ON crawled_articles(url)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_feed_entries_crawl_status`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_feed_entries_crawl_status ON feed_entries(crawl_status)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_feed_entries_feed_id`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_feed_entries_feed_id ON feed_entries(feed_id)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_feed_entries_link`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_feed_entries_link ON feed_entries(link)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_podcast_configs_is_active`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_podcast_configs_is_active ON podcast_configs(is_active)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_podcast_configs_name`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_podcast_configs_name ON podcast_configs(name)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_podcasts_audio_generated`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_podcasts_audio_generated ON podcasts(audio_generated)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_podcasts_date`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_podcasts_date ON podcasts(date)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_podcasts_language_code`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_podcasts_language_code ON podcasts(language_code)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_podcasts_tts_engine`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_podcasts_tts_engine ON podcasts(tts_engine)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_posts_platform`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_posts_platform ON posts(platform)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_posts_post_timestamp`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_posts_post_timestamp ON posts(post_timestamp)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_posts_sentiment`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_posts_sentiment ON posts(sentiment)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_posts_user_handle`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_posts_user_handle ON posts(user_handle)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_session_state_session_id`
- **Occurrences:** 1
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_session_state_session_id ON session_state(session_id)...`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_source_categories_category_id`
- **Occurrences:** 1
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_categories_category_id ON source_categories(ca...`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_source_categories_source_id`
- **Occurrences:** 1
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_categories_source_id ON source_categories(sour...`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_source_feeds_is_active`
- **Occurrences:** 1
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_feeds_is_active ON source_feeds(is_active)")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_source_feeds_source_id`
- **Occurrences:** 1
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_feeds_source_id ON source_feeds(source_id)")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_sources_is_active`
- **Occurrences:** 1
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_sources_is_active ON sources(is_active)")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_task_executions_start_time`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_task_executions_start_time ON task_executions(start_time)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_task_executions_status`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_task_executions_status ON task_executions(status)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_task_executions_task_id`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_task_executions_task_id ON task_executions(task_id)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_tasks_enabled`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_tasks_enabled ON tasks(enabled)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_tasks_frequency`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_tasks_frequency ON tasks(frequency, frequency_unit)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `idx_tasks_last_run`
- **Occurrences:** 1
- **Context:** `"CREATE INDEX IF NOT EXISTS idx_tasks_last_run ON tasks(last_run)",`
- **See:** [db_init.py docs](./db_init_docs.md)

### `image_prompt`
- **Occurrences:** 1
- **Context:** `image_prompt TEXT`
- **See:** [db_init.py docs](./db_init_docs.md)

### `in_faiss_index`
- **Occurrences:** 2
- **Context:** `in_faiss_index INTEGER DEFAULT 0,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `index`
- **Occurrences:** 34
- **Context:** `cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_feeds_source_id ON source_feeds(source_id)")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `index_sql`
- **Occurrences:** 8
- **Context:** `for index_sql in indexes:`
- **See:** [db_init.py docs](./db_init_docs.md)

### `indexes`
- **Occurrences:** 8
- **Context:** `indexes = [`
- **See:** [db_init.py docs](./db_init_docs.md)

### `init_agent_session_db`
- **Occurrences:** 1
- **Context:** `async def init_agent_session_db():`
- **See:** [db_init.py docs](./db_init_docs.md)

### `init_all_databases`
- **Occurrences:** 1
- **Context:** `def init_all_databases():`
- **See:** [db_init.py docs](./db_init_docs.md)

### `init_databases`
- **Occurrences:** 2
- **Context:** `async def init_databases():`
- **See:** [db_init.py docs](./db_init_docs.md)

### `init_internal_sessions_db`
- **Occurrences:** 2
- **Context:** `def init_internal_sessions_db():`
- **See:** [db_init.py docs](./db_init_docs.md)

### `init_podcasts_db`
- **Occurrences:** 2
- **Context:** `def init_podcasts_db():`
- **See:** [db_init.py docs](./db_init_docs.md)

### `init_social_media_db`
- **Occurrences:** 2
- **Context:** `def init_social_media_db():`
- **See:** [db_init.py docs](./db_init_docs.md)


## J

### `JSON`
- **Occurrences:** 1
- **Context:** `state JSON,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `journal_mode`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA journal_mode=WAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `json`
- **Occurrences:** 1
- **Context:** `state JSON,`
- **See:** [db_init.py docs](./db_init_docs.md)


## K

### `KEY`
- **Occurrences:** 22
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `key`
- **Occurrences:** 22
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)


## L

### `language_code`
- **Occurrences:** 3
- **Context:** `language_code TEXT DEFAULT 'en',`
- **See:** [db_init.py docs](./db_init_docs.md)

### `last_crawled`
- **Occurrences:** 1
- **Context:** `last_crawled TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `last_etag`
- **Occurrences:** 1
- **Context:** `last_etag TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `last_modified`
- **Occurrences:** 1
- **Context:** `last_modified TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `last_processed`
- **Occurrences:** 1
- **Context:** `last_processed TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `last_run`
- **Occurrences:** 2
- **Context:** `last_run TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `limit_articles`
- **Occurrences:** 1
- **Context:** `limit_articles INTEGER DEFAULT 20,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `link`
- **Occurrences:** 2
- **Context:** `link TEXT UNIQUE,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `loop`
- **Occurrences:** 7
- **Context:** `loop = asyncio.get_event_loop()`
- **See:** [db_init.py docs](./db_init_docs.md)


## M

### `MEMORY`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA temp_store=MEMORY")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `makedirs`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_path), exist_ok=True)`
- **See:** [db_init.py docs](./db_init_docs.md)

### `max_workers`
- **Occurrences:** 1
- **Context:** `with ThreadPoolExecutor(max_workers=4) as executor:`
- **See:** [db_init.py docs](./db_init_docs.md)

### `media`
- **Occurrences:** 2
- **Context:** `media TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `media_count`
- **Occurrences:** 1
- **Context:** `media_count INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `memory`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA temp_store=MEMORY")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `metadata`
- **Occurrences:** 1
- **Context:** `metadata TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)


## N

### `NORMAL`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA synchronous=NORMAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `NOT`
- **Occurrences:** 65
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `name`
- **Occurrences:** 5
- **Context:** `name TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `normal`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA synchronous=NORMAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `not`
- **Occurrences:** 65
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)


## O

### `output`
- **Occurrences:** 1
- **Context:** `output TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)


## P

### `PRAGMA`
- **Occurrences:** 4
- **Context:** `conn.execute("PRAGMA journal_mode=WAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `PRIMARY`
- **Occurrences:** 15
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Podcasts`
- **Occurrences:** 6
- **Context:** `CREATE TABLE IF NOT EXISTS podcasts (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [db_init.py docs](./db_init_docs.md)

### `path`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_path), exist_ok=True)`
- **See:** [db_init.py docs](./db_init_docs.md)

### `pending`
- **Occurrences:** 2
- **Context:** `crawl_status TEXT DEFAULT 'pending',`
- **See:** [db_init.py docs](./db_init_docs.md)

### `platform`
- **Occurrences:** 2
- **Context:** `platform TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `podcast_configs`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS podcast_configs (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `podcast_script_prompt`
- **Occurrences:** 1
- **Context:** `podcast_script_prompt TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `podcasts`
- **Occurrences:** 6
- **Context:** `CREATE TABLE IF NOT EXISTS podcasts (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `podcasts_db`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path("podcasts_db")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `post_display_time`
- **Occurrences:** 1
- **Context:** `post_display_time TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `post_id`
- **Occurrences:** 1
- **Context:** `post_id TEXT PRIMARY KEY,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `post_mentions`
- **Occurrences:** 1
- **Context:** `post_mentions TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `post_text`
- **Occurrences:** 1
- **Context:** `post_text TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `post_timestamp`
- **Occurrences:** 2
- **Context:** `post_timestamp TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `post_url`
- **Occurrences:** 1
- **Context:** `post_url TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `posts`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS posts (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `pragma`
- **Occurrences:** 4
- **Context:** `conn.execute("PRAGMA journal_mode=WAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `primary`
- **Occurrences:** 15
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `print`
- **Occurrences:** 8
- **Context:** `print(f"Sources database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `processed`
- **Occurrences:** 2
- **Context:** `processed BOOLEAN DEFAULT 0,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `processed_date`
- **Occurrences:** 1
- **Context:** `processed_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `prompt`
- **Occurrences:** 1
- **Context:** `prompt TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `published_date`
- **Occurrences:** 2
- **Context:** `published_date TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)


## R

### `REFERENCES`
- **Occurrences:** 7
- **Context:** `FOREIGN KEY (source_id) REFERENCES sources(id),`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Row`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [db_init.py docs](./db_init_docs.md)

### `raw_content`
- **Occurrences:** 1
- **Context:** `raw_content TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `references`
- **Occurrences:** 7
- **Context:** `FOREIGN KEY (source_id) REFERENCES sources(id),`
- **See:** [db_init.py docs](./db_init_docs.md)

### `row`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [db_init.py docs](./db_init_docs.md)

### `row_factory`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [db_init.py docs](./db_init_docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `asyncio.run(init_databases())`
- **See:** [db_init.py docs](./db_init_docs.md)

### `run_in_executor`
- **Occurrences:** 6
- **Context:** `loop.run_in_executor(executor, init_sources_db),`
- **See:** [db_init.py docs](./db_init_docs.md)


## S

### `Social`
- **Occurrences:** 1
- **Context:** `print(f"Social media database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Sources`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `sentiment`
- **Occurrences:** 2
- **Context:** `sentiment TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_path`
- **See:** [db_init.py docs](./db_init_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_path`
- **See:** [db_init.py docs](./db_init_docs.md)

### `session`
- **Occurrences:** 1
- **Context:** `"""Initialize the agent session database. auto generated"""`
- **See:** [db_init.py docs](./db_init_docs.md)

### `session_id`
- **Occurrences:** 2
- **Context:** `session_id TEXT PRIMARY KEY,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `session_state`
- **Occurrences:** 2
- **Context:** `CREATE TABLE IF NOT EXISTS session_state (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `sessions`
- **Occurrences:** 1
- **Context:** `print(f"Internal sessions database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `social`
- **Occurrences:** 1
- **Context:** `print(f"Social media database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `social_media_db`
- **Occurrences:** 1
- **Context:** `db_path = get_db_path("social_media_db")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `source_categories`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS source_categories (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `source_feeds`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS source_feeds (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `source_id`
- **Occurrences:** 10
- **Context:** `source_id INTEGER,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `sources`
- **Occurrences:** 5
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `sources_db`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path("sources_db")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `sources_json`
- **Occurrences:** 1
- **Context:** `sources_json TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `sqlite3`
- **Occurrences:** 3
- **Context:** `import sqlite3`
- **See:** [db_init.py docs](./db_init_docs.md)

### `start_time`
- **Occurrences:** 14
- **Context:** `start_time = time.time()`
- **See:** [db_init.py docs](./db_init_docs.md)

### `state`
- **Occurrences:** 1
- **Context:** `state JSON,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `status`
- **Occurrences:** 2
- **Context:** `status TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `summary`
- **Occurrences:** 2
- **Context:** `summary TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `synchronous`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA synchronous=NORMAL")`
- **See:** [db_init.py docs](./db_init_docs.md)


## T

### `TABLE`
- **Occurrences:** 15
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `TEXT`
- **Occurrences:** 68
- **Context:** `name TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `TIMESTAMP`
- **Occurrences:** 19
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP`
- **See:** [db_init.py docs](./db_init_docs.md)

### `TRANSACTION`
- **Occurrences:** 6
- **Context:** `cursor.execute("BEGIN TRANSACTION")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Tasks`
- **Occurrences:** 8
- **Context:** `CREATE TABLE IF NOT EXISTS tasks (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `ThreadPoolExecutor`
- **Occurrences:** 2
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [db_init.py docs](./db_init_docs.md)

### `Tracking`
- **Occurrences:** 1
- **Context:** `print(f"Tracking database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `table`
- **Occurrences:** 15
- **Context:** `CREATE TABLE IF NOT EXISTS sources (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `tags`
- **Occurrences:** 1
- **Context:** `tags TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `task_executions`
- **Occurrences:** 4
- **Context:** `CREATE TABLE IF NOT EXISTS task_executions (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `task_id`
- **Occurrences:** 3
- **Context:** `task_id INTEGER NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `task_type`
- **Occurrences:** 1
- **Context:** `task_type TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `tasks`
- **Occurrences:** 8
- **Context:** `CREATE TABLE IF NOT EXISTS tasks (`
- **See:** [db_init.py docs](./db_init_docs.md)

### `tasks_db`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path("tasks_db")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `temp_store`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA temp_store=MEMORY")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `text`
- **Occurrences:** 68
- **Context:** `name TEXT NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `threadpoolexecutor`
- **Occurrences:** 2
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [db_init.py docs](./db_init_docs.md)

### `time`
- **Occurrences:** 29
- **Context:** `import time`
- **See:** [db_init.py docs](./db_init_docs.md)

### `time_range_hours`
- **Occurrences:** 1
- **Context:** `time_range_hours INTEGER DEFAULT 24,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `timestamp`
- **Occurrences:** 19
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP`
- **See:** [db_init.py docs](./db_init_docs.md)

### `title`
- **Occurrences:** 3
- **Context:** `title TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `total_elapsed`
- **Occurrences:** 2
- **Context:** `total_elapsed = time.time() - total_start`
- **See:** [db_init.py docs](./db_init_docs.md)

### `total_start`
- **Occurrences:** 2
- **Context:** `total_start = time.time()`
- **See:** [db_init.py docs](./db_init_docs.md)

### `tracking`
- **Occurrences:** 1
- **Context:** `print(f"Tracking database initialized in {elapsed:.3f}s")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `tracking_db`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path("tracking_db")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `transaction`
- **Occurrences:** 6
- **Context:** `cursor.execute("BEGIN TRANSACTION")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [db_init.py docs](./db_init_docs.md)

### `tts_engine`
- **Occurrences:** 3
- **Context:** `tts_engine TEXT DEFAULT 'elevenlabs',`
- **See:** [db_init.py docs](./db_init_docs.md)


## U

### `UNIQUE`
- **Occurrences:** 5
- **Context:** `name TEXT UNIQUE NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `unique`
- **Occurrences:** 5
- **Context:** `name TEXT UNIQUE NOT NULL,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `updated_at`
- **Occurrences:** 2
- **Context:** `updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `url TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `user_display_name`
- **Occurrences:** 1
- **Context:** `user_display_name TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `user_handle`
- **Occurrences:** 2
- **Context:** `user_handle TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)

### `user_profile_pic_url`
- **Occurrences:** 1
- **Context:** `user_profile_pic_url TEXT,`
- **See:** [db_init.py docs](./db_init_docs.md)


## W

### `WAL`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA journal_mode=WAL")`
- **See:** [db_init.py docs](./db_init_docs.md)

### `wal`
- **Occurrences:** 1
- **Context:** `conn.execute("PRAGMA journal_mode=WAL")`
- **See:** [db_init.py docs](./db_init_docs.md)


## Y

### `yield`
- **Occurrences:** 1
- **Context:** `yield conn`
- **See:** [db_init.py docs](./db_init_docs.md)

