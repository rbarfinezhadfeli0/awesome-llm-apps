# ui_manager.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/ui_manager.py`
**Size:** 1031 bytes
**Last Modified:** 2025-11-15T12:51:45.643494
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
- **Lines:** 33
- **Characters:** 1031

## Source Code
```python
from agno.agent import Agent
from dotenv import load_dotenv
from db.agent_config_v2 import TOGGLE_UI_STATES

load_dotenv()


def ui_manager_run(
    agent: Agent,
    state_type: str,
    active: bool,
) -> str:
    """
    UI Manager that takes the state_type and active as input and updates the sessions UI state.
    Args:
        agent: The agent instance
        state_type: The state type to update
        active: The active state
    Returns:
        Response status
    """
    from services.internal_session_service import SessionService

    session_id = agent.session_id
    session = SessionService.get_session(session_id)
    current_state = session["state"]
    current_state[state_type] = active
    all_ui_states = TOGGLE_UI_STATES
    for ui_state in all_ui_states:
        if ui_state != state_type:
            current_state[ui_state] = False
    SessionService.save_session(session_id, current_state)
    return f"Updated {state_type} to {active}{' and all other UI states to False' if all_ui_states else ''}."
```

## Overview
    UI Manager that takes the state_type and active as input and updates the sessions UI state.
    Args:
        agent: The agent instance
        state_type: The state type to update
        active: The active state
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
- `db.agent_config_v2`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/index.md)

**Potential test file:** `ui_manager_test.py`

