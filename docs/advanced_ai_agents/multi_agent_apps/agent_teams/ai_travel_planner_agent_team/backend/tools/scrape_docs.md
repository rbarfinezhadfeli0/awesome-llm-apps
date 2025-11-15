# scrape.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/scrape.py`
**Size:** 832 bytes
**Last Modified:** 2025-11-15T12:51:45.564492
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
- **Lines:** 34
- **Characters:** 832

## Source Code
```python
from firecrawl import FirecrawlApp, ScrapeOptions
import os
from agno.tools import tool
from loguru import logger
from config.logger import logger_hook

app = FirecrawlApp(api_key=os.getenv("FIRECRAWL_API_KEY"))


@tool(
    name="scrape_website",
    description="Scrape a website and return the markdown content.",
    tool_hooks=[logger_hook],
)
def scrape_website(url: str) -> str:
    """Scrape a website and return the markdown content.

    Args:
        url (str): The URL of the website to scrape.

    Returns:
        str: The markdown content of the website.

    Example:
        >>> scrape_website("https://www.google.com")
        "## Google"
    """
    scrape_status = app.scrape_url(
        url,
        formats=["markdown"],
        wait_for=30000,
        timeout=60000,
    )
    return scrape_status.markdown

```

## Overview

    Args:
        url (str): The URL of the website to scrape.

    Returns:
        str: The markdown content of the website.

    Example:
        >>> scrape_website("https://www.google.com")
        "## Google"
    

This Python file contains:
- 0 class(es)
- 1 function(s)
- 5 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `firecrawl`
- `os`
- `agno.tools`
- `loguru`
- `config.logger`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/index.md)

**Potential test file:** `scrape_test.py`

