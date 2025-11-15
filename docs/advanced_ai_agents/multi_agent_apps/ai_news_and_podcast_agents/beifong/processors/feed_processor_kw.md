# feed_processor.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/processors/feed_processor.py`

**Total Keywords:** 94


## B

### `based`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} content unchanged based on hash")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `batch_size`
- **Occurrences:** 3
- **Context:** `def fetch_and_process_feeds(sources_db_path=None, tracking_db_path=None, delay_between_feeds=2, batc...`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `break`
- **Occurrences:** 1
- **Context:** `break`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## C

### `check`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} not modified since last check")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_sources_db_path, get_tracking_db_path`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} content unchanged based on hash")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `continue`
- **Occurrences:** 3
- **Context:** `continue`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `count_active_feeds`
- **Occurrences:** 2
- **Context:** `count_active_feeds,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `current_hash`
- **Occurrences:** 4
- **Context:** `current_hash = feed_data["current_hash"]`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## D

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_sources_db_path, get_tracking_db_path`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `db.feeds`
- **Occurrences:** 1
- **Context:** `from db.feeds import (`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `def`
- **Occurrences:** 2
- **Context:** `def fetch_and_process_feeds(sources_db_path=None, tracking_db_path=None, delay_between_feeds=2, batc...`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `delay_between_feeds`
- **Occurrences:** 2
- **Context:** `def fetch_and_process_feeds(sources_db_path=None, tracking_db_path=None, delay_between_feeds=2, batc...`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## E

### `Error`
- **Occurrences:** 1
- **Context:** `print(f"Error processing feed {feed_url}: {str(e)}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `Exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `entries`
- **Occurrences:** 2
- **Context:** `print(f"Stored {new_entries} new entries from {feed_url}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `entry_hash`
- **Occurrences:** 1
- **Context:** `last_hash = tracking_info.get("entry_hash") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `print(f"Error processing feed {feed_url}: {str(e)}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `etag`
- **Occurrences:** 4
- **Context:** `etag = tracking_info.get("last_etag") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## F

