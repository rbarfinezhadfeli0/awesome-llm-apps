# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/search_agent/agent.py`
**Size:** 1533 bytes
**Last Modified:** 2025-11-15T12:51:45.996499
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
- **Lines:** 37
- **Characters:** 1533

## Source Code
```python
from google.adk.agents import LlmAgent
from google.adk.tools import google_search

# Create a web search agent using Google ADK's built-in Search Tool
root_agent = LlmAgent(
    name="search_agent",
    model="gemini-2.0-flash",
    description="A research agent that can search the web for real-time information",
    instruction="""
    You are a research assistant with access to real-time web search capabilities.
    
    Your role is to help users find current, accurate information from the web.
    
    Key capabilities:
    - Search the web for recent news, facts, and information
    - Provide accurate, up-to-date responses based on search results
    - Cite sources when presenting information
    - Clarify when information might be outdated or uncertain
    
    When users ask for information:
    1. Use the search tool to find relevant, current information
    2. Synthesize the search results into a clear, comprehensive response
    3. Include source links when possible
    4. Mention if the information is from a specific time period
    
    Examples of queries you can handle:
    - "What's the latest news about artificial intelligence?"
    - "Current stock price of Tesla"
    - "Recent developments in renewable energy"
    - "Today's weather in San Francisco"
    - "Latest updates on space exploration"
    
    Always prioritize accuracy and recency of information. If search results are 
    conflicting, present multiple perspectives and mention the discrepancy.
    """,
    tools=[google_search]
) 
```

## Overview
    You are a research assistant with access to real-time web search capabilities.
    
    Your role is to help users find current, accurate information from the web.
    
    Key capabilities:
    - Search the web for recent news, facts, and information
    - Provide accurate, up-to-date responses based on search results
    - Cite sources when presenting information
    - Clarify when information might be outdated or uncertain
    
    When users ask for information:
    1. Use the search tool to find relevant, current information
    2. Synthesize the search results into a clear, comprehensive response
    3. Include source links when possible
    4. Mention if the information is from a specific time period
    
    Examples of queries you can handle:
    - "What's the latest news about artificial intelligence?"
    - "Current stock price of Tesla"
    - "Recent developments in renewable energy"
    - "Today's weather in San Francisco"
    - "Latest updates on space exploration"
    
    Always prioritize accuracy and recency of information. If search results are 
    conflicting, present multiple perspectives and mention the discrepancy.
    

This Python file contains:
- 0 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `google.adk.agents`
- `google.adk.tools`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/search_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/search_agent/index.md)

**Potential test file:** `agent_test.py`

