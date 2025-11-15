# embedding_processor.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/processors/embedding_processor.py`

**Total Keywords:** 253


## A

### `API`
- **Occurrences:** 4
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `AUTOINCREMENT`
- **Occurrences:** 1
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `ArgumentParser`
- **Occurrences:** 1
- **Context:** `parser = argparse.ArgumentParser(description="Generate embeddings for processed articles")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Article`
- **Occurrences:** 19
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `add_argument`
- **Occurrences:** 2
- **Context:** `parser.add_argument("--api_key", help="OpenAI API Key (overrides environment variables)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `ai_status`
- **Occurrences:** 1
- **Context:** `AND ca.ai_status = 'success'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `already`
- **Occurrences:** 2
- **Context:** `print("Article embeddings table already exists.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `api`
- **Occurrences:** 4
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `api_key`
- **Occurrences:** 7
- **Context:** `client = OpenAI(api_key=openai_api_key)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `argparse`
- **Occurrences:** 2
- **Context:** `import argparse`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `args`
- **Occurrences:** 3
- **Context:** `args = parse_arguments()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `argumentparser`
- **Occurrences:** 1
- **Context:** `parser = argparse.ArgumentParser(description="Generate embeddings for processed articles")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `embedding_blob = np.array(embedding, dtype=np.float32).tobytes()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `article`
- **Occurrences:** 19
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `article_embeddings`
- **Occurrences:** 6
- **Context:** `WHERE type='table' AND name='article_embeddings'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `article_id`
- **Occurrences:** 15
- **Context:** `article_id INTEGER NOT NULL,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `article_ids`
- **Occurrences:** 7
- **Context:** `def mark_articles_as_processing(tracking_db_path, article_ids):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `articles`
- **Occurrences:** 14
- **Context:** `print(f"Error marking articles as processing: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `autoincrement`
- **Occurrences:** 1
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## B

### `BLOB`
- **Occurrences:** 1
- **Context:** `embedding BLOB NOT NULL,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `batch`
- **Occurrences:** 3
- **Context:** `help="Number of articles to process in each batch",`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `batch_size`
- **Occurrences:** 8
- **Context:** `def process_articles_for_embedding(tracking_db_path=None, openai_api_key=None, batch_size=20, delay_...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `batch_stats`
- **Occurrences:** 5
- **Context:** `batch_stats = process_articles_for_embedding(`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `before`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `blob`
- **Occurrences:** 1
- **Context:** `embedding BLOB NOT NULL,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `break`
- **Occurrences:** 1
- **Context:** `break`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## C

### `CREATE`
- **Occurrences:** 4
- **Context:** `CREATE TABLE IF NOT EXISTS article_embeddings (`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Continuing`
- **Occurrences:** 1
- **Context:** `print("Continuing without marking articles (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `client`
- **Occurrences:** 4
- **Context:** `def generate_embedding(client, text, model=EMBEDDING_MODEL):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `col`
- **Occurrences:** 2
- **Context:** `columns = [col[1] for col in cursor.fetchall()]`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `column`
- **Occurrences:** 1
- **Context:** `print("Note: embedding_status column doesn't exist in crawled_articles table.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `columns`
- **Occurrences:** 2
- **Context:** `columns = [col[1] for col in cursor.fetchall()]`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `commit`
- **Occurrences:** 2
- **Context:** `conn.commit()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `conn`
- **Occurrences:** 6
- **Context:** `with db_connection(tracking_db_path) as conn:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `from db.connection import db_connection, execute_query`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `content`
- **Occurrences:** 4
- **Context:** `SELECT ca.id, ca.title, ca.summary, ca.content`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `continuing`
- **Occurrences:** 1
- **Context:** `print("Continuing without marking articles (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `crawled_articles`
- **Occurrences:** 5
- **Context:** `FOREIGN KEY (article_id) REFERENCES crawled_articles(id)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `create`
- **Occurrences:** 4
- **Context:** `CREATE TABLE IF NOT EXISTS article_embeddings (`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `create_embedding_table`
- **Occurrences:** 2
- **Context:** `def create_embedding_table(tracking_db_path):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `created`
- **Occurrences:** 1
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `created_at`
- **Occurrences:** 2
- **Context:** `created_at TEXT NOT NULL,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `critical`
- **Occurrences:** 2
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `cursor`
- **Occurrences:** 13
- **Context:** `cursor = conn.cursor()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## D

### `DEFAULT`
- **Occurrences:** 2
- **Context:** `in_faiss_index INTEGER DEFAULT 0,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `DESC`
- **Occurrences:** 1
- **Context:** `ORDER BY ca.published_date DESC`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `return response.data[0].embedding, model`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `datetime`
- **Occurrences:** 3
- **Context:** `from datetime import datetime`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `db.connection`
- **Occurrences:** 1
- **Context:** `from db.connection import db_connection, execute_query`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `db_connection`
- **Occurrences:** 3
- **Context:** `from db.connection import db_connection, execute_query`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `def`
- **Occurrences:** 10
- **Context:** `def create_embedding_table(tracking_db_path):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `default`
- **Occurrences:** 2
- **Context:** `in_faiss_index INTEGER DEFAULT 0,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `delay`
- **Occurrences:** 2
- **Context:** `delay = random.uniform(delay_range[0], delay_range[1])`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `delay_between_batches`
- **Occurrences:** 3
- **Context:** `delay_between_batches=10,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `delay_range`
- **Occurrences:** 3
- **Context:** `def process_articles_for_embedding(tracking_db_path=None, openai_api_key=None, batch_size=20, delay_...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `desc`
- **Occurrences:** 1
- **Context:** `ORDER BY ca.published_date DESC`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `parser = argparse.ArgumentParser(description="Generate embeddings for processed articles")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `doesn`
- **Occurrences:** 1
- **Context:** `print("Note: embedding_status column doesn't exist in crawled_articles table.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `dtype`
- **Occurrences:** 1
- **Context:** `embedding_blob = np.array(embedding, dtype=np.float32).tobytes()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## E

### `EXISTS`
- **Occurrences:** 6
- **Context:** `CREATE TABLE IF NOT EXISTS article_embeddings (`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Embedding`
- **Occurrences:** 16
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Error`
- **Occurrences:** 5
- **Context:** `print(f"Error marking articles as processing: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Exception`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `each`
- **Occurrences:** 1
- **Context:** `help="Number of articles to process in each batch",`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `embedded`
- **Occurrences:** 1
- **Context:** `print(f"Successfully embedded: {stats['success_count']}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `embedding`
- **Occurrences:** 16
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `embedding_blob`
- **Occurrences:** 2
- **Context:** `embedding_blob = np.array(embedding, dtype=np.float32).tobytes()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `embedding_model`
- **Occurrences:** 4
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `embedding_status`
- **Occurrences:** 3
- **Context:** `if "embedding_status" in columns:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `embeddings`
- **Occurrences:** 5
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `enumerate`
- **Occurrences:** 1
- **Context:** `for i, article in enumerate(articles):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `env`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `environment`
- **Occurrences:** 1
- **Context:** `parser.add_argument("--api_key", help="OpenAI API Key (overrides environment variables)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `error`
- **Occurrences:** 5
- **Context:** `print(f"Error marking articles as processing: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `except`
- **Occurrences:** 5
- **Context:** `except Exception as e:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `exception`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `execute`
- **Occurrences:** 6
- **Context:** `cursor.execute("""`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `execute_query`
- **Occurrences:** 3
- **Context:** `from db.connection import db_connection, execute_query`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `exist`
- **Occurrences:** 1
- **Context:** `print("Note: embedding_status column doesn't exist in crawled_articles table.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `exists`
- **Occurrences:** 6
- **Context:** `CREATE TABLE IF NOT EXISTS article_embeddings (`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `exit`
- **Occurrences:** 1
- **Context:** `exit(1)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## F

### `FOREIGN`
- **Occurrences:** 1
- **Context:** `FOREIGN KEY (article_id) REFERENCES crawled_articles(id)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Failed`
- **Occurrences:** 3
- **Context:** `print(f"Failed to store embedding for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `failed`
- **Occurrences:** 3
- **Context:** `print(f"Failed to store embedding for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `failed_count`
- **Occurrences:** 9
- **Context:** `return {"total_articles": 0, "success_count": 0, "failed_count": 0}`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `fetch`
- **Occurrences:** 1
- **Context:** `return execute_query(tracking_db_path, query, (limit,), fetch=True)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `fetchall`
- **Occurrences:** 1
- **Context:** `columns = [col[1] for col in cursor.fetchall()]`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `fetchone`
- **Occurrences:** 1
- **Context:** `table_exists = cursor.fetchone() is not None`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `file`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `float32`
- **Occurrences:** 1
- **Context:** `embedding_blob = np.array(embedding, dtype=np.float32).tobytes()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `foreign`
- **Occurrences:** 1
- **Context:** `FOREIGN KEY (article_id) REFERENCES crawled_articles(id)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `print("No articles found that need embeddings")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `full_text`
- **Occurrences:** 2
- **Context:** `full_text = f"Title: {title}\n\nSummary: {summary}\n\nContent: {content}"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## G

### `Generate`
- **Occurrences:** 2
- **Context:** `print(f"Failed to generate embedding for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Generating`
- **Occurrences:** 2
- **Context:** `print(f"Error generating embedding: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Generation`
- **Occurrences:** 1
- **Context:** `print("\nEmbedding Generation Statistics:")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `generate`
- **Occurrences:** 2
- **Context:** `print(f"Failed to generate embedding for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `generate_embedding`
- **Occurrences:** 2
- **Context:** `def generate_embedding(client, text, model=EMBEDDING_MODEL):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `generating`
- **Occurrences:** 2
- **Context:** `print(f"Error generating embedding: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `generation`
- **Occurrences:** 1
- **Context:** `print("\nEmbedding Generation Statistics:")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `get`
- **Occurrences:** 3
- **Context:** `title = article.get("title", "")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `get_articles_without_embeddings`
- **Occurrences:** 2
- **Context:** `def get_articles_without_embeddings(tracking_db_path, limit=20):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `get_tracking_db_path`
- **Occurrences:** 3
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## H

### `help`
- **Occurrences:** 2
- **Context:** `parser.add_argument("--api_key", help="OpenAI API Key (overrides environment variables)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## I

### `INDEX`
- **Occurrences:** 2
- **Context:** `CREATE INDEX IF NOT EXISTS idx_article_embeddings_article_id`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `INSERT`
- **Occurrences:** 1
- **Context:** `INSERT INTO article_embeddings`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `INTEGER`
- **Occurrences:** 3
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `INTO`
- **Occurrences:** 1
- **Context:** `INSERT INTO article_embeddings`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `IntegrityError`
- **Occurrences:** 1
- **Context:** `except sqlite3.IntegrityError:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `idx_article_embeddings_article_id`
- **Occurrences:** 1
- **Context:** `CREATE INDEX IF NOT EXISTS idx_article_embeddings_article_id`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `idx_article_embeddings_in_faiss`
- **Occurrences:** 1
- **Context:** `CREATE INDEX IF NOT EXISTS idx_article_embeddings_in_faiss`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `in_faiss_index`
- **Occurrences:** 3
- **Context:** `in_faiss_index INTEGER DEFAULT 0,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `index`
- **Occurrences:** 2
- **Context:** `CREATE INDEX IF NOT EXISTS idx_article_embeddings_article_id`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `response = client.embeddings.create(input=text, model=model)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `INSERT INTO article_embeddings`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `int`
- **Occurrences:** 1
- **Context:** `type=int,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `integer`
- **Occurrences:** 3
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `integrityerror`
- **Occurrences:** 1
- **Context:** `except sqlite3.IntegrityError:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `INSERT INTO article_embeddings`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `isoformat`
- **Occurrences:** 1
- **Context:** `params = (article_id, embedding_blob, model, datetime.now().isoformat())`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## K

### `KEY`
- **Occurrences:** 6
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Key`
- **Occurrences:** 6
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `key`
- **Occurrences:** 6
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## L

### `LIMIT`
- **Occurrences:** 4
- **Context:** `def get_articles_without_embeddings(tracking_db_path, limit=20):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `len`
- **Occurrences:** 5
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `limit`
- **Occurrences:** 4
- **Context:** `def get_articles_without_embeddings(tracking_db_path, limit=20):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `load_api_key`
- **Occurrences:** 2
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## M

### `mark_articles_as_processing`
- **Occurrences:** 2
- **Context:** `def mark_articles_as_processing(tracking_db_path, article_ids):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `marking`
- **Occurrences:** 3
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `model`
- **Occurrences:** 8
- **Context:** `def generate_embedding(client, text, model=EMBEDDING_MODEL):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `more`
- **Occurrences:** 1
- **Context:** `print("No more articles to process")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## N

### `NOT`
- **Occurrences:** 13
- **Context:** `table_exists = cursor.fetchone() is not None`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Note`
- **Occurrences:** 1
- **Context:** `print("Note: embedding_status column doesn't exist in crawled_articles table.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Number`
- **Occurrences:** 1
- **Context:** `help="Number of articles to process in each batch",`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `name`
- **Occurrences:** 2
- **Context:** `SELECT name FROM sqlite_master`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `ncontent`
- **Occurrences:** 1
- **Context:** `full_text = f"Title: {title}\n\nSummary: {summary}\n\nContent: {content}"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `need`
- **Occurrences:** 1
- **Context:** `print("No articles found that need embeddings")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `nembedding`
- **Occurrences:** 1
- **Context:** `print("\nEmbedding Generation Statistics:")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `non`
- **Occurrences:** 2
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `not`
- **Occurrences:** 13
- **Context:** `table_exists = cursor.fetchone() is not None`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `note`
- **Occurrences:** 1
- **Context:** `print("Note: embedding_status column doesn't exist in crawled_articles table.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `params = (article_id, embedding_blob, model, datetime.now().isoformat())`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `nprocessing`
- **Occurrences:** 1
- **Context:** `print(f"\nProcessing batch {i + 1}/{total_batches}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `nsummary`
- **Occurrences:** 1
- **Context:** `full_text = f"Title: {title}\n\nSummary: {summary}\n\nContent: {content}"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `number`
- **Occurrences:** 1
- **Context:** `help="Number of articles to process in each batch",`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## O

### `ORDER`
- **Occurrences:** 1
- **Context:** `ORDER BY ca.published_date DESC`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `OpenAI`
- **Occurrences:** 7
- **Context:** `from openai import OpenAI`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `openai`
- **Occurrences:** 7
- **Context:** `from openai import OpenAI`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `openai_api_key`
- **Occurrences:** 9
- **Context:** `def process_articles_for_embedding(tracking_db_path=None, openai_api_key=None, batch_size=20, delay_...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `ORDER BY ca.published_date DESC`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `overrides`
- **Occurrences:** 1
- **Context:** `parser.add_argument("--api_key", help="OpenAI API Key (overrides environment variables)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## P

### `PRAGMA`
- **Occurrences:** 1
- **Context:** `cursor.execute("PRAGMA table_info(crawled_articles)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `PRIMARY`
- **Occurrences:** 1
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Please`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `params`
- **Occurrences:** 2
- **Context:** `params = (article_id, embedding_blob, model, datetime.now().isoformat())`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `parse_args`
- **Occurrences:** 1
- **Context:** `return parser.parse_args()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `parse_arguments`
- **Occurrences:** 2
- **Context:** `def parse_arguments():`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `parser`
- **Occurrences:** 4
- **Context:** `parser = argparse.ArgumentParser(description="Generate embeddings for processed articles")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `placeholders`
- **Occurrences:** 2
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `please`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `pragma`
- **Occurrences:** 1
- **Context:** `cursor.execute("PRAGMA table_info(crawled_articles)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `prepare_article_text`
- **Occurrences:** 2
- **Context:** `def prepare_article_text(article):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `primary`
- **Occurrences:** 1
- **Context:** `id INTEGER PRIMARY KEY AUTOINCREMENT,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `print`
- **Occurrences:** 23
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `print_stats`
- **Occurrences:** 2
- **Context:** `def print_stats(stats):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `process`
- **Occurrences:** 2
- **Context:** `help="Number of articles to process in each batch",`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `process_articles_for_embedding`
- **Occurrences:** 2
- **Context:** `def process_articles_for_embedding(tracking_db_path=None, openai_api_key=None, batch_size=20, delay_...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `process_in_batches`
- **Occurrences:** 2
- **Context:** `def process_in_batches(`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `processed`
- **Occurrences:** 3
- **Context:** `WHERE ca.processed = 1`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `processing`
- **Occurrences:** 3
- **Context:** `SET embedding_status = 'processing'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `published_date`
- **Occurrences:** 1
- **Context:** `ORDER BY ca.published_date DESC`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## Q

### `query`
- **Occurrences:** 6
- **Context:** `query = """`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## R

### `REFERENCES`
- **Occurrences:** 1
- **Context:** `FOREIGN KEY (article_id) REFERENCES crawled_articles(id)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `raise`
- **Occurrences:** 2
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `random`
- **Occurrences:** 2
- **Context:** `import random`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `range`
- **Occurrences:** 1
- **Context:** `for i in range(total_batches):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `references`
- **Occurrences:** 1
- **Context:** `FOREIGN KEY (article_id) REFERENCES crawled_articles(id)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `required`
- **Occurrences:** 2
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `response`
- **Occurrences:** 2
- **Context:** `response = client.embeddings.create(input=text, model=model)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `rowcount`
- **Occurrences:** 1
- **Context:** `return cursor.rowcount`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## S

### `SELECT`
- **Occurrences:** 3
- **Context:** `SELECT name FROM sqlite_master`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `SET`
- **Occurrences:** 2
- **Context:** `SET embedding_status = 'processing'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Skipping`
- **Occurrences:** 1
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Statistics`
- **Occurrences:** 1
- **Context:** `print("\nEmbedding Generation Statistics:")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Successfully`
- **Occurrences:** 3
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `seconds`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `select`
- **Occurrences:** 3
- **Context:** `SELECT name FROM sqlite_master`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `SET embedding_status = 'processing'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `skipping`
- **Occurrences:** 1
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `sleep`
- **Occurrences:** 2
- **Context:** `time.sleep(delay)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `small`
- **Occurrences:** 1
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `sqlite3`
- **Occurrences:** 2
- **Context:** `import sqlite3`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `sqlite_master`
- **Occurrences:** 1
- **Context:** `SELECT name FROM sqlite_master`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `statistics`
- **Occurrences:** 1
- **Context:** `print("\nEmbedding Generation Statistics:")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `stats`
- **Occurrences:** 12
- **Context:** `stats = {"total_articles": len(articles), "success_count": 0, "failed_count": 0}`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `step`
- **Occurrences:** 1
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `store`
- **Occurrences:** 1
- **Context:** `print(f"Failed to store embedding for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `store_embedding`
- **Occurrences:** 2
- **Context:** `def store_embedding(tracking_db_path, article_id, embedding, model):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `stored`
- **Occurrences:** 1
- **Context:** `print(f"Successfully stored embedding for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `storing`
- **Occurrences:** 1
- **Context:** `print(f"Error storing embedding: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `str`
- **Occurrences:** 4
- **Context:** `print(f"Error marking articles as processing: {str(e)}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `success`
- **Occurrences:** 3
- **Context:** `AND ca.ai_status = 'success'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `success_count`
- **Occurrences:** 7
- **Context:** `return {"total_articles": 0, "success_count": 0, "failed_count": 0}`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `successfully`
- **Occurrences:** 3
- **Context:** `print("Article embeddings table created successfully.")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `summary`
- **Occurrences:** 4
- **Context:** `SELECT ca.id, ca.title, ca.summary, ca.content`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## T

### `TABLE`
- **Occurrences:** 5
- **Context:** `WHERE type='table' AND name='article_embeddings'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `TEXT`
- **Occurrences:** 7
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Title`
- **Occurrences:** 6
- **Context:** `SELECT ca.id, ca.title, ca.summary, ca.content`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Total`
- **Occurrences:** 1
- **Context:** `print(f"Total articles processed: {stats['total_articles']}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `table`
- **Occurrences:** 5
- **Context:** `WHERE type='table' AND name='article_embeddings'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `table_exists`
- **Occurrences:** 2
- **Context:** `table_exists = cursor.fetchone() is not None`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `table_info`
- **Occurrences:** 1
- **Context:** `cursor.execute("PRAGMA table_info(crawled_articles)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `text`
- **Occurrences:** 7
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `print("No articles found that need embeddings")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `this`
- **Occurrences:** 2
- **Context:** `print("Skipping article marking step (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `time`
- **Occurrences:** 3
- **Context:** `import time`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `title`
- **Occurrences:** 6
- **Context:** `SELECT ca.id, ca.title, ca.summary, ca.content`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `tobytes`
- **Occurrences:** 1
- **Context:** `embedding_blob = np.array(embedding, dtype=np.float32).tobytes()`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `print(f"Total articles processed: {stats['total_articles']}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `total_articles`
- **Occurrences:** 7
- **Context:** `return {"total_articles": 0, "success_count": 0, "failed_count": 0}`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `total_batches`
- **Occurrences:** 5
- **Context:** `total_batches=1,`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `total_stats`
- **Occurrences:** 5
- **Context:** `total_stats = {"total_articles": 0, "success_count": 0, "failed_count": 0}`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `tracking_db_path`
- **Occurrences:** 20
- **Context:** `def create_embedding_table(tracking_db_path):`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `try`
- **Occurrences:** 4
- **Context:** `try:`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `type`
- **Occurrences:** 2
- **Context:** `WHERE type='table' AND name='article_embeddings'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## U

### `UPDATE`
- **Occurrences:** 1
- **Context:** `UPDATE crawled_articles`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `uniform`
- **Occurrences:** 1
- **Context:** `delay = random.uniform(delay_range[0], delay_range[1])`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `update`
- **Occurrences:** 1
- **Context:** `UPDATE crawled_articles`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `utils.load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## V

### `VALUES`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, 0)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `ValueError`
- **Occurrences:** 2
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `valueerror`
- **Occurrences:** 2
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `values`
- **Occurrences:** 1
- **Context:** `VALUES (?, ?, ?, ?, 0)`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `variables`
- **Occurrences:** 1
- **Context:** `parser.add_argument("--api_key", help="OpenAI API Key (overrides environment variables)")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `via`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## W

### `WHERE`
- **Occurrences:** 4
- **Context:** `WHERE type='table' AND name='article_embeddings'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Waiting`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `Warning`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Embedding already exists for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `waiting`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `warning`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Embedding already exists for article {article_id}")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `where`
- **Occurrences:** 4
- **Context:** `WHERE type='table' AND name='article_embeddings'`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `without`
- **Occurrences:** 1
- **Context:** `print("Continuing without marking articles (this is non-critical).")`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [embedding_processor.py docs](./embedding_processor_docs.md)