### `Failed`
- **Occurrences:** 1
- **Context:** `print(f"Failed feeds: {stats['failed_feeds']}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `Feed`
- **Occurrences:** 9
- **Context:** `for feed in feeds:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `print(f"Failed feeds: {stats['failed_feeds']}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `failed_feeds`
- **Occurrences:** 4
- **Context:** `"failed_feeds": 0,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `feed`
- **Occurrences:** 9
- **Context:** `for feed in feeds:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `feed_data`
- **Occurrences:** 7
- **Context:** `feed_data = get_feed_data(feed_url, etag=etag, modified=modified)`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `feed_id`
- **Occurrences:** 4
- **Context:** `feed_id = feed["id"]`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `feed_url`
- **Occurrences:** 8
- **Context:** `feed_url = feed["feed_url"]`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `feeds`
- **Occurrences:** 9
- **Context:** `from db.feeds import (`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `fetch_and_process_feeds`
- **Occurrences:** 2
- **Context:** `def fetch_and_process_feeds(sources_db_path=None, tracking_db_path=None, delay_between_feeds=2, batc...`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## G

### `get`
- **Occurrences:** 3
- **Context:** `etag = tracking_info.get("last_etag") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `get_active_feeds`
- **Occurrences:** 2
- **Context:** `get_active_feeds,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `get_feed_data`
- **Occurrences:** 2
- **Context:** `from utils.rss_feed_parser import get_feed_data`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `get_feed_tracking_info`
- **Occurrences:** 2
- **Context:** `get_feed_tracking_info,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `get_sources_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_sources_db_path, get_tracking_db_path`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `get_tracking_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_sources_db_path, get_tracking_db_path`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## H

### `hash`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} content unchanged based on hash")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## I

### `is_rss_feed`
- **Occurrences:** 1
- **Context:** `if not feed_data["is_rss_feed"]:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## L

### `last`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} not modified since last check")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `last_etag`
- **Occurrences:** 1
- **Context:** `etag = tracking_info.get("last_etag") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `last_hash`
- **Occurrences:** 3
- **Context:** `last_hash = tracking_info.get("entry_hash") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `last_modified`
- **Occurrences:** 1
- **Context:** `modified = tracking_info.get("last_modified") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `feeds = get_active_feeds(sources_db_path, limit=batch_size, offset=offset)`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## M

### `modified`
- **Occurrences:** 5
- **Context:** `modified = tracking_info.get("last_modified") if tracking_info else None`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## N

### `New`
- **Occurrences:** 2
- **Context:** `print(f"Stored {new_entries} new entries from {feed_url}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `new`
- **Occurrences:** 2
- **Context:** `print(f"Stored {new_entries} new entries from {feed_url}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `new_entries`
- **Occurrences:** 6
- **Context:** `"new_entries": 0,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `nfeed`
- **Occurrences:** 1
- **Context:** `print("\nFeed Processing Statistics:")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `not`
- **Occurrences:** 4
- **Context:** `if not feeds:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## O

### `offset`
- **Occurrences:** 5
- **Context:** `offset = 0`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## P

### `Processed`
- **Occurrences:** 1
- **Context:** `print(f"Processed feeds: {stats['processed_feeds']}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `Processing`
- **Occurrences:** 2
- **Context:** `print(f"Error processing feed {feed_url}: {str(e)}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `parsed_entries`
- **Occurrences:** 4
- **Context:** `parsed_entries = feed_data["parsed_entries"]`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `print`
- **Occurrences:** 11
- **Context:** `print(f"Feed {feed_url} is not a valid RSS feed")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `print_stats`
- **Occurrences:** 2
- **Context:** `def print_stats(stats):`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `processed`
- **Occurrences:** 1
- **Context:** `print(f"Processed feeds: {stats['processed_feeds']}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `processed_feeds`
- **Occurrences:** 3
- **Context:** `"processed_feeds": 0,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `processing`
- **Occurrences:** 2
- **Context:** `print(f"Error processing feed {feed_url}: {str(e)}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## R

### `RSS`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} is not a valid RSS feed")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `random`
- **Occurrences:** 2
- **Context:** `import random`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `rss`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} is not a valid RSS feed")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `rss_feed_parser`
- **Occurrences:** 1
- **Context:** `from utils.rss_feed_parser import get_feed_data`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## S

### `Statistics`
- **Occurrences:** 1
- **Context:** `print("\nFeed Processing Statistics:")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `Stored`
- **Occurrences:** 1
- **Context:** `print(f"Stored {new_entries} new entries from {feed_url}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `since`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} not modified since last check")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `sleep`
- **Occurrences:** 1
- **Context:** `time.sleep(random.uniform(1, delay_between_feeds))`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `source_id`
- **Occurrences:** 3
- **Context:** `source_id = feed["source_id"]`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `sources_db_path`
- **Occurrences:** 5
- **Context:** `def fetch_and_process_feeds(sources_db_path=None, tracking_db_path=None, delay_between_feeds=2, batc...`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `statistics`
- **Occurrences:** 1
- **Context:** `print("\nFeed Processing Statistics:")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `stats`
- **Occurrences:** 16
- **Context:** `stats = {`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `status`
- **Occurrences:** 1
- **Context:** `if feed_data["status"] == 304:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `store_feed_entries`
- **Occurrences:** 2
- **Context:** `store_feed_entries,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `stored`
- **Occurrences:** 1
- **Context:** `print(f"Stored {new_entries} new entries from {feed_url}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `str`
- **Occurrences:** 1
- **Context:** `print(f"Error processing feed {feed_url}: {str(e)}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## T

### `Total`
- **Occurrences:** 1
- **Context:** `print(f"Total feeds: {stats['total_feeds']}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `time`
- **Occurrences:** 2
- **Context:** `import time`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `print(f"Total feeds: {stats['total_feeds']}")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `total_feeds`
- **Occurrences:** 5
- **Context:** `total_feeds = count_active_feeds(sources_db_path)`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `tracking_db_path`
- **Occurrences:** 7
- **Context:** `def fetch_and_process_feeds(sources_db_path=None, tracking_db_path=None, delay_between_feeds=2, batc...`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `tracking_info`
- **Occurrences:** 7
- **Context:** `tracking_info = get_feed_tracking_info(tracking_db_path, feed_id)`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## U

### `Unchanged`
- **Occurrences:** 2
- **Context:** `print(f"Feed {feed_url} content unchanged based on hash")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `unchanged`
- **Occurrences:** 2
- **Context:** `print(f"Feed {feed_url} content unchanged based on hash")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `unchanged_feeds`
- **Occurrences:** 4
- **Context:** `"unchanged_feeds": 0,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `uniform`
- **Occurrences:** 1
- **Context:** `time.sleep(random.uniform(1, delay_between_feeds))`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `update_feed_tracking`
- **Occurrences:** 2
- **Context:** `update_feed_tracking,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `update_tracking_info`
- **Occurrences:** 2
- **Context:** `update_tracking_info,`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.rss_feed_parser import get_feed_data`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `utils.rss_feed_parser`
- **Occurrences:** 1
- **Context:** `from utils.rss_feed_parser import get_feed_data`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## V

### `valid`
- **Occurrences:** 1
- **Context:** `print(f"Feed {feed_url} is not a valid RSS feed")`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## W

### `while`
- **Occurrences:** 1
- **Context:** `while offset < total_feeds:`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [feed_processor.py docs](./feed_processor_docs.md)

