# main.py Documentation
**File Path:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/main.py`
**Size:** 513 bytes
**Last Modified:** 2025-11-15T12:51:45.728495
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
- **Characters:** 513

## Source Code
```python
# main.py
from langchain_google_genai import ChatGoogleGenerativeAI
from windows_use.agent import Agent
from dotenv import load_dotenv

load_dotenv()

llm=ChatGoogleGenerativeAI(model='gemini-2.0-flash')
instructions=['We have Claude Desktop, Perplexity and ChatGPT App installed on the desktop so if you need any help, just ask your AI friends.']
agent = Agent(instructions=instructions,llm=llm,use_vision=True)
query=input("Enter your query: ")
agent_result=agent.invoke(query=query)
print(agent_result.content)
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `langchain_google_genai`
- `windows_use.agent`
- `dotenv`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/` - [View folder docs](../advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/index.md)

**Potential test file:** `main_test.py`

