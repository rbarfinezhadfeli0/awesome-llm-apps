# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/agent.py`
**Size:** 1576 bytes
**Last Modified:** 2025-11-15T12:51:46.048500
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
- **Lines:** 51
- **Characters:** 1576

## Source Code
```python
from agents import Agent

# Define specialized translation agents
spanish_agent = Agent(
    name="Spanish Agent",
    instructions="You translate the user's message to Spanish"
)

french_agent = Agent(
    name="French Agent", 
    instructions="You translate the user's message to French"
)

german_agent = Agent(
    name="German Agent",
    instructions="You translate the user's message to German"
)

# Create orchestrator agent that uses other agents as tools
root_agent = Agent(
    name="Translation Orchestrator",
    instructions="""
    You are a translation orchestrator agent. You coordinate specialized translation agents.
    
    You have access to translation agents for:
    - Spanish translations
    - French translations  
    - German translations
    
    When users request translations:
    1. Use the appropriate translation agent tool
    2. You can use multiple agents if asked for multiple translations
    3. Present the results clearly with language labels
    
    If asked for multiple translations, call the relevant tools for each language.
    """,
    tools=[
        spanish_agent.as_tool(
            tool_name="translate_to_spanish",
            tool_description="Translate the user's message to Spanish"
        ),
        french_agent.as_tool(
            tool_name="translate_to_french", 
            tool_description="Translate the user's message to French"
        ),
        german_agent.as_tool(
            tool_name="translate_to_german",
            tool_description="Translate the user's message to German"
        )
    ]
)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agents`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/index.md)

**Potential test file:** `agent_test.py`

