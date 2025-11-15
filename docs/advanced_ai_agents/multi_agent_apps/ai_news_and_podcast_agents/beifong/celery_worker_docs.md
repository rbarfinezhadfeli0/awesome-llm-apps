# celery_worker.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/celery_worker.py`
**Size:** 296 bytes
**Last Modified:** 2025-11-15T12:51:45.608493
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
- **Lines:** 13
- **Characters:** 296

## Source Code
```python
from services.celery_tasks import app

worker_options = [
    "worker",
    "--loglevel=INFO",
    "--concurrency=4",
    "--hostname=beifong_worker@%h",
    "--pool=threads",
]

if __name__ == "__main__":
    print("Starting Beifong podcast agent workers...")
    app.worker_main(worker_options)
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `services.celery_tasks`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/index.md)

**Potential test file:** `celery_worker_test.py`

