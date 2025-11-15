# celery_tasks.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/celery_tasks.py`
**Size:** 3344 bytes
**Last Modified:** 2025-11-15T12:51:45.623493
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
- **Lines:** 85
- **Characters:** 3344

## Source Code
```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.storage.sqlite import SqliteStorage
import os
from dotenv import load_dotenv
from services.celery_app import app, SessionLockedTask
from db.config import get_agent_session_db_path
from db.agent_config_v2 import (
    AGENT_DESCRIPTION,
    AGENT_INSTRUCTIONS,
    AGENT_MODEL,
    INITIAL_SESSION_STATE,
)
from agents.search_agent import search_agent_run
from agents.scrape_agent import scrape_agent_run
from agents.script_agent import podcast_script_agent_run
from tools.ui_manager import ui_manager_run
from tools.user_source_selection import user_source_selection_run
from tools.session_state_manager import update_language, update_chat_title, mark_session_finished
from agents.image_generate_agent import image_generation_agent_run
from agents.audio_generate_agent import audio_generate_agent_run
import json

load_dotenv()

db_file = get_agent_session_db_path()


@app.task(bind=True, max_retries=0, base=SessionLockedTask)
def agent_chat(self, session_id, message):
    try:
        print(f"Processing message for session {session_id}: {message[:50]}...")
        db_file = get_agent_session_db_path()
        os.makedirs(os.path.dirname(db_file), exist_ok=True)
        from services.internal_session_service import SessionService

        session_state = SessionService.get_session(session_id).get("state", INITIAL_SESSION_STATE)

        _agent = Agent(
            model=OpenAIChat(id=AGENT_MODEL, api_key=os.getenv("OPENAI_API_KEY")),
            storage=SqliteStorage(table_name="podcast_sessions", db_file=db_file),
            add_history_to_messages=True,
            read_chat_history=True,
            add_state_in_messages=True,
            num_history_runs=30,
            instructions=AGENT_INSTRUCTIONS,
            description=AGENT_DESCRIPTION,
            session_state=session_state,
            session_id=session_id,
            tools=[
                search_agent_run,
                scrape_agent_run,
                ui_manager_run,
                user_source_selection_run,
                update_language,
                podcast_script_agent_run,
                image_generation_agent_run,
                audio_generate_agent_run,
                update_chat_title,
                mark_session_finished,
            ],
            markdown=True,
        )
        response = _agent.run(message, session_id=session_id)
        print(f"Response generated for session {session_id}")
        _agent.write_to_storage(session_id=session_id)
        session_state = SessionService.get_session(session_id).get("state", INITIAL_SESSION_STATE)
        return {
            "session_id": session_id,
            "response": response.content,
            "stage": _agent.session_state.get("stage", "unknown"),
            "session_state": json.dumps(session_state),
            "is_processing": False,
            "process_type": None,
        }
    except Exception as e:
        print(f"Error in agent_chat for session {session_id}: {str(e)}")
        return {
            "session_id": session_id,
            "response": f"I'm sorry, I encountered an error: {str(e)}. Please try again.",
            "stage": "error",
            "session_state": "{}",
            "is_processing": False,
            "process_type": None,
        }

```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 17 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`agent_chat(self, session_id, message)`**

## Dependencies
- `agno.agent`
- `agno.models.openai`
- `agno.storage.sqlite`
- `os`
- `dotenv`
- `services.celery_app`
- `db.config`
- `db.agent_config_v2`
- `agents.search_agent`
- `agents.scrape_agent`
- `agents.script_agent`
- `tools.ui_manager`
- `tools.user_source_selection`
- `tools.session_state_manager`
- `agents.image_generate_agent`
- `agents.audio_generate_agent`
- `json`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/index.md)

**Potential test file:** `celery_tasks_test.py`

