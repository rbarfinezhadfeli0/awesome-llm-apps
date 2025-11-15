# user_source_selection.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/user_source_selection.py`
**Size:** 958 bytes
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
- **Lines:** 30
- **Characters:** 958

## Source Code
```python
from agno.agent import Agent
from dotenv import load_dotenv
from typing import List

load_dotenv()


def user_source_selection_run(
    agent: Agent,
    selected_sources: List[int],
) -> str:
    """
    User Source Selection that takes the selected sources indices as input and updates the final confirmed sources.
    Args:
        agent: The agent instance
        selected_sources: The selected sources indices
    Returns:
        Response status
    """
    from services.internal_session_service import SessionService
    session_id = agent.session_id
    session = SessionService.get_session(session_id)
    session_state = session["state"]
    for i, src in enumerate(session_state["search_results"]):
        if (i+1) in selected_sources:
            src["confirmed"] = True
        else:
            src["confirmed"] = False
    SessionService.save_session(session_id, session_state)
    return f"Updated selected sources to {selected_sources}."

```

## Overview
    User Source Selection that takes the selected sources indices as input and updates the final confirmed sources.
    Args:
        agent: The agent instance
        selected_sources: The selected sources indices
    Returns:
        Response status
    

This Python file contains:
- 0 class(es)
- 1 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `dotenv`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/index.md)

**Potential test file:** `user_source_selection_test.py`

