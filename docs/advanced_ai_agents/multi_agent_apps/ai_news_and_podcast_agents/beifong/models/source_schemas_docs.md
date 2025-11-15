# source_schemas.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/source_schemas.py`
**Size:** 1378 bytes
**Last Modified:** 2025-11-15T12:51:45.615493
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
- **Lines:** 68
- **Characters:** 1378

## Source Code
```python
from pydantic import BaseModel
from typing import Optional, List


class SourceFeed(BaseModel):
    id: int
    feed_url: str
    feed_type: str
    description: Optional[str] = None
    is_active: bool
    created_at: str
    last_crawled: Optional[str] = None


class SourceFeedCreate(BaseModel):
    feed_url: str
    feed_type: str = "main"
    description: Optional[str] = None
    is_active: bool = True


class SourceBase(BaseModel):
    name: str
    url: Optional[str] = None
    categories: Optional[List[str]] = []
    description: Optional[str] = None
    is_active: bool = True


class Source(SourceBase):
    id: int
    created_at: Optional[str] = None
    last_crawled: Optional[str] = None

    class Config:
        from_attributes = True


class SourceCreate(SourceBase):
    feeds: Optional[List[SourceFeedCreate]] = []


class SourceUpdate(BaseModel):
    name: Optional[str] = None
    url: Optional[str] = None
    categories: Optional[List[str]] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class SourceWithFeeds(Source):
    feeds: List[SourceFeed] = []


class PaginatedSources(BaseModel):
    items: List[Source]
    total: int
    page: int
    per_page: int
    total_pages: int
    has_next: bool
    has_prev: bool


class Category(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

```

## Overview

This Python file contains:
- 10 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis

### Class: `SourceFeed`

### Class: `SourceFeedCreate`

### Class: `SourceBase`

### Class: `Source`

### Class: `Config`

### Class: `SourceCreate`

### Class: `SourceUpdate`

### Class: `SourceWithFeeds`

### Class: `PaginatedSources`

### Class: `Category`


## Dependencies
- `pydantic`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/index.md)

**Potential test file:** `source_schemas_test.py`

