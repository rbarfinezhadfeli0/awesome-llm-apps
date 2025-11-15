# social_media_service.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/social_media_service.py`

**Total Keywords:** 248


## A

### `ALL`
- **Occurrences:** 4
- **Context:** `"""Get all platforms that have posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `AVG`
- **Occurrences:** 5
- **Context:** `AVG(COALESCE(engagement_reply_count, 0)) as avg_replies,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Any`
- **Occurrences:** 11
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `all`
- **Occurrences:** 4
- **Context:** `"""Get all platforms that have posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `any`
- **Occurrences:** 11
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `append`
- **Occurrences:** 64
- **Context:** `query_parts.append("AND platform = ?")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `async`
- **Occurrences:** 12
- **Context:** `async def get_posts(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg`
- **Occurrences:** 5
- **Context:** `AVG(COALESCE(engagement_reply_count, 0)) as avg_replies,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg_bookmarks`
- **Occurrences:** 2
- **Context:** `AVG(COALESCE(engagement_bookmark_count, 0)) as avg_bookmarks,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg_engagement`
- **Occurrences:** 2
- **Context:** `return {"avg_engagement": 0, "total_posts": 0, "unique_authors": 0}`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg_likes`
- **Occurrences:** 2
- **Context:** `AVG(COALESCE(engagement_like_count, 0)) as avg_likes,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg_replies`
- **Occurrences:** 2
- **Context:** `AVG(COALESCE(engagement_reply_count, 0)) as avg_replies,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg_retweets`
- **Occurrences:** 2
- **Context:** `AVG(COALESCE(engagement_retweet_count, 0)) as avg_retweets,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `avg_views`
- **Occurrences:** 1
- **Context:** `AVG(COALESCE(engagement_view_count, 0)) as avg_views,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `await`
- **Occurrences:** 14
- **Context:** `total_posts = await social_media_db.execute_query(count_query, tuple(query_params), fetch=True, fetc...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## B

### `bookmarks`
- **Occurrences:** 3
- **Context:** `"bookmarks": post_dict.pop("engagement_bookmark_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `breakdown`
- **Occurrences:** 2
- **Context:** `"""Get users with their sentiment breakdown."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## C

