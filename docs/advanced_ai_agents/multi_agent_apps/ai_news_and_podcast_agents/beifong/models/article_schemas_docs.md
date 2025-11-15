# article_schemas.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/article_schemas.py`
**Size:** 643 bytes
**Last Modified:** 2025-11-15T12:51:45.613493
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
- **Lines:** 29
- **Characters:** 643

## Source Code
```python
from pydantic import BaseModel, ConfigDict
from typing import Optional, List, Dict, Any


class ArticleBase(BaseModel):
    title: str
    url: Optional[str] = None
    published_date: str
    summary: Optional[str] = None
    content: Optional[str] = None
    categories: Optional[List[str]] = []
    source_name: Optional[str] = None


class Article(ArticleBase):
    id: int
    metadata: Optional[Dict[str, Any]] = {}

    model_config = ConfigDict(from_attributes=True)


class PaginatedArticles(BaseModel):
    items: List[Article]
    total: int
    page: int
    per_page: int
    total_pages: int
    has_next: bool
    has_prev: bool
```

## Overview

This Python file contains:
- 3 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis

### Class: `ArticleBase`

### Class: `Article`

### Class: `PaginatedArticles`


## Dependencies
- `pydantic`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/index.md)

**Potential test file:** `article_schemas_test.py`

