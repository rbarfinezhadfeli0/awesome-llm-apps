# podcast_config_schemas.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/podcast_config_schemas.py`
**Size:** 1151 bytes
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
- **Lines:** 41
- **Characters:** 1151

## Source Code
```python
from pydantic import BaseModel, Field
from typing import Optional


class PodcastConfigBase(BaseModel):
    name: str
    prompt: str
    description: Optional[str] = None
    time_range_hours: int = Field(24, ge=1, le=168)
    limit_articles: int = Field(20, ge=5, le=50)
    is_active: bool = True
    tts_engine: str = "kokoro"
    language_code: str = "en"
    podcast_script_prompt: Optional[str] = None
    image_prompt: Optional[str] = None


class PodcastConfig(PodcastConfigBase):
    id: int
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

    class Config:
        from_attributes = True


class PodcastConfigCreate(PodcastConfigBase):
    pass


class PodcastConfigUpdate(BaseModel):
    name: Optional[str] = None
    prompt: Optional[str] = None
    description: Optional[str] = None
    time_range_hours: Optional[int] = Field(None, ge=1, le=168)
    limit_articles: Optional[int] = Field(None, ge=5, le=50)
    is_active: Optional[bool] = None
    tts_engine: Optional[str] = None
    language_code: Optional[str] = None
    podcast_script_prompt: Optional[str] = None
    image_prompt: Optional[str] = None

```

## Overview

This Python file contains:
- 5 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis

### Class: `PodcastConfigBase`

### Class: `PodcastConfig`

### Class: `Config`

### Class: `PodcastConfigCreate`

### Class: `PodcastConfigUpdate`


## Dependencies
- `pydantic`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/index.md)

**Potential test file:** `podcast_config_schemas_test.py`

