# social_media_schemas.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/social_media_schemas.py`
**Size:** 1616 bytes
**Last Modified:** 2025-11-15T12:51:45.614493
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
- **Lines:** 56
- **Characters:** 1616

## Source Code
```python
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class PostBase(BaseModel):
    post_id: str
    platform: str
    user_display_name: Optional[str] = None
    user_handle: Optional[str] = None
    user_profile_pic_url: Optional[str] = None
    post_timestamp: Optional[str] = None
    post_display_time: Optional[str] = None
    post_url: Optional[str] = None
    post_text: Optional[str] = None
    post_mentions: Optional[str] = None

class PostEngagement(BaseModel):
    replies: Optional[int] = None
    retweets: Optional[int] = None
    likes: Optional[int] = None
    bookmarks: Optional[int] = None
    views: Optional[int] = None

class MediaItem(BaseModel):
    type: str 
    url: str

class Post(PostBase):
    engagement: Optional[PostEngagement] = None
    media: Optional[List[MediaItem]] = None
    media_count: Optional[int] = 0
    is_ad: Optional[bool] = False
    sentiment: Optional[str] = None
    categories: Optional[List[str]] = None
    tags: Optional[List[str]] = None
    analysis_reasoning: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class PaginatedPosts(BaseModel):
    items: List[Post]
    total: int
    page: int
    per_page: int
    total_pages: int
    has_next: bool
    has_prev: bool

class PostFilterParams(BaseModel):
    platform: Optional[str] = None
    user_handle: Optional[str] = None
    sentiment: Optional[str] = None
    category: Optional[str] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    search: Optional[str] = None
```

## Overview

This Python file contains:
- 6 class(es)
- 0 function(s)
- 3 import statement(s)

## Detailed Analysis

### Class: `PostBase`

### Class: `PostEngagement`

### Class: `MediaItem`

### Class: `Post`

### Class: `PaginatedPosts`

### Class: `PostFilterParams`


## Dependencies
- `typing`
- `pydantic`
- `datetime`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/index.md)

**Potential test file:** `social_media_schemas_test.py`

