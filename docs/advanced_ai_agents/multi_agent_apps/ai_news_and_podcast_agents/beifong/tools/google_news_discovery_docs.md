# google_news_discovery.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/google_news_discovery.py`
**Size:** 1444 bytes
**Last Modified:** 2025-11-15T12:51:45.637494
**Extension:** `.py`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Python Script
- **Lines:** 53
- **Characters:** 1444

## Source Code
```python

def search_news(google_news, keyword):
    resutls = google_news.get_news(keyword)
    return resutls


def get_top_news(google_news):
    resutls = google_news.get_top_news()
    return resutls


def get_news_by_topic(google_news, topic):
    resutls = google_news.get_news_by_topic(topic)
    return resutls


def google_news_discovery_run(
    keyword: str = None,
    max_results: int = 5,
    top_news: bool = False,
) -> str:
    from gnews import GNews
    import json
    
    """
    This is a wrapper function for the google news.

    Args:
        keyword: The search query for specific news
        top_news: Whether to get top news instead of keyword search (default: False)
        max_results: The maximum number of results to return (default: 20)

    Returns:
        List of news results

    Note:
        Either set top_news=True for top headlines or provide a keyword for search.
        If both are provided, top_news takes precedence.
    """
    print("Google News Discovery:", keyword)
    google_news = GNews(
        language=None,
        country=None,
        period=None,
        max_results=max_results,
        exclude_websites=[],
    )
    if top_news:
        results = get_top_news(google_news)
    if keyword:
        results = search_news(google_news, keyword)
    print('google news search found:', len(results))
    return f"for all results is_scrapping_required: True, results: {json.dumps(results)}"

```

## Overview

This Python file contains:
- 0 class(es)
- 4 function(s)
- 0 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`search_news(google_news, keyword)`**
- **`get_top_news(google_news)`**
- **`get_news_by_topic(google_news, topic)`**

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/index.md)

**Potential test file:** `google_news_discovery_test.py`

