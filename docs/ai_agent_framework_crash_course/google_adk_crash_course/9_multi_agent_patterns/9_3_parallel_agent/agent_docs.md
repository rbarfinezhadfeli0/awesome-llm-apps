# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_3_parallel_agent/agent.py`
**Size:** 4122 bytes
**Last Modified:** 2025-11-15T12:51:46.022500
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
- **Lines:** 116
- **Characters:** 4122

## Source Code
```python
from typing import Dict, Any
import inspect
from dotenv import load_dotenv
from google.adk.agents import LlmAgent, ParallelAgent
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types

load_dotenv()

# Child agents write to distinct keys in session.state for UI consumption
market_trends_agent = LlmAgent(
    name="market_trends_agent",
    model="gemini-2.5-flash",
    description="Summarizes recent market trends for the topic",
    instruction=(
        "Summarize 3-5 recent market trends for the topic in session.state['topic'].\n"
        "Output a concise markdown list."
    ),
)

competitor_intel_agent = LlmAgent(
    name="competitor_intel_agent",
    model="gemini-2.5-flash",
    description="Identifies key competitors and positioning",
    instruction=(
        "List 3-5 notable competitors for session.state['topic'] and describe their positioning briefly."
    ),
)

funding_news_agent = LlmAgent(
    name="funding_news_agent",
    model="gemini-2.5-flash",
    description="Reports funding/partnership news",
    instruction=(
        "Provide a short digest (bulleted) of recent funding or partnership news related to session.state['topic']."
    ),
)

# Parallel orchestrator
market_snapshot_team = ParallelAgent(
    name="market_snapshot_team",
    description="Runs multiple research agents concurrently to produce a market snapshot",
    sub_agents=[
        market_trends_agent,
        competitor_intel_agent,
        funding_news_agent,
    ],
)

# Runner and session service
session_service = InMemorySessionService()
runner = Runner(agent=market_snapshot_team, app_name="parallel_snapshot_app", session_service=session_service)


async def gather_market_snapshot(user_id: str, topic: str) -> Dict[str, Any]:
    """Execute the parallel agents and return combined snapshot text blocks.

    Returns keys: 'market_trends', 'competitors', 'funding_news'.
    """
    session_id = f"parallel_snapshot_{user_id}"

    async def _maybe_await(v):
        return await v if inspect.isawaitable(v) else v

    session = await _maybe_await(
        session_service.get_session(
            app_name="parallel_snapshot_app", user_id=user_id, session_id=session_id
        )
    )
    if not session:
        session = await _maybe_await(
            session_service.create_session(
                app_name="parallel_snapshot_app",
                user_id=user_id,
                session_id=session_id,
                state={"topic": topic},
            )
        )
    else:
        if hasattr(session, "state") and isinstance(session.state, dict):
            session.state["topic"] = topic

    user_content = types.Content(
        role="user",
        parts=[types.Part(text=f"Topic: {topic}. Provide a concise snapshot per agent focus.")],
    )

    # Collect last text emitted per agent
    last_text_by_agent: Dict[str, str] = {}

    stream = runner.run_async(user_id=user_id, session_id=session_id, new_message=user_content)
    if inspect.isasyncgen(stream):
        async for event in stream:
            if getattr(event, "content", None) and getattr(event.content, "parts", None):
                for part in event.content.parts:
                    if hasattr(part, "text") and part.text:
                        author = getattr(event, "author", "")
                        if author:
                            last_text_by_agent[author] = part.text
    else:
        for event in stream:
            if getattr(event, "content", None) and getattr(event.content, "parts", None):
                for part in event.content.parts:
                    if hasattr(part, "text") and part.text:
                        author = getattr(event, "author", "")
                        if author:
                            last_text_by_agent[author] = part.text

    return {
        "market_trends": last_text_by_agent.get(market_trends_agent.name, ""),
        "competitors": last_text_by_agent.get(competitor_intel_agent.name, ""),
        "funding_news": last_text_by_agent.get(funding_news_agent.name, ""),
    }



```

## Overview

This Python file contains:
- 0 class(es)
- 2 function(s)
- 7 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `typing`
- `inspect`
- `dotenv`
- `google.adk.agents`
- `google.adk.sessions`
- `google.adk.runners`
- `google.genai`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_3_parallel_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_3_parallel_agent/index.md)

**Potential test file:** `agent_test.py`

