# web_search.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/web_search.py`
**Size:** 3634 bytes
**Last Modified:** 2025-11-15T12:51:45.644494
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
- **Lines:** 99
- **Characters:** 3634

## Source Code
```python
import os
import asyncio
from typing import List
from pydantic import BaseModel, Field
from browser_use import Agent as BrowserAgent, Controller, BrowserSession, BrowserProfile
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from agno.agent import Agent


import json

load_dotenv()

BROWSER_AGENT_MODEL = "gpt-4o"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
MAX_STEPS = 15
MAX_ACTIONS_PER_STEP = 5
USER_DATA_DIR = "browsers/playwright_persistent_profile_web"


class WebSearchResult(BaseModel):
    title: str = Field(..., description="The title of the search result")
    url: str = Field(..., description="The URL of the search result")
    content: str = Field(..., description="Full content of the source, be elaborate at the same time be concise")


class WebSearchResults(BaseModel):
    results: List[WebSearchResult] = Field(..., description="List of search results")


def run_browser_search(agent: Agent, instruction: str) -> str:
    """
    Run browser search to get the results.
    Args:
        agent: The agent instance
        instruction: The instruction to run the browser search, give detailed step by step prompt on how to collect the information.
    Returns:
        The results of the browser search
    """
    print("Browser Search Input:", instruction)
    try:
        controller = Controller(output_model=WebSearchResults)
        session_id = agent.session_id
        recordings_dir = os.path.join("podcasts/recordings", session_id)
        os.makedirs(recordings_dir, exist_ok=True)

        headless = True
        browser_profile = BrowserProfile(
            user_data_dir=USER_DATA_DIR, headless=headless, viewport={"width": 1280, "height": 800}, record_video_dir=recordings_dir,
            downloads_path="podcasts/browseruse_downloads",
        )

        browser_session = BrowserSession(
            browser_profile=browser_profile,
            headless=headless,
            disable_security=False,
            record_video=True,
            record_video_dir=recordings_dir,
        )

        browser_agent = BrowserAgent(
            browser_session=browser_session,
            task=instruction,
            llm=ChatOpenAI(model=BROWSER_AGENT_MODEL, api_key=os.getenv("OPENAI_API_KEY")),
            use_vision=False,
            controller=controller,
            max_actions_per_step=MAX_ACTIONS_PER_STEP,
        )
        try:
            try:
                loop = asyncio.get_running_loop()
            except RuntimeError:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
            history = loop.run_until_complete(browser_agent.run(max_steps=MAX_STEPS))
        except RuntimeError:
            history = asyncio.run(browser_agent.run(max_steps=MAX_STEPS))
        result = history.final_result()
        if result:
            parsed: WebSearchResults = WebSearchResults.model_validate_json(result)
            results_list = [
                {"title": post.title, "url": post.url, "description": post.content, "is_scrapping_required": False} for post in parsed.results
            ]
            return f"is_scrapping_required: False, results: {json.dumps(results_list)}"
        else:
            return "No results found, something went wrong with browser based search."
    except Exception as e:
        return f"Error running browser search: {e}"
    finally:
        pass


def main():
    return run_browser_search(agent={"session_id": "123"}, instruction="gene therapy")


if __name__ == "__main__":
    print(main())
```

## Overview

This Python file contains:
- 2 class(es)
- 2 function(s)
- 9 import statement(s)

## Detailed Analysis

### Class: `WebSearchResult`

### Class: `WebSearchResults`

### Top-Level Functions
- **`main()`**

## Dependencies
- `os`
- `asyncio`
- `typing`
- `pydantic`
- `browser_use`
- `langchain_openai`
- `dotenv`
- `agno.agent`
- `json`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/index.md)

**Potential test file:** `web_search_test.py`

