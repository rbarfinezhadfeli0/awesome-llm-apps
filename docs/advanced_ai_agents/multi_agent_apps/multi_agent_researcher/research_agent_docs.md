# research_agent.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/multi_agent_researcher/research_agent.py`
**Size:** 2318 bytes
**Last Modified:** 2025-11-15T12:51:45.714495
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
- **Lines:** 65
- **Characters:** 2312

## Source Code
```python
# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.openai import OpenAIChat
from agno.team import Team
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.hackernews import HackerNewsTools
from agno.tools.newspaper4k import Newspaper4kTools
import os

# Set up the Streamlit app
st.title("Multi-Agent AI Researcher 🔍🤖")
st.caption("This app allows you to research top stories and users on HackerNews and write blogs, reports and social posts.")

# Get OpenAI API key from user
openai_api_key = st.text_input("OpenAI API Key", type="password")
os.environ["OPENAI_API_KEY"] = openai_api_key

if openai_api_key:
    hn_researcher = Agent(
        name="HackerNews Researcher",
        model=OpenAIChat(id="gpt-4o-mini"),
        role="Gets top stories from hackernews.",
        tools=[HackerNewsTools()],
    )

    web_searcher = Agent(
        name="Web Searcher",
        model=OpenAIChat(id="gpt-4o-mini"),
        role="Searches the web for information on a topic",
        tools=[DuckDuckGoTools()],
        add_datetime_to_context=True,
    )

    article_reader = Agent(
        name="Article Reader",
        model=OpenAIChat(id="gpt-4o-mini"),
        role="Reads articles from URLs.",
        tools=[Newspaper4kTools()],
    )

    hackernews_team = Team(
        name="HackerNews Team",
        model=OpenAIChat(id="gpt-4o-mini"),
        members=[hn_researcher, web_searcher, article_reader],
        instructions=[
            "First, search hackernews for what the user is asking about.",
            "Then, ask the article reader to read the links for the stories to get more information.",
            "Important: you must provide the article reader with the links to read.",
            "Then, ask the web searcher to search for each story to get more information.",
            "Finally, provide a thoughtful and engaging summary.",
        ],
        markdown=True,
        debug_mode=True,
        show_members_responses=True,
    )

    # Input field for the report query
    query = st.text_input("Enter your report query")

    if query:
        # Get the response from the assistant
        response: RunOutput = hackernews_team.run(query, stream=False)
        st.write(response.content)
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 9 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `streamlit`
- `agno.agent`
- `agno.run.agent`
- `agno.models.openai`
- `agno.team`
- `agno.tools.duckduckgo`
- `agno.tools.hackernews`
- `agno.tools.newspaper4k`
- `os`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/multi_agent_researcher/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/multi_agent_researcher/index.md)

**Potential test file:** `research_agent_test.py`

