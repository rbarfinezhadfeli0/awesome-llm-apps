# url_processor.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/processors/url_processor.py`

**Total Keywords:** 87


## A

### `articles`
- **Occurrences:** 1
- **Context:** `from db.articles import store_crawled_article, update_entry_status`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## B

### `batch`
- **Occurrences:** 2
- **Context:** `print(f"\nProcessing batch {i + 1}/{total_batches}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `batch_size`
- **Occurrences:** 6
- **Context:** `def crawl_pending_entries(tracking_db_path=None, batch_size=20, delay_range=(1, 3), max_attempts=3):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `batch_stats`
- **Occurrences:** 6
- **Context:** `batch_stats = crawl_pending_entries(tracking_db_path=tracking_db_path, batch_size=batch_size)`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `before`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `break`
- **Occurrences:** 1
- **Context:** `break`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## C

### `Crawling`
- **Occurrences:** 2
- **Context:** `print(f"Crawling URL: {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `print(f"No content retrieved for {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `continue`
- **Occurrences:** 2
- **Context:** `continue`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `crawl_in_batches`
- **Occurrences:** 2
- **Context:** `def crawl_in_batches(tracking_db_path=None, batch_size=20, total_batches=5, delay_between_batches=10...`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `crawl_pending_entries`
- **Occurrences:** 2
- **Context:** `def crawl_pending_entries(tracking_db_path=None, batch_size=20, delay_range=(1, 3), max_attempts=3):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `crawl_url`
- **Occurrences:** 1
- **Context:** `from utils.crawl_url import get_web_data`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `crawled`
- **Occurrences:** 2
- **Context:** `print(f"Successfully crawled: {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `crawling`
- **Occurrences:** 2
- **Context:** `print(f"Crawling URL: {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## D

### `db.articles`
- **Occurrences:** 1
- **Context:** `from db.articles import store_crawled_article, update_entry_status`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `db.feeds`
- **Occurrences:** 1
- **Context:** `from db.feeds import get_uncrawled_entries`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `def`
- **Occurrences:** 3
- **Context:** `def crawl_pending_entries(tracking_db_path=None, batch_size=20, delay_range=(1, 3), max_attempts=3):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `delay_between_batches`
- **Occurrences:** 2
- **Context:** `def crawl_in_batches(tracking_db_path=None, batch_size=20, total_batches=5, delay_between_batches=10...`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `delay_range`
- **Occurrences:** 1
- **Context:** `def crawl_pending_entries(tracking_db_path=None, batch_size=20, delay_range=(1, 3), max_attempts=3):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `duplicate`
- **Occurrences:** 1
- **Context:** `print(f"Failed to store: {url} (likely duplicate)")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## E

### `Error`
- **Occurrences:** 1
- **Context:** `print(f"Error crawling {url}: {str(e)}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `Exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `entries`
- **Occurrences:** 5
- **Context:** `entries = get_uncrawled_entries(tracking_db_path, limit=batch_size, max_attempts=max_attempts)`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `entry`
- **Occurrences:** 4
- **Context:** `for entry in entries:`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `entry_id`
- **Occurrences:** 6
- **Context:** `entry_id = entry["id"]`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `print(f"Error crawling {url}: {str(e)}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## F

### `Failed`
- **Occurrences:** 5
- **Context:** `update_entry_status(tracking_db_path, entry_id, "failed")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `failed`
- **Occurrences:** 5
- **Context:** `update_entry_status(tracking_db_path, entry_id, "failed")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `failed_count`
- **Occurrences:** 8
- **Context:** `"failed_count": 0,`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `feeds`
- **Occurrences:** 1
- **Context:** `from db.feeds import get_uncrawled_entries`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## G

### `get_tracking_db_path`
- **Occurrences:** 3
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `get_uncrawled_entries`
- **Occurrences:** 2
- **Context:** `from db.feeds import get_uncrawled_entries`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `get_web_data`
- **Occurrences:** 2
- **Context:** `from utils.crawl_url import get_web_data`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## L

### `len`
- **Occurrences:** 1
- **Context:** `"total_entries": len(entries),`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `likely`
- **Occurrences:** 1
- **Context:** `print(f"Failed to store: {url} (likely duplicate)")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `entries = get_uncrawled_entries(tracking_db_path, limit=batch_size, max_attempts=max_attempts)`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `link`
- **Occurrences:** 1
- **Context:** `url = entry["link"]`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## M

### `max_attempts`
- **Occurrences:** 3
- **Context:** `def crawl_pending_entries(tracking_db_path=None, batch_size=20, delay_range=(1, 3), max_attempts=3):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `metadata`
- **Occurrences:** 1
- **Context:** `success = store_crawled_article(tracking_db_path, entry, web_data["raw_html"], web_data["metadata"])`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `more`
- **Occurrences:** 1
- **Context:** `print("No more entries to process")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## N

### `ncrawl`
- **Occurrences:** 1
- **Context:** `print("\nCrawl Statistics:")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `if not url or url.strip() == "":`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `nprocessing`
- **Occurrences:** 1
- **Context:** `print(f"\nProcessing batch {i + 1}/{total_batches}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## P

### `print`
- **Occurrences:** 13
- **Context:** `print(f"Crawling URL: {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `print_stats`
- **Occurrences:** 2
- **Context:** `def print_stats(stats):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `process`
- **Occurrences:** 1
- **Context:** `print("No more entries to process")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `processed`
- **Occurrences:** 1
- **Context:** `print(f"Total entries processed: {stats['total_entries']}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## R

### `range`
- **Occurrences:** 1
- **Context:** `for i in range(total_batches):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `raw_html`
- **Occurrences:** 2
- **Context:** `if not web_data or not web_data["raw_html"]:`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `retrieved`
- **Occurrences:** 1
- **Context:** `print(f"No content retrieved for {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## S

### `Skipped`
- **Occurrences:** 2
- **Context:** `update_entry_status(tracking_db_path, entry_id, "skipped")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `Statistics`
- **Occurrences:** 1
- **Context:** `print("\nCrawl Statistics:")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `Successfully`
- **Occurrences:** 2
- **Context:** `print(f"Successfully crawled: {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `seconds`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `skipped`
- **Occurrences:** 2
- **Context:** `update_entry_status(tracking_db_path, entry_id, "skipped")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `skipped_count`
- **Occurrences:** 6
- **Context:** `"skipped_count": 0,`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `statistics`
- **Occurrences:** 1
- **Context:** `print("\nCrawl Statistics:")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `stats`
- **Occurrences:** 14
- **Context:** `stats = {`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `store`
- **Occurrences:** 1
- **Context:** `print(f"Failed to store: {url} (likely duplicate)")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `store_crawled_article`
- **Occurrences:** 2
- **Context:** `from db.articles import store_crawled_article, update_entry_status`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `str`
- **Occurrences:** 1
- **Context:** `print(f"Error crawling {url}: {str(e)}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `if not url or url.strip() == "":`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `success`
- **Occurrences:** 3
- **Context:** `success = store_crawled_article(tracking_db_path, entry, web_data["raw_html"], web_data["metadata"])`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `success_count`
- **Occurrences:** 6
- **Context:** `"success_count": 0,`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `successfully`
- **Occurrences:** 2
- **Context:** `print(f"Successfully crawled: {url}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## T

### `Total`
- **Occurrences:** 1
- **Context:** `print(f"Total entries processed: {stats['total_entries']}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `total`
- **Occurrences:** 1
- **Context:** `print(f"Total entries processed: {stats['total_entries']}")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `total_batches`
- **Occurrences:** 5
- **Context:** `def crawl_in_batches(tracking_db_path=None, batch_size=20, total_batches=5, delay_between_batches=10...`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `total_entries`
- **Occurrences:** 6
- **Context:** `"total_entries": len(entries),`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `total_stats`
- **Occurrences:** 6
- **Context:** `total_stats = {`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `tracking_db_path`
- **Occurrences:** 15
- **Context:** `def crawl_pending_entries(tracking_db_path=None, batch_size=20, delay_range=(1, 3), max_attempts=3):`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## U

### `URL`
- **Occurrences:** 11
- **Context:** `url = entry["link"]`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `update_entry_status`
- **Occurrences:** 6
- **Context:** `from db.articles import store_crawled_article, update_entry_status`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `url`
- **Occurrences:** 11
- **Context:** `url = entry["link"]`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.crawl_url import get_web_data`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `utils.crawl_url`
- **Occurrences:** 1
- **Context:** `from utils.crawl_url import get_web_data`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## W

### `Waiting`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `waiting`
- **Occurrences:** 1
- **Context:** `print(f"Waiting {delay_between_batches} seconds before next batch...")`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `web_data`
- **Occurrences:** 5
- **Context:** `web_data = get_web_data(url)`
- **See:** [url_processor.py docs](./url_processor_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [url_processor.py docs](./url_processor_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [url_processor.py docs](./url_processor_docs.md)

