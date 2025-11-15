# x_scraper.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social/x_scraper.py`

**Total Keywords:** 84


## A

### `add`
- **Occurrences:** 1
- **Context:** `seen_post_ids.add(post_id)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `analysis_batch`
- **Occurrences:** 2
- **Context:** `analysis_batch = analysis_queue[:batch_size]`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `analysis_queue`
- **Occurrences:** 8
- **Context:** `analysis_queue = []`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `analysis_results`
- **Occurrences:** 4
- **Context:** `analysis_results = analyze_posts_sentiment(analysis_batch)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `analyze_posts_sentiment`
- **Occurrences:** 3
- **Context:** `from tools.social.x_agent import analyze_posts_sentiment`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `analysis_queue.append(post_data)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `article`
- **Occurrences:** 6
- **Context:** `tweet_articles = page.query_selector_all('article[role="article"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `article_id`
- **Occurrences:** 2
- **Context:** `article_id = article.evaluate('(element) => element.getAttribute("id")')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## B

### `batch_post_ids`
- **Occurrences:** 2
- **Context:** `batch_post_ids = queue_post_ids[:batch_size]`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `batch_size`
- **Occurrences:** 6
- **Context:** `batch_size = 5`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `break`
- **Occurrences:** 1
- **Context:** `break`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `browser`
- **Occurrences:** 1
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `browser_context`
- **Occurrences:** 1
- **Context:** `with create_browser_context() as (browser_context, page):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `button`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## C

### `check_and_store_post`
- **Occurrences:** 2
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `click`
- **Occurrences:** 1
- **Context:** `show_more.click()`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `conn.close()`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `com`
- **Occurrences:** 1
- **Context:** `profile_url = f"https://x.com/{profile_url}"`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `conn`
- **Occurrences:** 6
- **Context:** `conn = create_connection(db_file)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `continue`
- **Occurrences:** 2
- **Context:** `continue`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `crawl_x_profile`
- **Occurrences:** 1
- **Context:** `def crawl_x_profile(profile_url, db_file="x_posts.db"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `create_browser_context`
- **Occurrences:** 2
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `create_connection`
- **Occurrences:** 2
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## D

### `data`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `db_file`
- **Occurrences:** 2
- **Context:** `def crawl_x_profile(profile_url, db_file="x_posts.db"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `def`
- **Occurrences:** 1
- **Context:** `def crawl_x_profile(profile_url, db_file="x_posts.db"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## E

### `Exception`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `element`
- **Occurrences:** 4
- **Context:** `article_id = article.evaluate('(element) => element.getAttribute("id")')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `evaluate`
- **Occurrences:** 3
- **Context:** `article_id = article.evaluate('(element) => element.getAttribute("id")')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `except`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `exception`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## G

### `get`
- **Occurrences:** 3
- **Context:** `post_id = post_data.get("post_id")`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `getattribute`
- **Occurrences:** 1
- **Context:** `article_id = article.evaluate('(element) => element.getAttribute("id")')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `goto`
- **Occurrences:** 1
- **Context:** `page.goto(profile_url)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## H

### `http`
- **Occurrences:** 1
- **Context:** `if not profile_url.startswith("http"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `https`
- **Occurrences:** 1
- **Context:** `profile_url = f"https://x.com/{profile_url}"`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## I

### `is_ad`
- **Occurrences:** 1
- **Context:** `if not post_id or post_data.get("is_ad", False):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## K

### `KeyboardInterrupt`
- **Occurrences:** 1
- **Context:** `except KeyboardInterrupt:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `keyboardinterrupt`
- **Occurrences:** 1
- **Context:** `except KeyboardInterrupt:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## L

### `len`
- **Occurrences:** 1
- **Context:** `if len(analysis_queue) >= batch_size:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `link`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## M

### `more`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## N

### `needs_analysis`
- **Occurrences:** 2
- **Context:** `needs_analysis = check_and_store_post(conn, post_data)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `not`
- **Occurrences:** 2
- **Context:** `if not profile_url.startswith("http"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## O

### `outerhtml`
- **Occurrences:** 1
- **Context:** `tweet_html = article.evaluate("(element) => element.outerHTML")`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## P

### `page`
- **Occurrences:** 4
- **Context:** `with create_browser_context() as (browser_context, page):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `pass`
- **Occurrences:** 3
- **Context:** `pass`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `post_count`
- **Occurrences:** 4
- **Context:** `post_count = 0`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `post_data`
- **Occurrences:** 6
- **Context:** `post_data = x_post_extractor(tweet_html)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `post_id`
- **Occurrences:** 5
- **Context:** `post_id = post_data.get("post_id")`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `post_text`
- **Occurrences:** 1
- **Context:** `if needs_analysis and post_data.get("post_text"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `profile_url`
- **Occurrences:** 5
- **Context:** `def crawl_x_profile(profile_url, db_file="x_posts.db"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## Q

### `query_selector`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `query_selector_all`
- **Occurrences:** 1
- **Context:** `tweet_articles = page.query_selector_all('article[role="article"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `queue_post_ids`
- **Occurrences:** 6
- **Context:** `queue_post_ids = []`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## R

### `role`
- **Occurrences:** 1
- **Context:** `tweet_articles = page.query_selector_all('article[role="article"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## S

### `scroll_count`
- **Occurrences:** 3
- **Context:** `scroll_count = 0`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `scrollby`
- **Occurrences:** 1
- **Context:** `page.evaluate("window.scrollBy(0, 800)")`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `seen_post_ids`
- **Occurrences:** 3
- **Context:** `seen_post_ids = set()`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `seen_post_ids = set()`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `setup_database`
- **Occurrences:** 2
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `show`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `show_more`
- **Occurrences:** 3
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `sleep`
- **Occurrences:** 3
- **Context:** `time.sleep(5)`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `social`
- **Occurrences:** 4
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `startswith`
- **Occurrences:** 1
- **Context:** `if not profile_url.startswith("http"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## T

### `testid`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `text`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `time`
- **Occurrences:** 4
- **Context:** `import time`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tools`
- **Occurrences:** 4
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tools.social.browser`
- **Occurrences:** 1
- **Context:** `from tools.social.browser import create_browser_context`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tools.social.db`
- **Occurrences:** 1
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tools.social.x_agent`
- **Occurrences:** 1
- **Context:** `from tools.social.x_agent import analyze_posts_sentiment`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tools.social.x_post_extractor`
- **Occurrences:** 1
- **Context:** `from tools.social.x_post_extractor import x_post_extractor`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `try`
- **Occurrences:** 4
- **Context:** `try:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tweet`
- **Occurrences:** 1
- **Context:** `show_more = article.query_selector('button[data-testid="tweet-text-show-more-link"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tweet_articles`
- **Occurrences:** 2
- **Context:** `tweet_articles = page.query_selector_all('article[role="article"]')`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `tweet_html`
- **Occurrences:** 2
- **Context:** `tweet_html = article.evaluate("(element) => element.outerHTML")`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## U

### `update_posts_with_analysis`
- **Occurrences:** 3
- **Context:** `from tools.social.db import create_connection, setup_database, check_and_store_post, update_posts_wi...`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## W

### `while`
- **Occurrences:** 1
- **Context:** `while True:`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `window`
- **Occurrences:** 1
- **Context:** `page.evaluate("window.scrollBy(0, 800)")`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)


## X

### `x_agent`
- **Occurrences:** 1
- **Context:** `from tools.social.x_agent import analyze_posts_sentiment`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `x_post_extractor`
- **Occurrences:** 3
- **Context:** `from tools.social.x_post_extractor import x_post_extractor`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

### `x_posts`
- **Occurrences:** 1
- **Context:** `def crawl_x_profile(profile_url, db_file="x_posts.db"):`
- **See:** [x_scraper.py docs](./x_scraper_docs.md)

