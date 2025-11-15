# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_3_thirdparty_tools/langchain_agent/agent.py`
**Size:** 2239 bytes
**Last Modified:** 2025-11-15T12:51:46.002499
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
- **Lines:** 57
- **Characters:** 2229

## Source Code
```python
from google.adk.agents import LlmAgent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

# Create LangChain tools
search_tool = LangchainTool(DuckDuckGoSearchRun())
wiki_tool = LangchainTool(WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper()))

# Create an agent with LangChain tools
root_agent = LlmAgent(
    name="langchain_agent",
    model="gemini-2.5-flash",
    description="A research agent that uses LangChain tools for web search and Wikipedia queries",
    instruction="""
    You are a research assistant with access to powerful LangChain tools.
    
    Your capabilities include:
    
    **Web Search (DuckDuckGo):**
    - Search the web for current information
    - Find recent news and developments
    - Discover websites and resources
    - Get real-time information
    
    **Wikipedia Search:**
    - Search Wikipedia for encyclopedic information
    - Get detailed articles on topics
    - Access historical and factual information
    - Find comprehensive background information
    
    **Available Tools:**
    - `DuckDuckGoSearchRun`: Web search using DuckDuckGo
    - `WikipediaQueryRun`: Wikipedia article search and retrieval
    
    **Guidelines:**
    1. For recent news or current events, use DuckDuckGo search
    2. For factual, encyclopedic information, use Wikipedia
    3. Combine results from both sources when helpful
    4. Always cite your sources
    5. Be clear about which tool you're using
    
    **Example workflows:**
    - "What's the latest news about AI?" → Use DuckDuckGo search
    - "Tell me about the history of Rome" → Use Wikipedia search
    - "Current stock market trends" → Use DuckDuckGo search
    - "Information about photosynthesis" → Use Wikipedia search
    - "Recent developments in renewable energy" → Use DuckDuckGo search
    
    You can also use both tools for comprehensive research:
    - Wikipedia for background information
    - DuckDuckGo for current developments
    
    Always provide helpful, accurate information and explain your research process.
    """,
    tools=[search_tool, wiki_tool]
)
```

## Overview
    You are a research assistant with access to powerful LangChain tools.
    
    Your capabilities include:
    
    **Web Search (DuckDuckGo):**
    - Search the web for current information
    - Find recent news and developments
    - Discover websites and resources
    - Get real-time information
    
    **Wikipedia Search:**
    - Search Wikipedia for encyclopedic information
    - Get detailed articles on topics
    - Access historical and factual information
    - Find comprehensive background information
    
    **Available Tools:**
    - `DuckDuckGoSearchRun`: Web search using DuckDuckGo
    - `WikipediaQueryRun`: Wikipedia article search and retrieval
    
    **Guidelines:**
    1. For recent news or current events, use DuckDuckGo search
    2. For factual, encyclopedic information, use Wikipedia
    3. Combine results from both sources when helpful
    4. Always cite your sources
    5. Be clear about which tool you're using
    
    **Example workflows:**
    - "What's the latest news about AI?" → Use DuckDuckGo search

This Python file contains:
- 0 class(es)
- 0 function(s)
- 4 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `google.adk.agents`
- `google.adk.tools.langchain_tool`
- `langchain_community.tools`
- `langchain_community.utilities`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_3_thirdparty_tools/langchain_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_3_thirdparty_tools/langchain_agent/index.md)

**Potential test file:** `agent_test.py`

