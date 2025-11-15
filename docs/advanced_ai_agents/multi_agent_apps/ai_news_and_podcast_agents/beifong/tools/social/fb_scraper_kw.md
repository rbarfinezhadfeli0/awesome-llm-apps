# fb_scraper.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social/fb_scraper.py`

**Total Keywords:** 121


## A

### `AttributeError`
- **Occurrences:** 1
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `seen_post_ids.add(post_id)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `analysis_batch`
- **Occurrences:** 2
- **Context:** `analysis_batch = analysis_queue[:batch_size]`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `analysis_queue`
- **Occurrences:** 11
- **Context:** `def process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_post_ids, ...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `analysis_results`
- **Occurrences:** 4
- **Context:** `analysis_results = analyze_posts_sentiment(analysis_batch)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `analyze_posts_sentiment`
- **Occurrences:** 3
- **Context:** `from tools.social.x_agent import analyze_posts_sentiment`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `api`
- **Occurrences:** 1
- **Context:** `if "/api/graphql/" not in url:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `api/graphql/`
- **Occurrences:** 0
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `analysis_queue.append(post_data)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `attributeerror`
- **Occurrences:** 1
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## B

### `batch_post_ids`
- **Occurrences:** 2
- **Context:** `batch_post_ids = queue_post_ids[:batch_size]`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `batch_size`
- **Occurrences:** 6
- **Context:** `batch_size = 5`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `break`
- **Occurrences:** 1
- **Context:** `break`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `browser`
- **Occurrences:** 1
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `browser_context`
- **Occurrences:** 1
- **Context:** `with create_browser_context() as (browser_context, page):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## C

