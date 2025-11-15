# search_articles.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/search_articles.py`

**Total Keywords:** 155


## A

### `Agent`
- **Occurrences:** 7
- **Context:** `from agno.agent import Agent`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Articles`
- **Occurrences:** 4
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `agent`
- **Occurrences:** 7
- **Context:** `from agno.agent import Agent`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `agno`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `agno.agent`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `clauses.append("(ca.title LIKE ? OR ca.content LIKE ? OR ca.summary LIKE ?)")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `approach`
- **Occurrences:** 1
- **Context:** `return "I encountered a database error while searching. Would you like to try a different approach?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `article`
- **Occurrences:** 6
- **Context:** `for article in results:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `article_categories`
- **Occurrences:** 1
- **Context:** `cursor = conn.execute("SELECT category_name FROM article_categories WHERE article_id = ?", (article_...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `article_id`
- **Occurrences:** 3
- **Context:** `def get_article_categories(conn, article_id):`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `articles`
- **Occurrences:** 4
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## B

### `base_query`
- **Occurrences:** 2
- **Context:** `base_query = """`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `bassed`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## C

### `COALESCE`
- **Occurrences:** 1
- **Context:** `COALESCE(ca.summary, ca.content) as content,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `can`
- **Occurrences:** 1
- **Context:** `The agent can pass either a string topic or a list of search terms.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `careful`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `categories`
- **Occurrences:** 2
- **Context:** `article["categories"] = get_article_categories(conn, article["id"])`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `category_name`
- **Occurrences:** 2
- **Context:** `cursor = conn.execute("SELECT category_name FROM article_categories WHERE article_id = ?", (article_...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `clauses`
- **Occurrences:** 3
- **Context:** `clauses = []`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `coalesce`
- **Occurrences:** 1
- **Context:** `COALESCE(ca.summary, ca.content) as content,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `col`
- **Occurrences:** 2
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `conn`
- **Occurrences:** 8
- **Context:** `with sqlite3.connect(f"file:{db_path}?mode=ro", uri=True) as conn:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `connect`
- **Occurrences:** 1
- **Context:** `with sqlite3.connect(f"file:{db_path}?mode=ro", uri=True) as conn:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `content`
- **Occurrences:** 3
- **Context:** `COALESCE(ca.summary, ca.content) as content,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `crawled_articles`
- **Occurrences:** 1
- **Context:** `FROM crawled_articles ca`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `cursor`
- **Occurrences:** 6
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## D

### `DESC`
- **Occurrences:** 1
- **Context:** `query = base_query + " OR ".join(clauses) + ") ORDER BY ca.published_date DESC LIMIT ?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `DISTINCT`
- **Occurrences:** 1
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `database`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `db_path`
- **Occurrences:** 2
- **Context:** `db_path = get_tracking_db_path()`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `def`
- **Occurrences:** 3
- **Context:** `def search_articles(agent: Agent, terms: Union[str, List[str]]) -> str:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `desc`
- **Occurrences:** 1
- **Context:** `query = base_query + " OR ".join(clauses) + ") ORDER BY ca.published_date DESC LIMIT ?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `return [dict(row) for row in cursor.fetchall()]`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `different`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `direct`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `distinct`
- **Occurrences:** 1
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `dumps`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## E

### `Either`
- **Occurrences:** 2
- **Context:** `The agent can pass either a string topic or a list of search terms.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Error`
- **Occurrences:** 3
- **Context:** `print(f"Error searching articles: {e}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `either`
- **Occurrences:** 2
- **Context:** `The agent can pass either a string topic or a list of search terms.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `return "I encountered a database error while searching. Would you like to try a different approach?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `enumerate`
- **Occurrences:** 1
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `error`
- **Occurrences:** 3
- **Context:** `print(f"Error searching articles: {e}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `except`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `execute`
- **Occurrences:** 2
- **Context:** `cursor = conn.execute(query, params)`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `execute_simple_search`
- **Occurrences:** 2
- **Context:** `results = execute_simple_search(conn, search_terms, limit)`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `extend`
- **Occurrences:** 1
- **Context:** `params.extend([like_term, like_term, like_term])`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## F

### `Found`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `feed_id`
- **Occurrences:** 1
- **Context:** `ca.source_id, ca.feed_id`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `fetchall`
- **Occurrences:** 2
- **Context:** `return [dict(row) for row in cursor.fetchall()]`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `fetching`
- **Occurrences:** 1
- **Context:** `print(f"Error fetching article categories: {e}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `file`
- **Occurrences:** 1
- **Context:** `with sqlite3.connect(f"file:{db_path}?mode=ro", uri=True) as conn:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `formatted`
- **Occurrences:** 1
- **Context:** `A formatted string response with the search results`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `found`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## G

### `get`
- **Occurrences:** 1
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `get_article_categories`
- **Occurrences:** 2
- **Context:** `article["categories"] = get_article_categories(conn, article["id"])`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `get_tracking_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## I

### `Internal`
- **Occurrences:** 1
- **Context:** `print(f"Search Internal Articles terms: {terms}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `idx`
- **Occurrences:** 2
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `ignore`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `indent`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `instance`
- **Occurrences:** 1
- **Context:** `agent: The agent instance`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `internal`
- **Occurrences:** 1
- **Context:** `print(f"Search Internal Articles terms: {terms}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `invalid`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `is_scrapping_required`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `isinstance`
- **Occurrences:** 1
- **Context:** `search_terms = terms if isinstance(terms, list) else [terms]`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `query = base_query + " OR ".join(clauses) + ") ORDER BY ca.published_date DESC LIMIT ?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `json`
- **Occurrences:** 2
- **Context:** `import json`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## L

### `LIKE`
- **Occurrences:** 5
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `LIMIT`
- **Occurrences:** 5
- **Context:** `limit = 3`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `List`
- **Occurrences:** 5
- **Context:** `from typing import List, Union`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `lambda`
- **Occurrences:** 1
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `like`
- **Occurrences:** 5
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `like_term`
- **Occurrences:** 4
- **Context:** `like_term = f"%{term}%"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `limit`
- **Occurrences:** 5
- **Context:** `limit = 3`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `list`
- **Occurrences:** 5
- **Context:** `from typing import List, Union`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## M

### `might`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `mode`
- **Occurrences:** 1
- **Context:** `with sqlite3.connect(f"file:{db_path}?mode=ro", uri=True) as conn:`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## N

### `not`
- **Occurrences:** 1
- **Context:** `if not results:`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## O

### `ORDER`
- **Occurrences:** 1
- **Context:** `query = base_query + " OR ".join(clauses) + ") ORDER BY ca.published_date DESC LIMIT ?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `query = base_query + " OR ".join(clauses) + ") ORDER BY ca.published_date DESC LIMIT ?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `our`
- **Occurrences:** 1
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## P

### `params`
- **Occurrences:** 4
- **Context:** `params = []`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `The agent can pass either a string topic or a list of search terms.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `podcast`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `potential`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `print`
- **Occurrences:** 3
- **Context:** `print(f"Search Internal Articles terms: {terms}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `processed`
- **Occurrences:** 1
- **Context:** `WHERE ca.processed = 1`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `published_date`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## Q

### `quality`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `queries`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `query`
- **Occurrences:** 2
- **Context:** `query = base_query + " OR ".join(clauses) + ") ORDER BY ca.published_date DESC LIMIT ?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## R

### `Returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `related`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `relevant`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `response`
- **Occurrences:** 1
- **Context:** `A formatted string response with the search results`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `results`
- **Occurrences:** 6
- **Context:** `A formatted string response with the search results`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `resutls`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `row`
- **Occurrences:** 6
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `row_factory`
- **Occurrences:** 1
- **Context:** `conn.row_factory = lambda cursor, row: {col[0]: row[idx] for idx, col in enumerate(cursor.descriptio...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## S

### `SELECT`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `SQL`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Search`
- **Occurrences:** 6
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Source`
- **Occurrences:** 1
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `search`
- **Occurrences:** 6
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `search_articles`
- **Occurrences:** 1
- **Context:** `def search_articles(agent: Agent, terms: Union[str, List[str]]) -> str:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `search_terms`
- **Occurrences:** 2
- **Context:** `search_terms = terms if isinstance(terms, list) else [terms]`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `searching`
- **Occurrences:** 2
- **Context:** `print(f"Error searching articles: {e}")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `select`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `single`
- **Occurrences:** 1
- **Context:** `terms: Either a single topic string or a list of search terms`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `source`
- **Occurrences:** 1
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `source_id`
- **Occurrences:** 2
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `source_name`
- **Occurrences:** 1
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `sources`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `sql`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `sqlite3`
- **Occurrences:** 2
- **Context:** `import sqlite3`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `str`
- **Occurrences:** 3
- **Context:** `def search_articles(agent: Agent, terms: Union[str, List[str]]) -> str:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `string`
- **Occurrences:** 3
- **Context:** `The agent can pass either a string topic or a list of search terms.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `summary`
- **Occurrences:** 2
- **Context:** `COALESCE(ca.summary, ca.content) as content,`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## T

### `term`
- **Occurrences:** 2
- **Context:** `for term in terms:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `terms`
- **Occurrences:** 11
- **Context:** `def search_articles(agent: Agent, terms: Union[str, List[str]]) -> str:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `text`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `title`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `topic`
- **Occurrences:** 5
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `try`
- **Occurrences:** 4
- **Context:** `try:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Union`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## U

### `URLs`
- **Occurrences:** 1
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Union`
- **Occurrences:** 2
- **Context:** `from typing import List, Union`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Unknown`
- **Occurrences:** 1
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `union`
- **Occurrences:** 2
- **Context:** `from typing import List, Union`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `article["source_name"] = article.get("source_id", "Unknown Source")`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `uri`
- **Occurrences:** 1
- **Context:** `with sqlite3.connect(f"file:{db_path}?mode=ro", uri=True) as conn:`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `url`
- **Occurrences:** 1
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date,`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `urls`
- **Occurrences:** 1
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `Search for articles related to a podcast topic using direct SQL queries.`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## W

### `WHERE`
- **Occurrences:** 2
- **Context:** `WHERE ca.processed = 1`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `Would`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `where`
- **Occurrences:** 2
- **Context:** `WHERE ca.processed = 1`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `return "I encountered a database error while searching. Would you like to try a different approach?"`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `would`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)


## Y

### `you`
- **Occurrences:** 2
- **Context:** `return "No relevant articles found in our database. Would you like to try a different topic or provi...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

### `your`
- **Occurrences:** 1
- **Context:** `return f"is_scrapping_required: False, Found {len(results)}, {json.dumps(results, indent=2)} potenti...`
- **See:** [search_articles.py docs](./search_articles_docs.md)

