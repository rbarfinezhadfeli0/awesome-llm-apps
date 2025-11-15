# social_media_search.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social_media_search.py`

**Total Keywords:** 139


## A

### `Agent`
- **Occurrences:** 11
- **Context:** `from agno.agent import Agent`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `Args`
- **Occurrences:** 2
- **Context:** `Args:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `agent`
- **Occurrences:** 11
- **Context:** `from agno.agent import Agent`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `agno`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `agno.agent`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `results.append(result)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `args`
- **Occurrences:** 2
- **Context:** `Args:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## C

### `COALESCE`
- **Occurrences:** 3
- **Context:** `(COALESCE(engagement_like_count, 0) +`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `categories`
- **Occurrences:** 4
- **Context:** `categories LIKE '%"news"%'`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `conn.close()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `coalesce`
- **Occurrences:** 3
- **Context:** `(COALESCE(engagement_like_count, 0) +`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_db_path`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `conn`
- **Occurrences:** 8
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `connect`
- **Occurrences:** 1
- **Context:** `conn = sqlite3.connect(db_path)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `contextlib`
- **Occurrences:** 1
- **Context:** `from contextlib import contextmanager`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `contextmanager`
- **Occurrences:** 2
- **Context:** `from contextlib import contextmanager`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `cursor`
- **Occurrences:** 8
- **Context:** `cursor = conn.cursor()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## D

### `DESC`
- **Occurrences:** 3
- **Context:** `ORDER BY datetime(post_timestamp) DESC`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `database`
- **Occurrences:** 2
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `date_from`
- **Occurrences:** 4
- **Context:** `date_from = (datetime.now() - timedelta(days=days_back)).isoformat()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `datetime`
- **Occurrences:** 10
- **Context:** `from datetime import datetime, timedelta`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `days`
- **Occurrences:** 4
- **Context:** `date_from = (datetime.now() - timedelta(days=days_back)).isoformat()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `days_back`
- **Occurrences:** 6
- **Context:** `days_back: int = 7`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_db_path`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `db_path`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path("social_media_db")`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `def`
- **Occurrences:** 3
- **Context:** `def get_social_media_db():`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `default`
- **Occurrences:** 2
- **Context:** `limit: Maximum number of results to return (default: 10)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `desc`
- **Occurrences:** 3
- **Context:** `ORDER BY datetime(post_timestamp) DESC`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `description`
- **Occurrences:** 2
- **Context:** `"description": row["post_text"][:200] + "..." if len(row["post_text"]) > 200 else row["post_text"],`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `dumps`
- **Occurrences:** 2
- **Context:** `return f"Found {len(results)} positive news posts. {json.dumps({'results': results}, indent=2)}"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## E

### `Error`
- **Occurrences:** 2
- **Context:** `return f"Error searching social media database: {str(e)}"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `Exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `engagement_like_count`
- **Occurrences:** 1
- **Context:** `(COALESCE(engagement_like_count, 0) +`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `engagement_reply_count`
- **Occurrences:** 1
- **Context:** `COALESCE(engagement_reply_count, 0)) DESC,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `engagement_retweet_count`
- **Occurrences:** 1
- **Context:** `COALESCE(engagement_retweet_count, 0) +`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `error`
- **Occurrences:** 2
- **Context:** `return f"Error searching social media database: {str(e)}"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `except`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `execute`
- **Occurrences:** 2
- **Context:** `cursor.execute(sql_query, (date_from, search_term, search_term, limit))`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `expected`
- **Occurrences:** 1
- **Context:** `Search results matching agent's expected format`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `extact`
- **Occurrences:** 1
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## F

### `Found`
- **Occurrences:** 4
- **Context:** `return f"No positive news posts found for '{topic}' in the last {days_back} days."`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `fetchall`
- **Occurrences:** 2
- **Context:** `rows = cursor.fetchall()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `fields`
- **Occurrences:** 1
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `format`
- **Occurrences:** 2
- **Context:** `Search results matching agent's expected format`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `found`
- **Occurrences:** 4
- **Context:** `return f"No positive news posts found for '{topic}' in the last {days_back} days."`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## G

### `Get`
- **Occurrences:** 1
- **Context:** `Get trending positive news posts from social media.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `get`
- **Occurrences:** 1
- **Context:** `Get trending positive news posts from social media.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `get_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_db_path`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `get_social_media_db`
- **Occurrences:** 3
- **Context:** `def get_social_media_db():`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `getting`
- **Occurrences:** 1
- **Context:** `return f"Error getting trending news: {str(e)}"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## H

### `here`
- **Occurrences:** 1
- **Context:** `print("here...")`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `https`
- **Occurrences:** 2
- **Context:** `"url": row["post_url"] or f"https://{row['platform']}/post/{row['post_id']}",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## I

### `indent`
- **Occurrences:** 2
- **Context:** `return f"Found {len(results)} positive news posts. {json.dumps({'results': results}, indent=2)}"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `instance`
- **Occurrences:** 2
- **Context:** `agent: The agent instance`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `int`
- **Occurrences:** 3
- **Context:** `def social_media_search(agent: Agent, topic: str, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `is_scrapping_required`
- **Occurrences:** 2
- **Context:** `"is_scrapping_required": False,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `isoformat`
- **Occurrences:** 2
- **Context:** `date_from = (datetime.now() - timedelta(days=days_back)).isoformat()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## J

### `json`
- **Occurrences:** 3
- **Context:** `import json`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## K

### `keyword`
- **Occurrences:** 1
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## L

### `LIKE`
- **Occurrences:** 4
- **Context:** `categories LIKE '%"news"%'`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `LIMIT`
- **Occurrences:** 9
- **Context:** `def social_media_search(agent: Agent, topic: str, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `last`
- **Occurrences:** 2
- **Context:** `return f"No positive news posts found for '{topic}' in the last {days_back} days."`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `len`
- **Occurrences:** 3
- **Context:** `"description": row["post_text"][:200] + "..." if len(row["post_text"]) > 200 else row["post_text"],`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `like`
- **Occurrences:** 4
- **Context:** `categories LIKE '%"news"%'`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `limit`
- **Occurrences:** 9
- **Context:** `def social_media_search(agent: Agent, topic: str, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## M

### `Maximum`
- **Occurrences:** 2
- **Context:** `limit: Maximum number of results to return (default: 10)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `Media`
- **Occurrences:** 6
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `matching`
- **Occurrences:** 1
- **Context:** `Search results matching agent's expected format`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `maximum`
- **Occurrences:** 2
- **Context:** `limit: Maximum number of results to return (default: 10)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `media`
- **Occurrences:** 6
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `minimal`
- **Occurrences:** 1
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## N

### `News`
- **Occurrences:** 13
- **Context:** `print(f"Social Media News Search: {topic}")`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `needs`
- **Occurrences:** 1
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `news`
- **Occurrences:** 13
- **Context:** `print(f"Social Media News Search: {topic}")`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `not`
- **Occurrences:** 2
- **Context:** `if not rows:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `now`
- **Occurrences:** 2
- **Context:** `date_from = (datetime.now() - timedelta(days=days_back)).isoformat()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `number`
- **Occurrences:** 2
- **Context:** `limit: Maximum number of results to return (default: 10)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## O

### `ORDER`
- **Occurrences:** 2
- **Context:** `ORDER BY datetime(post_timestamp) DESC`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `order`
- **Occurrences:** 2
- **Context:** `ORDER BY datetime(post_timestamp) DESC`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## P

### `phrase`
- **Occurrences:** 1
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `platform`
- **Occurrences:** 6
- **Context:** `platform`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `positive`
- **Occurrences:** 8
- **Context:** `AND sentiment = 'positive'`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `post_id`
- **Occurrences:** 6
- **Context:** `post_id,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `post_text`
- **Occurrences:** 7
- **Context:** `post_text,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `post_timestamp`
- **Occurrences:** 8
- **Context:** `post_timestamp,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `post_url`
- **Occurrences:** 4
- **Context:** `post_url,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `posts`
- **Occurrences:** 8
- **Context:** `FROM posts`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `print`
- **Occurrences:** 4
- **Context:** `print(f"Social Media News Search: {topic}")`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `published_date`
- **Occurrences:** 2
- **Context:** `"published_date": row["post_timestamp"],`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## R

### `Returns`
- **Occurrences:** 4
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `Row`
- **Occurrences:** 19
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `required`
- **Occurrences:** 1
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `result`
- **Occurrences:** 4
- **Context:** `result = {`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `results`
- **Occurrences:** 14
- **Context:** `limit: Maximum number of results to return (default: 10)`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `returns`
- **Occurrences:** 4
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `row`
- **Occurrences:** 19
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `row_factory`
- **Occurrences:** 1
- **Context:** `conn.row_factory = sqlite3.Row`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `rows`
- **Occurrences:** 6
- **Context:** `rows = cursor.fetchall()`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## S

### `SELECT`
- **Occurrences:** 2
- **Context:** `SELECT`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `Search`
- **Occurrences:** 5
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `Social`
- **Occurrences:** 6
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `search`
- **Occurrences:** 5
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `search_term`
- **Occurrences:** 3
- **Context:** `search_term = f"%{topic}%"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `searching`
- **Occurrences:** 1
- **Context:** `return f"Error searching social media database: {str(e)}"`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `select`
- **Occurrences:** 2
- **Context:** `SELECT`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `selection`
- **Occurrences:** 1
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `sentiment`
- **Occurrences:** 2
- **Context:** `AND sentiment = 'positive'`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `social`
- **Occurrences:** 6
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `social_`
- **Occurrences:** 2
- **Context:** `"id": f"social_{row['post_id']}",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `social_media_db`
- **Occurrences:** 2
- **Context:** `db_path = get_db_path("social_media_db")`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `social_media_search`
- **Occurrences:** 1
- **Context:** `def social_media_search(agent: Agent, topic: str, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `social_media_trending`
- **Occurrences:** 1
- **Context:** `"source_id": "social_media_trending",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `social_media_trending_search`
- **Occurrences:** 2
- **Context:** `def social_media_trending_search(agent: Agent, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `source`
- **Occurrences:** 1
- **Context:** `Returns minimal fields required for source selection.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `source_id`
- **Occurrences:** 2
- **Context:** `"source_id": "social_media_db",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `source_name`
- **Occurrences:** 2
- **Context:** `"source_name": f"{row['platform'].title()}",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `sql_query`
- **Occurrences:** 2
- **Context:** `sql_query = """`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `sqlite3`
- **Occurrences:** 3
- **Context:** `import sqlite3`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `standard`
- **Occurrences:** 1
- **Context:** `Returns trending news posts in standard results format.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `str`
- **Occurrences:** 5
- **Context:** `def social_media_search(agent: Agent, topic: str, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## T

### `Trending`
- **Occurrences:** 9
- **Context:** `Get trending positive news posts from social media.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `texts`
- **Occurrences:** 1
- **Context:** `Search social media database for the given topic on social media post texts, so topic needs to be ex...`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `timedelta`
- **Occurrences:** 3
- **Context:** `from datetime import datetime, timedelta`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `title`
- **Occurrences:** 2
- **Context:** `"source_name": f"{row['platform'].title()}",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `topic`
- **Occurrences:** 8
- **Context:** `def social_media_search(agent: Agent, topic: str, limit: int = 10) -> str:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `trending`
- **Occurrences:** 9
- **Context:** `Get trending positive news posts from social media.`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `trending_sql`
- **Occurrences:** 2
- **Context:** `trending_sql = """`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `try`
- **Occurrences:** 3
- **Context:** `try:`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## U

### `url`
- **Occurrences:** 2
- **Context:** `"url": row["post_url"] or f"https://{row['platform']}/post/{row['post_id']}",`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `user_display_name`
- **Occurrences:** 3
- **Context:** `user_display_name,`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## W

### `WHERE`
- **Occurrences:** 2
- **Context:** `WHERE`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `where`
- **Occurrences:** 2
- **Context:** `WHERE`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## Y

### `yield`
- **Occurrences:** 1
- **Context:** `yield conn`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [social_media_search.py docs](./social_media_search_docs.md)