### `charset`
- **Occurrences:** 1
- **Context:** `if 'text/html; charset="utf-8"' not in content_type:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `check_and_store_post`
- **Occurrences:** 2
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `conn.close()`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `com`
- **Occurrences:** 1
- **Context:** `def crawl_facebook_feed(target_url="https://facebook.com", db_file="fb_posts.db"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `conn`
- **Occurrences:** 8
- **Context:** `def process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_post_ids, ...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `contains_facebook_posts`
- **Occurrences:** 2
- **Context:** `def contains_facebook_posts(json_obj):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `content_type = response.headers.get("content-type", "")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `content_type`
- **Occurrences:** 2
- **Context:** `content_type = response.headers.get("content-type", "")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `continue`
- **Occurrences:** 5
- **Context:** `continue`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `crawl_facebook_feed`
- **Occurrences:** 1
- **Context:** `def crawl_facebook_feed(target_url="https://facebook.com", db_file="fb_posts.db"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `create_browser_context`
- **Occurrences:** 2
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `create_connection`
- **Occurrences:** 2
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## D

### `data`
- **Occurrences:** 3
- **Context:** `data = json_obj.get("data", {})`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `db_file`
- **Occurrences:** 2
- **Context:** `def crawl_facebook_feed(target_url="https://facebook.com", db_file="fb_posts.db"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `def contains_facebook_posts(json_obj):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `dict`
- **Occurrences:** 3
- **Context:** `if not isinstance(json_obj, dict):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## E

### `Error`
- **Occurrences:** 1
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `Exception`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `edge`
- **Occurrences:** 4
- **Context:** `for edge in edges:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `edges`
- **Occurrences:** 5
- **Context:** `edges = news_feed.get("edges", [])`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `evaluate`
- **Occurrences:** 1
- **Context:** `page.evaluate("window.scrollBy(0, window.innerHeight)")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `except`
- **Occurrences:** 7
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `exception`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## F

### `Facebook`
- **Occurrences:** 2
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `facebook`
- **Occurrences:** 2
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `fb_post_extractor`
- **Occurrences:** 1
- **Context:** `from tools.social.fb_post_extractor import parse_facebook_posts, normalize_facebook_posts_batch`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `fb_posts`
- **Occurrences:** 1
- **Context:** `def crawl_facebook_feed(target_url="https://facebook.com", db_file="fb_posts.db"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## G

### `get`
- **Occurrences:** 8
- **Context:** `data = json_obj.get("data", {})`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `goto`
- **Occurrences:** 1
- **Context:** `page.goto(target_url)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `graphql`
- **Occurrences:** 1
- **Context:** `if "/api/graphql/" not in url:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## H

### `handle_response`
- **Occurrences:** 2
- **Context:** `def handle_response(response):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `headers`
- **Occurrences:** 1
- **Context:** `content_type = response.headers.get("content-type", "")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `html`
- **Occurrences:** 1
- **Context:** `if 'text/html; charset="utf-8"' not in content_type:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `https`
- **Occurrences:** 1
- **Context:** `def crawl_facebook_feed(target_url="https://facebook.com", db_file="fb_posts.db"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## I

### `innerheight`
- **Occurrences:** 1
- **Context:** `page.evaluate("window.scrollBy(0, window.innerHeight)")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `isinstance`
- **Occurrences:** 4
- **Context:** `if not isinstance(json_obj, dict):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## J

### `JSONDecodeError`
- **Occurrences:** 1
- **Context:** `except json.JSONDecodeError:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `json`
- **Occurrences:** 3
- **Context:** `import json`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `json_obj`
- **Occurrences:** 6
- **Context:** `def contains_facebook_posts(json_obj):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `jsondecodeerror`
- **Occurrences:** 1
- **Context:** `except json.JSONDecodeError:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## K

### `KeyError`
- **Occurrences:** 1
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `KeyboardInterrupt`
- **Occurrences:** 1
- **Context:** `except KeyboardInterrupt:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `keyboardinterrupt`
- **Occurrences:** 1
- **Context:** `except KeyboardInterrupt:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `keyerror`
- **Occurrences:** 1
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## L

### `len`
- **Occurrences:** 2
- **Context:** `if isinstance(edges, list) and len(edges) > 0:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `line`
- **Occurrences:** 5
- **Context:** `for line in lines:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `lines`
- **Occurrences:** 2
- **Context:** `lines = response_text.split("\n")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `if isinstance(edges, list) and len(edges) > 0:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `json_obj = json.loads(line)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## N

### `needs_analysis`
- **Occurrences:** 2
- **Context:** `needs_analysis = check_and_store_post(conn, post_data)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `news_feed`
- **Occurrences:** 3
- **Context:** `news_feed = viewer.get("news_feed", {})`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `node`
- **Occurrences:** 5
- **Context:** `if isinstance(edge, dict) and "node" in edge:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `nonlocal`
- **Occurrences:** 1
- **Context:** `nonlocal post_count, analysis_queue, queue_post_ids`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `normalize_facebook_posts_batch`
- **Occurrences:** 2
- **Context:** `from tools.social.fb_post_extractor import parse_facebook_posts, normalize_facebook_posts_batch`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `normalized_posts`
- **Occurrences:** 2
- **Context:** `normalized_posts = normalize_facebook_posts_batch(parsed_posts)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `not`
- **Occurrences:** 7
- **Context:** `if not isinstance(json_obj, dict):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## P

### `page`
- **Occurrences:** 4
- **Context:** `with create_browser_context() as (browser_context, page):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `parse_facebook_posts`
- **Occurrences:** 2
- **Context:** `from tools.social.fb_post_extractor import parse_facebook_posts, normalize_facebook_posts_batch`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `parsed_posts`
- **Occurrences:** 3
- **Context:** `parsed_posts = parse_facebook_posts(json_obj)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `pass`
- **Occurrences:** 4
- **Context:** `pass`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `post`
- **Occurrences:** 1
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `post_count`
- **Occurrences:** 4
- **Context:** `post_count = 0`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `post_data`
- **Occurrences:** 5
- **Context:** `for post_data in normalized_posts:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `post_id`
- **Occurrences:** 6
- **Context:** `post_id = post_data.get("post_id")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `post_text`
- **Occurrences:** 1
- **Context:** `if needs_analysis and post_data.get("post_text"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `posts_found`
- **Occurrences:** 3
- **Context:** `posts_found = process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `posts_processed`
- **Occurrences:** 4
- **Context:** `posts_processed = 0`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `print`
- **Occurrences:** 1
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `process_facebook_graphql_response`
- **Occurrences:** 2
- **Context:** `def process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_post_ids, ...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `print(f"Error processing Facebook post: {e}")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## Q

### `queue_post_ids`
- **Occurrences:** 9
- **Context:** `def process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_post_ids, ...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## R

### `response`
- **Occurrences:** 5
- **Context:** `def handle_response(response):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `response_text`
- **Occurrences:** 5
- **Context:** `def process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_post_ids, ...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## S

### `Story`
- **Occurrences:** 1
- **Context:** `if isinstance(node, dict) and node.get("__typename") == "Story":`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `scroll_count`
- **Occurrences:** 3
- **Context:** `scroll_count = 0`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `scroll_page`
- **Occurrences:** 2
- **Context:** `def scroll_page():`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `scrollby`
- **Occurrences:** 1
- **Context:** `page.evaluate("window.scrollBy(0, window.innerHeight)")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `seen_post_ids`
- **Occurrences:** 5
- **Context:** `def process_facebook_graphql_response(response_text, seen_post_ids, analysis_queue, queue_post_ids, ...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `seen_post_ids = set()`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `setup_database`
- **Occurrences:** 2
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `sleep`
- **Occurrences:** 2
- **Context:** `time.sleep(5)`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `social`
- **Occurrences:** 4
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `lines = response_text.split("\n")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `story`
- **Occurrences:** 1
- **Context:** `if isinstance(node, dict) and node.get("__typename") == "Story":`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `line = line.strip()`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## T

### `TypeError`
- **Occurrences:** 1
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `target_url`
- **Occurrences:** 2
- **Context:** `def crawl_facebook_feed(target_url="https://facebook.com", db_file="fb_posts.db"):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `text`
- **Occurrences:** 2
- **Context:** `if 'text/html; charset="utf-8"' not in content_type:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `time`
- **Occurrences:** 3
- **Context:** `import time`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `tools`
- **Occurrences:** 4
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `tools.social.browser`
- **Occurrences:** 1
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `tools.social.db`
- **Occurrences:** 1
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `tools.social.fb_post_extractor`
- **Occurrences:** 1
- **Context:** `from tools.social.fb_post_extractor import parse_facebook_posts, normalize_facebook_posts_batch`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `tools.social.x_agent`
- **Occurrences:** 1
- **Context:** `from tools.social.x_agent import analyze_posts_sentiment`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `try`
- **Occurrences:** 6
- **Context:** `try:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `type`
- **Occurrences:** 1
- **Context:** `content_type = response.headers.get("content-type", "")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `typeerror`
- **Occurrences:** 1
- **Context:** `except (KeyError, TypeError, AttributeError):`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## U

### `update_posts_with_analysis`
- **Occurrences:** 3
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `url = response.url`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `utf`
- **Occurrences:** 1
- **Context:** `if 'text/html; charset="utf-8"' not in content_type:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## V

### `viewer`
- **Occurrences:** 3
- **Context:** `viewer = data.get("viewer", {})`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## W

### `while`
- **Occurrences:** 1
- **Context:** `while True:`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

### `window`
- **Occurrences:** 2
- **Context:** `page.evaluate("window.scrollBy(0, window.innerHeight)")`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## X

### `x_agent`
- **Occurrences:** 1
- **Context:** `from tools.social.x_agent import analyze_posts_sentiment`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)


## _

### `__typename`
- **Occurrences:** 1
- **Context:** `if isinstance(node, dict) and node.get("__typename") == "Story":`
- **See:** [fb_scraper.py docs](./fb_scraper_docs.md)

