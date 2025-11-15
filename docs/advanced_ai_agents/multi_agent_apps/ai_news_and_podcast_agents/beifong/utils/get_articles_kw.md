# get_articles.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/get_articles.py`

**Total Keywords:** 203


## A

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `additional`
- **Occurrences:** 1
- **Context:** `"{'terms': ['term1','term2',...]}. no additional keys or text."`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `adjust`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `adjusted_date`
- **Occurrences:** 2
- **Context:** `adjusted_date = (from_date_obj - timedelta(days=days_fallback)).isoformat()`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `analyze`
- **Occurrences:** 1
- **Context:** `"analyze the user's request and extract up to "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `api_key`
- **Occurrences:** 5
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `append`
- **Occurrences:** 4
- **Context:** `term_clauses.append("(ca.title LIKE ? OR ca.content LIKE ? OR ca.summary LIKE ?)")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `article`
- **Occurrences:** 10
- **Context:** `for article in results:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `article_categories`
- **Occurrences:** 2
- **Context:** `LEFT JOIN article_categories ac ON ca.id = ac.article_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `article_id`
- **Occurrences:** 4
- **Context:** `LEFT JOIN article_categories ac ON ca.id = ac.article_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `articles`
- **Occurrences:** 5
- **Context:** `print(f"Error searching articles: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## B

### `Broader`
- **Occurrences:** 2
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `base_query`
- **Occurrences:** 3
- **Context:** `base_query = """`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `bool`
- **Occurrences:** 2
- **Context:** `use_categories: bool = True,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `broad`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `broader`
- **Occurrences:** 2
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `broader_results`
- **Occurrences:** 4
- **Context:** `broader_results = _execute_search(`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## C

### `Could`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `categories`
- **Occurrences:** 2
- **Context:** `article["categories"] = _get_article_categories(cursor, article["id"])`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `category`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `category_name`
- **Occurrences:** 3
- **Context:** `term_clauses.append("(ac.category_name LIKE ?)")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `chances`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `chat`
- **Occurrences:** 1
- **Context:** `resp = client.chat.completions.create(`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `choices`
- **Occurrences:** 1
- **Context:** `parsed = json.loads(resp.choices[0].message.content.strip())`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `clauses`
- **Occurrences:** 3
- **Context:** `clauses, params = [], [from_date]`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `client`
- **Occurrences:** 2
- **Context:** `client = openai.OpenAI(api_key=api_key)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `conn.close()`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `completions`
- **Occurrences:** 1
- **Context:** `resp = client.chat.completions.create(`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `concepts`
- **Occurrences:** 1
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `conn`
- **Occurrences:** 4
- **Context:** `conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `connect`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `content`
- **Occurrences:** 6
- **Context:** `{"role": "system", "content": system_msg},`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `could`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `crawled_articles`
- **Occurrences:** 2
- **Context:** `FROM crawled_articles ca`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `resp = client.chat.completions.create(`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `cursor`
- **Occurrences:** 17
- **Context:** `cursor = conn.cursor()`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## D

### `DESC`
- **Occurrences:** 1
- **Context:** `sql = f"{base_query} AND ({where}) ORDER BY ca.published_date DESC LIMIT {limit}"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `DISTINCT`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `Dict`
- **Occurrences:** 4
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `date`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `datetime`
- **Occurrences:** 4
- **Context:** `from datetime import datetime, timedelta`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `days`
- **Occurrences:** 1
- **Context:** `adjusted_date = (from_date_obj - timedelta(days=days_fallback)).isoformat()`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `days_fallback`
- **Occurrences:** 3
- **Context:** `days_fallback=0,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `db_path`
- **Occurrences:** 2
- **Context:** `db_path: str,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `desc`
- **Occurrences:** 1
- **Context:** `sql = f"{base_query} AND ({where}) ORDER BY ca.published_date DESC LIMIT {limit}"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `dict`
- **Occurrences:** 4
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `distinct`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## E

### `Error`
- **Occurrences:** 5
- **Context:** `print(f"Error extracting search terms: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `Exception`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif feed_id and feed_id in source_names:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `error`
- **Occurrences:** 5
- **Context:** `print(f"Error extracting search terms: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `exact`
- **Occurrences:** 1
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `except`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `exception`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `execute`
- **Occurrences:** 4
- **Context:** `cursor.execute(sql, params)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `extend`
- **Occurrences:** 1
- **Context:** `params.extend([like, like, like])`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `extract`
- **Occurrences:** 1
- **Context:** `"analyze the user's request and extract up to "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `extract_search_terms`
- **Occurrences:** 2
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `extracting`
- **Occurrences:** 1
- **Context:** `print(f"Error extracting search terms: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## F

### `fallback`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `fallback_to_broader`
- **Occurrences:** 2
- **Context:** `fallback_to_broader: bool = True,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `feed`
- **Occurrences:** 1
- **Context:** `print(f"Error fetching feed source names: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `feed_id`
- **Occurrences:** 9
- **Context:** `ca.source_id, ca.feed_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `feed_ids`
- **Occurrences:** 8
- **Context:** `feed_ids = {a.get("feed_id") for a in articles if a.get("feed_id")}`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `fetchall`
- **Occurrences:** 4
- **Context:** `return [dict(row) for row in cursor.fetchall()]`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `fetching`
- **Occurrences:** 3
- **Context:** `print(f"Error fetching source names: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `file`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `focus`
- **Occurrences:** 1
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `following`
- **Occurrences:** 1
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `print(f"Broader search found {len(broader_results)} results")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `from_date`
- **Occurrences:** 9
- **Context:** `from_date: str = None,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `from_date_obj`
- **Occurrences:** 2
- **Context:** `from_date_obj = datetime.fromisoformat(from_date.replace("Z", "").split("+")[0])`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `fromisoformat`
- **Occurrences:** 1
- **Context:** `from_date_obj = datetime.fromisoformat(from_date.replace("Z", "").split("+")[0])`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## G

### `general`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `get`
- **Occurrences:** 7
- **Context:** `if isinstance(parsed, dict) and isinstance(parsed.get("terms"), list):`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `gpt`
- **Occurrences:** 1
- **Context:** `TOPIC_EXTRACTION_MODEL = "gpt-4o-mini"`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## H

### `hours`
- **Occurrences:** 1
- **Context:** `from_date = (datetime.now() - timedelta(hours=48)).isoformat()`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## I

### `Include`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `Initial`
- **Occurrences:** 1
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `increase`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `initial`
- **Occurrences:** 1
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `int`
- **Occurrences:** 2
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `isinstance`
- **Occurrences:** 2
- **Context:** `if isinstance(parsed, dict) and isinstance(parsed.get("terms"), list):`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `isoformat`
- **Occurrences:** 2
- **Context:** `from_date = (datetime.now() - timedelta(hours=48)).isoformat()`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## J

### `JOIN`
- **Occurrences:** 6
- **Context:** `LEFT JOIN article_categories ac ON ca.id = ac.article_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `join`
- **Occurrences:** 6
- **Context:** `LEFT JOIN article_categories ac ON ca.id = ac.article_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `json`
- **Occurrences:** 3
- **Context:** `import json`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `json_object`
- **Occurrences:** 1
- **Context:** `response_format={"type": "json_object"},`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## K

### `key`
- **Occurrences:** 1
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `keys`
- **Occurrences:** 1
- **Context:** `"{'terms': ['term1','term2',...]}. no additional keys or text."`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## L

### `LEFT`
- **Occurrences:** 1
- **Context:** `LEFT JOIN article_categories ac ON ca.id = ac.article_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `LIKE`
- **Occurrences:** 9
- **Context:** `like = f"%{term}%"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `LIMIT`
- **Occurrences:** 7
- **Context:** `limit: int = 20,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `List`
- **Occurrences:** 6
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `left`
- **Occurrences:** 1
- **Context:** `LEFT JOIN article_categories ac ON ca.id = ac.article_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `len`
- **Occurrences:** 7
- **Context:** `if fallback_to_broader and len(results) < min(5, limit):`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `like`
- **Occurrences:** 9
- **Context:** `like = f"%{term}%"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `limit`
- **Occurrences:** 7
- **Context:** `limit: int = 20,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `list`
- **Occurrences:** 6
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `parsed = json.loads(resp.choices[0].message.content.strip())`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## M

### `match`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `max_terms`
- **Occurrences:** 2
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `message`
- **Occurrences:** 1
- **Context:** `parsed = json.loads(resp.choices[0].message.content.strip())`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `messages`
- **Occurrences:** 1
- **Context:** `messages=[`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `min`
- **Occurrences:** 1
- **Context:** `if fallback_to_broader and len(results) < min(5, limit):`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `mini`
- **Occurrences:** 1
- **Context:** `TOPIC_EXTRACTION_MODEL = "gpt-4o-mini"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `mode`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `model`
- **Occurrences:** 1
- **Context:** `model=TOPIC_EXTRACTION_MODEL,`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## N

### `name`
- **Occurrences:** 4
- **Context:** `f"SELECT id, name FROM sources WHERE id IN ({placeholders})",`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `names`
- **Occurrences:** 2
- **Context:** `print(f"Error fetching source names: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `not`
- **Occurrences:** 6
- **Context:** `if not terms:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `nouns`
- **Occurrences:** 1
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `from_date = (datetime.now() - timedelta(hours=48)).isoformat()`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## O

### `ORDER`
- **Occurrences:** 1
- **Context:** `sql = f"{base_query} AND ({where}) ORDER BY ca.published_date DESC LIMIT {limit}"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `OpenAI`
- **Occurrences:** 3
- **Context:** `import openai`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `object`
- **Occurrences:** 1
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `only`
- **Occurrences:** 2
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `openai`
- **Occurrences:** 3
- **Context:** `import openai`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `operator`
- **Occurrences:** 5
- **Context:** `operator: str = "OR",`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `order`
- **Occurrences:** 1
- **Context:** `sql = f"{base_query} AND ({where}) ORDER BY ca.published_date DESC LIMIT {limit}"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `output`
- **Occurrences:** 1
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## P

### `params`
- **Occurrences:** 4
- **Context:** `clauses, params = [], [from_date]`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `parsed`
- **Occurrences:** 4
- **Context:** `parsed = json.loads(resp.choices[0].message.content.strip())`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `partial_match`
- **Occurrences:** 1
- **Context:** `partial_match=False,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `phrases`
- **Occurrences:** 1
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `placeholders`
- **Occurrences:** 4
- **Context:** `placeholders = ",".join(["?"] * len(source_ids))`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `print`
- **Occurrences:** 9
- **Context:** `print(f"Error extracting search terms: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `processed`
- **Occurrences:** 2
- **Context:** `WHERE ca.processed = 1 AND ca.published_date >= ?`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `prompt`
- **Occurrences:** 5
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `published_date`
- **Occurrences:** 5
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## R

### `Row`
- **Occurrences:** 11
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `from_date_obj = datetime.fromisoformat(from_date.replace("Z", "").split("+")[0])`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `request`
- **Occurrences:** 1
- **Context:** `"analyze the user's request and extract up to "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `resp`
- **Occurrences:** 2
- **Context:** `resp = client.chat.completions.create(`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `response_format`
- **Occurrences:** 1
- **Context:** `response_format={"type": "json_object"},`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `results`
- **Occurrences:** 12
- **Context:** `results = []`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `returned`
- **Occurrences:** 1
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `role`
- **Occurrences:** 2
- **Context:** `{"role": "system", "content": system_msg},`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `row`
- **Occurrences:** 11
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `row_factory`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## S

### `SELECT`
- **Occurrences:** 5
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `Search`
- **Occurrences:** 6
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `Source`
- **Occurrences:** 3
- **Context:** `print(f"Error fetching source names: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `schema`
- **Occurrences:** 1
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `search`
- **Occurrences:** 6
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `search_articles`
- **Occurrences:** 1
- **Context:** `def search_articles(`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `searching`
- **Occurrences:** 1
- **Context:** `print(f"Error searching articles: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `select`
- **Occurrences:** 5
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `source`
- **Occurrences:** 3
- **Context:** `print(f"Error fetching source names: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `source_feeds`
- **Occurrences:** 1
- **Context:** `FROM source_feeds sf`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `source_id`
- **Occurrences:** 10
- **Context:** `ca.source_id, ca.feed_id`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `source_ids`
- **Occurrences:** 8
- **Context:** `source_ids = {a.get("source_id") for a in articles if a.get("source_id")}`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `source_name`
- **Occurrences:** 3
- **Context:** `article["source_name"] = source_names[source_id]`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `source_names`
- **Occurrences:** 7
- **Context:** `source_names = {}`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `sources`
- **Occurrences:** 2
- **Context:** `f"SELECT id, name FROM sources WHERE id IN ({placeholders})",`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `from_date_obj = datetime.fromisoformat(from_date.replace("Z", "").split("+")[0])`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `sql`
- **Occurrences:** 2
- **Context:** `sql = f"{base_query} AND ({where}) ORDER BY ca.published_date DESC LIMIT {limit}"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `sqlite3`
- **Occurrences:** 3
- **Context:** `import sqlite3`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `str`
- **Occurrences:** 8
- **Context:** `def extract_search_terms(prompt: str, api_key: str, max_terms: int = 10) -> list:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `strip`
- **Occurrences:** 2
- **Context:** `parsed = json.loads(resp.choices[0].message.content.strip())`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `summary`
- **Occurrences:** 3
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `synonyms`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `system`
- **Occurrences:** 1
- **Context:** `{"role": "system", "content": system_msg},`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `system_msg`
- **Occurrences:** 2
- **Context:** `system_msg = (`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## T

### `Trying`
- **Occurrences:** 1
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `temperature`
- **Occurrences:** 1
- **Context:** `temperature=0.3,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `term`
- **Occurrences:** 2
- **Context:** `for term in terms:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `term1`
- **Occurrences:** 1
- **Context:** `"{'terms': ['term1','term2',...]}. no additional keys or text."`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `term2`
- **Occurrences:** 1
- **Context:** `"{'terms': ['term1','term2',...]}. no additional keys or text."`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `term_clauses`
- **Occurrences:** 5
- **Context:** `term_clauses = []`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `terms`
- **Occurrences:** 14
- **Context:** `f"{max_terms} key search terms or phrases (focus on nouns and concepts). "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `text`
- **Occurrences:** 1
- **Context:** `"{'terms': ['term1','term2',...]}. no additional keys or text."`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `"output only a json object following this exact schema: "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `timedelta`
- **Occurrences:** 3
- **Context:** `from datetime import datetime, timedelta`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `title`
- **Occurrences:** 3
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `too`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `topic_extraction_model`
- **Occurrences:** 2
- **Context:** `TOPIC_EXTRACTION_MODEL = "gpt-4o-mini"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `topics`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `try`
- **Occurrences:** 6
- **Context:** `try:`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `trying`
- **Occurrences:** 1
- **Context:** `print(f"Initial search returned only {len(results)} results. Trying broader search...")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `type`
- **Occurrences:** 1
- **Context:** `response_format={"type": "json_object"},`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Dict, Any`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## U

### `Unknown`
- **Occurrences:** 1
- **Context:** `article["source_name"] = "Unknown Source"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `article["source_name"] = "Unknown Source"`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `uri`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `url`
- **Occurrences:** 2
- **Context:** `SELECT DISTINCT ca.id, ca.title, ca.url, ca.published_date, ca.summary as content,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `use_categories`
- **Occurrences:** 6
- **Context:** `use_categories: bool = True,`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `user`
- **Occurrences:** 2
- **Context:** `"analyze the user's request and extract up to "`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## V

### `variations`
- **Occurrences:** 1
- **Context:** `"Include broad variations and synonyms to increase match chances. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `very`
- **Occurrences:** 1
- **Context:** `"For very specific topics, add general category terms too. "`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## W

### `WHERE`
- **Occurrences:** 7
- **Context:** `WHERE ca.processed = 1 AND ca.published_date >= ?`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `Warning`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `warning`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not adjust date with fallback: {e}")`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `where`
- **Occurrences:** 7
- **Context:** `WHERE ca.processed = 1 AND ca.published_date >= ?`
- **See:** [get_articles.py docs](./get_articles_docs.md)


## _

### `_add_source_names`
- **Occurrences:** 2
- **Context:** `_add_source_names(cursor, results)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `_execute_search`
- **Occurrences:** 3
- **Context:** `results = _execute_search(cursor, terms, from_date, operator, limit, use_categories)`
- **See:** [get_articles.py docs](./get_articles_docs.md)

### `_get_article_categories`
- **Occurrences:** 2
- **Context:** `article["categories"] = _get_article_categories(cursor, article["id"])`
- **See:** [get_articles.py docs](./get_articles_docs.md)

