# load_api_keys.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/load_api_keys.py`
**Size:** 221 bytes
**Last Modified:** 2025-11-15T12:51:45.645494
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
- **Lines:** 9
- **Characters:** 221

## Source Code
```python
import os
from pathlib import Path
from dotenv import load_dotenv


def load_api_key(key_name="OPENAI_API_KEY"):
    env_path = Path(".") / ".env"
    load_dotenv(dotenv_path=env_path)
    return os.environ.get(key_name)

```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 3 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`load_api_key(key_name="OPENAI_API_KEY")`**

## Dependencies
- `os`
- `pathlib`
- `dotenv`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/index.md)

**Potential test file:** `load_api_keys_test.py`

