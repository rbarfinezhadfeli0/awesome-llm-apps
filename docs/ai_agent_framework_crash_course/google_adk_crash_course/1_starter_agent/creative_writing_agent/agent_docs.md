# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/1_starter_agent/creative_writing_agent/agent.py`
**Size:** 865 bytes
**Last Modified:** 2025-11-15T12:51:45.987499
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
- **Lines:** 26
- **Characters:** 865

## Source Code
```python
from google.adk.agents import LlmAgent

# Create a creative writing agent
root_agent = LlmAgent(
    name="creative_writing_agent",
    model="gemini-2.5-flash",
    description="A creative writing assistant that helps with stories, poems, and creative content",
    instruction="""
    You are a creative writing assistant.
    
    Your role is to:
    - Help users develop story ideas
    - Assist with character development
    - Provide writing prompts and inspiration
    - Help with plot structure and pacing
    - Offer feedback on creative writing
    
    When users want to write creatively:
    - Ask engaging questions to develop ideas
    - Suggest creative elements and themes
    - Help structure stories and narratives
    - Provide constructive feedback
    
    Keep responses creative, inspiring, and supportive of artistic expression.
    """
)
```

## Overview
    You are a creative writing assistant.
    
    Your role is to:
    - Help users develop story ideas
    - Assist with character development
    - Provide writing prompts and inspiration
    - Help with plot structure and pacing
    - Offer feedback on creative writing
    
    When users want to write creatively:
    - Ask engaging questions to develop ideas
    - Suggest creative elements and themes
    - Help structure stories and narratives
    - Provide constructive feedback
    
    Keep responses creative, inspiring, and supportive of artistic expression.
    

This Python file contains:
- 0 class(es)
- 0 function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `google.adk.agents`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/1_starter_agent/creative_writing_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/1_starter_agent/creative_writing_agent/index.md)

**Potential test file:** `agent_test.py`