### `CASE`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `COALESCE`
- **Occurrences:** 18
- **Context:** `COALESCE(SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END), 0) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `COUNT`
- **Occurrences:** 26
- **Context:** `count_query = " ".join(query_parts).replace("SELECT *", "SELECT COUNT(*)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `case`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `categories`
- **Occurrences:** 22
- **Context:** `query_parts.append("AND categories LIKE ?")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `category`
- **Occurrences:** 25
- **Context:** `category: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `category_counts`
- **Occurrences:** 5
- **Context:** `category_counts = {}`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `category_data`
- **Occurrences:** 2
- **Context:** `WITH category_data AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class SocialMediaService:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `coalesce`
- **Occurrences:** 18
- **Context:** `COALESCE(SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END), 0) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `count`
- **Occurrences:** 26
- **Context:** `count_query = " ".join(query_parts).replace("SELECT *", "SELECT COUNT(*)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `count_query`
- **Occurrences:** 2
- **Context:** `count_query = " ".join(query_parts).replace("SELECT *", "SELECT COUNT(*)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `counts`
- **Occurrences:** 2
- **Context:** `"""Get sentiment distribution with post counts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `critical`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN sentiment = 'critical' THEN 1 ELSE 0 END) as critical_count`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `critical_count`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN sentiment = 'critical' THEN 1 ELSE 0 END) as critical_count`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `critical_percent`
- **Occurrences:** 4
- **Context:** `user["critical_percent"] = (user["critical_count"] / total) * 100 if total > 0 else 0`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## D

### `DESC`
- **Occurrences:** 9
- **Context:** `query_parts.append("ORDER BY datetime(post_timestamp) DESC, post_id DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `DISTINCT`
- **Occurrences:** 2
- **Context:** `query = "SELECT DISTINCT platform FROM posts ORDER BY platform"`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Dict`
- **Occurrences:** 15
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `date`
- **Occurrences:** 15
- **Context:** `WITH RECURSIVE date_range(date) AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `date_filter`
- **Occurrences:** 6
- **Context:** `date_filter = ""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `date_from`
- **Occurrences:** 32
- **Context:** `date_from: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `date_range`
- **Occurrences:** 6
- **Context:** `WITH RECURSIVE date_range(date) AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `date_range_query`
- **Occurrences:** 4
- **Context:** `date_range_query = ""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `date_to`
- **Occurrences:** 33
- **Context:** `date_to: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `dates`
- **Occurrences:** 6
- **Context:** `WITH dates AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `datetime`
- **Occurrences:** 44
- **Context:** `from datetime import datetime, timedelta`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `day`
- **Occurrences:** 12
- **Context:** `SELECT date(date, '+1 day')`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `days`
- **Occurrences:** 1
- **Context:** `days_ago = (datetime.now() - timedelta(days=30)).isoformat()`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `days_ago`
- **Occurrences:** 2
- **Context:** `days_ago = (datetime.now() - timedelta(days=30)).isoformat()`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import social_media_db`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `async def get_posts(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `desc`
- **Occurrences:** 9
- **Context:** `query_parts.append("ORDER BY datetime(post_timestamp) DESC, post_id DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `detail`
- **Occurrences:** 11
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching social media posts: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `dict`
- **Occurrences:** 15
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `distinct`
- **Occurrences:** 2
- **Context:** `query = "SELECT DISTINCT platform FROM posts ORDER BY platform"`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `distribution`
- **Occurrences:** 2
- **Context:** `"""Get sentiment distribution with post counts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## E

### `END`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Error`
- **Occurrences:** 10
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching social media posts: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Exception`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `end`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `engagement`
- **Occurrences:** 6
- **Context:** `post_dict["engagement"] = {`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `engagement_bookmark_count`
- **Occurrences:** 6
- **Context:** `"bookmarks": post_dict.pop("engagement_bookmark_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `engagement_like_count`
- **Occurrences:** 6
- **Context:** `"likes": post_dict.pop("engagement_like_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `engagement_reply_count`
- **Occurrences:** 6
- **Context:** `"replies": post_dict.pop("engagement_reply_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `engagement_retweet_count`
- **Occurrences:** 6
- **Context:** `"retweets": post_dict.pop("engagement_retweet_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `engagement_view_count`
- **Occurrences:** 5
- **Context:** `"views": post_dict.pop("engagement_view_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `error`
- **Occurrences:** 10
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching social media posts: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `except`
- **Occurrences:** 20
- **Context:** `except json.JSONDecodeError:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `exception`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `execute_query`
- **Occurrences:** 14
- **Context:** `total_posts = await social_media_db.execute_query(count_query, tuple(query_params), fetch=True, fetc...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `extend`
- **Occurrences:** 6
- **Context:** `query_params.extend([search_param, search_param, search_param])`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## F

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import HTTPException`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `fetch`
- **Occurrences:** 14
- **Context:** `total_posts = await social_media_db.execute_query(count_query, tuple(query_params), fetch=True, fetc...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `fetch_one`
- **Occurrences:** 3
- **Context:** `total_posts = await social_media_db.execute_query(count_query, tuple(query_params), fetch=True, fetc...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `fetching`
- **Occurrences:** 10
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching social media posts: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `filtered`
- **Occurrences:** 1
- **Context:** `"""Get most influential posts by engagement, optionally filtered by sentiment."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `"""Get social media posts with pagination and filtering."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Post not found")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## G

### `GROUP`
- **Occurrences:** 9
- **Context:** `query_parts.append("GROUP BY sentiment ORDER BY post_count DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Get`
- **Occurrences:** 25
- **Context:** `"""Get social media posts with pagination and filtering."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get`
- **Occurrences:** 25
- **Context:** `"""Get social media posts with pagination and filtering."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_categories`
- **Occurrences:** 1
- **Context:** `async def get_categories(self, date_from: Optional[str] = None, date_to: Optional[str] = None) -> Li...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_category_sentiment`
- **Occurrences:** 1
- **Context:** `async def get_category_sentiment(self, date_from: Optional[str] = None, date_to: Optional[str] = Non...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_engagement_stats`
- **Occurrences:** 1
- **Context:** `async def get_engagement_stats(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_influential_posts`
- **Occurrences:** 1
- **Context:** `async def get_influential_posts(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_platforms`
- **Occurrences:** 1
- **Context:** `async def get_platforms(self) -> List[str]:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_post`
- **Occurrences:** 1
- **Context:** `async def get_post(self, post_id: str) -> Dict[str, Any]:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_posts`
- **Occurrences:** 1
- **Context:** `async def get_posts(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_sentiment_over_time`
- **Occurrences:** 1
- **Context:** `async def get_sentiment_over_time(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_sentiments`
- **Occurrences:** 1
- **Context:** `async def get_sentiments(self, date_from: Optional[str] = None, date_to: Optional[str] = None) -> Li...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_top_users`
- **Occurrences:** 1
- **Context:** `async def get_top_users(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_trending_topics`
- **Occurrences:** 1
- **Context:** `async def get_trending_topics(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `get_user_sentiment`
- **Occurrences:** 1
- **Context:** `async def get_user_sentiment(`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `group`
- **Occurrences:** 9
- **Context:** `query_parts.append("GROUP BY sentiment ORDER BY post_count DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## H

### `HTTPException`
- **Occurrences:** 22
- **Context:** `from fastapi import HTTPException`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `has_next`
- **Occurrences:** 3
- **Context:** `has_next = page < total_pages`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `has_prev`
- **Occurrences:** 3
- **Context:** `has_prev = page > 1`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `have`
- **Occurrences:** 1
- **Context:** `"""Get all platforms that have posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `httpexception`
- **Occurrences:** 22
- **Context:** `from fastapi import HTTPException`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## I

### `influential`
- **Occurrences:** 2
- **Context:** `"""Get most influential posts by engagement, optionally filtered by sentiment."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `int`
- **Occurrences:** 6
- **Context:** `page: int = 1,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `isinstance`
- **Occurrences:** 10
- **Context:** `if isinstance(e, HTTPException):`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `isoformat`
- **Occurrences:** 1
- **Context:** `days_ago = (datetime.now() - timedelta(days=30)).isoformat()`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `items=posts,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## J

### `JOIN`
- **Occurrences:** 12
- **Context:** `count_query = " ".join(query_parts).replace("SELECT *", "SELECT COUNT(*)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `JSONDecodeError`
- **Occurrences:** 10
- **Context:** `except json.JSONDecodeError:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `join`
- **Occurrences:** 12
- **Context:** `count_query = " ".join(query_parts).replace("SELECT *", "SELECT COUNT(*)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `json`
- **Occurrences:** 21
- **Context:** `import json`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `json_each`
- **Occurrences:** 6
- **Context:** `json_each.value as category,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `jsondecodeerror`
- **Occurrences:** 10
- **Context:** `except json.JSONDecodeError:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## K

### `key`
- **Occurrences:** 1
- **Context:** `return [{"category": category, "post_count": count} for category, count in sorted(category_counts.it...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## L

### `LEFT`
- **Occurrences:** 1
- **Context:** `LEFT JOIN`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `LIKE`
- **Occurrences:** 4
- **Context:** `query_parts.append("AND categories LIKE ?")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `LIMIT`
- **Occurrences:** 14
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `List`
- **Occurrences:** 10
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `lambda`
- **Occurrences:** 1
- **Context:** `return [{"category": category, "post_count": count} for category, count in sorted(category_counts.it...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `left`
- **Occurrences:** 1
- **Context:** `LEFT JOIN`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `like`
- **Occurrences:** 4
- **Context:** `query_parts.append("AND categories LIKE ?")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `likes`
- **Occurrences:** 3
- **Context:** `"likes": post_dict.pop("engagement_like_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `limit`
- **Occurrences:** 14
- **Context:** `query_parts.append("LIMIT ? OFFSET ?")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `list`
- **Occurrences:** 10
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `loads`
- **Occurrences:** 10
- **Context:** `post_dict["media"] = json.loads(post_dict["media"])`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## M

### `MAX`
- **Occurrences:** 5
- **Context:** `MAX(COALESCE(engagement_reply_count, 0)) as max_replies,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `managing`
- **Occurrences:** 1
- **Context:** `"""Service for managing social media posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `max`
- **Occurrences:** 5
- **Context:** `MAX(COALESCE(engagement_reply_count, 0)) as max_replies,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `max_bookmarks`
- **Occurrences:** 1
- **Context:** `MAX(COALESCE(engagement_bookmark_count, 0)) as max_bookmarks,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `max_likes`
- **Occurrences:** 1
- **Context:** `MAX(COALESCE(engagement_like_count, 0)) as max_likes,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `max_replies`
- **Occurrences:** 1
- **Context:** `MAX(COALESCE(engagement_reply_count, 0)) as max_replies,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `max_retweets`
- **Occurrences:** 1
- **Context:** `MAX(COALESCE(engagement_retweet_count, 0)) as max_retweets,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `max_views`
- **Occurrences:** 1
- **Context:** `MAX(COALESCE(engagement_view_count, 0)) as max_views,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `media`
- **Occurrences:** 16
- **Context:** `"""Service for managing social media posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `models.social_media_schemas`
- **Occurrences:** 1
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `most`
- **Occurrences:** 1
- **Context:** `"""Get most influential posts by engagement, optionally filtered by sentiment."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## N

### `NOT`
- **Occurrences:** 8
- **Context:** `if not post:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `negative`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN sentiment = 'negative' THEN 1 ELSE 0 END) as negative_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `negative_count`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN sentiment = 'negative' THEN 1 ELSE 0 END) as negative_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `negative_percent`
- **Occurrences:** 4
- **Context:** `user["negative_percent"] = (user["negative_count"] / total) * 100 if total > 0 else 0`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `neutral`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN sentiment = 'neutral' THEN 1 ELSE 0 END) as neutral_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `neutral_count`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN sentiment = 'neutral' THEN 1 ELSE 0 END) as neutral_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `neutral_percent`
- **Occurrences:** 4
- **Context:** `user["neutral_percent"] = (user["neutral_count"] / total) * 100 if total > 0 else 0`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `not`
- **Occurrences:** 8
- **Context:** `if not post:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `now`
- **Occurrences:** 2
- **Context:** `days_ago = (datetime.now() - timedelta(days=30)).isoformat()`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## O

### `OFFSET`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `ORDER`
- **Occurrences:** 10
- **Context:** `query_parts.append("ORDER BY datetime(post_timestamp) DESC, post_id DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Optional`
- **Occurrences:** 30
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `offset`
- **Occurrences:** 3
- **Context:** `offset = (page - 1) * per_page`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `optional`
- **Occurrences:** 30
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `optionally`
- **Occurrences:** 1
- **Context:** `"""Get most influential posts by engagement, optionally filtered by sentiment."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `order`
- **Occurrences:** 10
- **Context:** `query_parts.append("ORDER BY datetime(post_timestamp) DESC, post_id DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `over`
- **Occurrences:** 2
- **Context:** `"""Get sentiment trends over time."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `overall`
- **Occurrences:** 1
- **Context:** `"""Get overall engagement statistics."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## P

### `PaginatedPosts`
- **Occurrences:** 3
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Post`
- **Occurrences:** 14
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `page: int = 1,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `paginatedposts`
- **Occurrences:** 3
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `pagination`
- **Occurrences:** 1
- **Context:** `"""Get social media posts with pagination and filtering."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `params`
- **Occurrences:** 43
- **Context:** `params = []`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `per_page`
- **Occurrences:** 7
- **Context:** `per_page: int = 10,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `platform`
- **Occurrences:** 22
- **Context:** `platform: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `platform_query_parts`
- **Occurrences:** 5
- **Context:** `platform_query_parts = [`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `platforms`
- **Occurrences:** 4
- **Context:** `"""Get all platforms that have posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `pop`
- **Occurrences:** 15
- **Context:** `"replies": post_dict.pop("engagement_reply_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `positive`
- **Occurrences:** 4
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `positive_count`
- **Occurrences:** 8
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `positive_percent`
- **Occurrences:** 4
- **Context:** `user["positive_percent"] = (user["positive_count"] / total) * 100 if total > 0 else 0`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post`
- **Occurrences:** 14
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post_count`
- **Occurrences:** 7
- **Context:** `sentiment, COUNT(*) as post_count`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post_date`
- **Occurrences:** 6
- **Context:** `SELECT date as post_date FROM date_range`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post_dict`
- **Occurrences:** 60
- **Context:** `post_dict = dict(post)`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post_id`
- **Occurrences:** 5
- **Context:** `query_parts.append("ORDER BY datetime(post_timestamp) DESC, post_id DESC")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post_text`
- **Occurrences:** 1
- **Context:** `query_parts.append("AND (post_text LIKE ? OR user_display_name LIKE ? OR user_handle LIKE ?)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `post_timestamp`
- **Occurrences:** 22
- **Context:** `query_parts.append("AND datetime(post_timestamp) >= datetime(?)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `posts`
- **Occurrences:** 26
- **Context:** `"""Service for managing social media posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `posts_data`
- **Occurrences:** 2
- **Context:** `posts_data = await social_media_db.execute_query(posts_query, tuple(query_params), fetch=True)`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `posts_query`
- **Occurrences:** 2
- **Context:** `posts_query = " ".join(query_parts)`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `processed_posts`
- **Occurrences:** 3
- **Context:** `processed_posts = []`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## Q

### `query`
- **Occurrences:** 22
- **Context:** `query = "SELECT * FROM posts WHERE post_id = ?"`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `query_params`
- **Occurrences:** 11
- **Context:** `query_params = []`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `query_parts`
- **Occurrences:** 52
- **Context:** `query_parts = [`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## R

### `RECURSIVE`
- **Occurrences:** 2
- **Context:** `WITH RECURSIVE date_range(date) AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `raise`
- **Occurrences:** 21
- **Context:** `raise e`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `recursive`
- **Occurrences:** 2
- **Context:** `WITH RECURSIVE date_range(date) AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `count_query = " ".join(query_parts).replace("SELECT *", "SELECT COUNT(*)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `replies`
- **Occurrences:** 3
- **Context:** `"replies": post_dict.pop("engagement_reply_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `result`
- **Occurrences:** 21
- **Context:** `result = await social_media_db.execute_query(query, fetch=True)`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `result_dict`
- **Occurrences:** 8
- **Context:** `result_dict = dict(result)`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `retweets`
- **Occurrences:** 3
- **Context:** `"retweets": post_dict.pop("engagement_retweet_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `reverse`
- **Occurrences:** 1
- **Context:** `return [{"category": category, "post_count": count} for category, count in sorted(category_counts.it...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `row`
- **Occurrences:** 6
- **Context:** `return [row.get("platform", "") for row in result if row.get("platform")]`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## S

### `SELECT`
- **Occurrences:** 23
- **Context:** `"SELECT * FROM posts",`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `SUM`
- **Occurrences:** 18
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `Service`
- **Occurrences:** 1
- **Context:** `"""Service for managing social media posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `SocialMediaService`
- **Occurrences:** 2
- **Context:** `class SocialMediaService:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `search`
- **Occurrences:** 3
- **Context:** `search: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `search_param`
- **Occurrences:** 4
- **Context:** `search_param = f"%{search}%"`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `select`
- **Occurrences:** 23
- **Context:** `"SELECT * FROM posts",`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `self`
- **Occurrences:** 12
- **Context:** `self,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `sentiment`
- **Occurrences:** 40
- **Context:** `sentiment: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `sentiments`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching sentiments: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `service`
- **Occurrences:** 1
- **Context:** `"""Service for managing social media posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import social_media_db`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import social_media_db`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `social`
- **Occurrences:** 4
- **Context:** `"""Service for managing social media posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `social_media_db`
- **Occurrences:** 15
- **Context:** `from services.db_service import social_media_db`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `social_media_schemas`
- **Occurrences:** 1
- **Context:** `from models.social_media_schemas import PaginatedPosts, Post`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `social_media_service`
- **Occurrences:** 1
- **Context:** `social_media_service = SocialMediaService()`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `socialmediaservice`
- **Occurrences:** 2
- **Context:** `class SocialMediaService:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `sorted`
- **Occurrences:** 1
- **Context:** `return [{"category": category, "post_count": count} for category, count in sorted(category_counts.it...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `"""Get a specific post by ID."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `statistics`
- **Occurrences:** 1
- **Context:** `"""Get overall engagement statistics."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `stats`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching engagement stats: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `status_code`
- **Occurrences:** 11
- **Context:** `raise HTTPException(status_code=500, detail=f"Error fetching social media posts: {str(e)}")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `str`
- **Occurrences:** 51
- **Context:** `platform: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `sum`
- **Occurrences:** 18
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## T

### `THEN`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `tags`
- **Occurrences:** 14
- **Context:** `if post_dict.get("tags"):`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `"""Get all platforms that have posts."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `their`
- **Occurrences:** 1
- **Context:** `"""Get users with their sentiment breakdown."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `then`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `time`
- **Occurrences:** 2
- **Context:** `"""Get sentiment trends over time."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `timedelta`
- **Occurrences:** 2
- **Context:** `from datetime import datetime, timedelta`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `top`
- **Occurrences:** 1
- **Context:** `"""Get top users by post count."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `topic`
- **Occurrences:** 13
- **Context:** `json_each.value as topic,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `topic_data`
- **Occurrences:** 2
- **Context:** `WITH topic_data AS (`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `topics`
- **Occurrences:** 2
- **Context:** `"""Get trending topics with sentiment breakdown."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `total`
- **Occurrences:** 37
- **Context:** `total=total_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `total_count`
- **Occurrences:** 12
- **Context:** `total_count = total_posts.get("COUNT(*)", 0) if total_posts else 0`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `total_engagement`
- **Occurrences:** 2
- **Context:** `COALESCE(engagement_bookmark_count, 0)) as total_engagement`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `total_pages`
- **Occurrences:** 4
- **Context:** `total_pages = (total_count + per_page - 1) // per_page if total_count > 0 else 0`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `total_posts`
- **Occurrences:** 8
- **Context:** `total_posts = await social_media_db.execute_query(count_query, tuple(query_params), fetch=True, fetc...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `trending`
- **Occurrences:** 2
- **Context:** `"""Get trending topics with sentiment breakdown."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `trends`
- **Occurrences:** 1
- **Context:** `"""Get sentiment trends over time."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `try`
- **Occurrences:** 20
- **Context:** `try:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `tuple`
- **Occurrences:** 12
- **Context:** `total_posts = await social_media_db.execute_query(count_query, tuple(query_params), fetch=True, fetc...`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## U

### `UNION`
- **Occurrences:** 2
- **Context:** `UNION ALL`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `union`
- **Occurrences:** 2
- **Context:** `UNION ALL`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `unique_authors`
- **Occurrences:** 2
- **Context:** `COUNT(DISTINCT user_handle) as unique_authors`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `user`
- **Occurrences:** 11
- **Context:** `for user in result:`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `user_display_name`
- **Occurrences:** 4
- **Context:** `query_parts.append("AND (post_text LIKE ? OR user_display_name LIKE ? OR user_handle LIKE ?)")`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `user_handle`
- **Occurrences:** 12
- **Context:** `user_handle: Optional[str] = None,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `users`
- **Occurrences:** 2
- **Context:** `"""Get top users by post count."""`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## V

### `value`
- **Occurrences:** 4
- **Context:** `json_each.value as category,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `views`
- **Occurrences:** 3
- **Context:** `"views": post_dict.pop("engagement_view_count", 0),`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)


## W

### `WHEN`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `WHERE`
- **Occurrences:** 13
- **Context:** `"WHERE 1=1",`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `when`
- **Occurrences:** 16
- **Context:** `SUM(CASE WHEN sentiment = 'positive' THEN 1 ELSE 0 END) as positive_count,`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

### `where`
- **Occurrences:** 13
- **Context:** `"WHERE 1=1",`
- **See:** [social_media_service.py docs](./social_media_service_docs.md)

