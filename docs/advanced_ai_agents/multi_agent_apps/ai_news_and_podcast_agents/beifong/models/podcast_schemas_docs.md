# podcast_schemas.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/podcast_schemas.py`
**Size:** 1974 bytes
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
- **Lines:** 81
- **Characters:** 1974

## Source Code
```python
from pydantic import BaseModel
from typing import Optional, List, Dict, Any, Union


class PodcastBase(BaseModel):
    title: str
    date: str
    audio_generated: bool = False
    banner_img: Optional[str] = None
    identifier: str
    language_code: Optional[str] = "en"
    tts_engine: Optional[str] = "kokoro"


class Podcast(PodcastBase):
    id: int
    created_at: Optional[str] = None
    audio_path: Optional[str] = None

    class Config:
        from_attributes = True


class PodcastContent(BaseModel):
    title: str
    sections: List[Dict[str, Any]]


class PodcastSource(BaseModel):
    title: Optional[str] = None
    url: Optional[str] = None
    source: Optional[str] = None

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if isinstance(v, str):
            return cls(url=v)
        if isinstance(v, dict):
            return cls(**v)
        raise ValueError("Source must be a string or a dict")


class PodcastDetail(BaseModel):
    podcast: Podcast
    content: PodcastContent
    audio_url: Optional[str] = None
    sources: Optional[List[Union[PodcastSource, str]]] = None
    banner_images: Optional[List[str]] = None


class PodcastCreate(BaseModel):
    title: str
    date: Optional[str] = None
    content: Dict[str, Any]
    sources: Optional[List[Union[Dict[str, str], str]]] = None
    language_code: Optional[str] = "en"
    tts_engine: Optional[str] = "kokoro"


class PodcastUpdate(BaseModel):
    title: Optional[str] = None
    date: Optional[str] = None
    content: Optional[Dict[str, Any]] = None
    audio_generated: Optional[bool] = None
    sources: Optional[List[Union[Dict[str, str], str]]] = None
    language_code: Optional[str] = None
    tts_engine: Optional[str] = None


class PaginatedPodcasts(BaseModel):
    items: List[Podcast]
    total: int
    page: int
    per_page: int
    total_pages: int
    has_next: bool
    has_prev: bool

```

## Overview

This Python file contains:
- 9 class(es)
- 2 function(s)
- 2 import statement(s)

## Detailed Analysis

### Class: `PodcastBase`
Methods: `__get_validators__`, `validate`

### Class: `Podcast`
Methods: `__get_validators__`, `validate`

### Class: `Config`
Methods: `__get_validators__`, `validate`

### Class: `PodcastContent`
Methods: `__get_validators__`, `validate`

### Class: `PodcastSource`
Methods: `__get_validators__`, `validate`

### Class: `PodcastDetail`

### Class: `PodcastCreate`

### Class: `PodcastUpdate`

### Class: `PaginatedPodcasts`


## Dependencies
- `pydantic`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/index.md)

**Potential test file:** `podcast_schemas_test.py`

