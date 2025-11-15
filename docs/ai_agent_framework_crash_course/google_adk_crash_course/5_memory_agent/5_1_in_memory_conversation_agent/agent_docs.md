# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/5_memory_agent/5_1_in_memory_conversation_agent/agent.py`
**Size:** 2231 bytes
**Last Modified:** 2025-11-15T12:51:46.007499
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
- **Lines:** 75
- **Characters:** 2231

## Source Code
```python
import asyncio
import os
import uuid
from google.adk.agents import LlmAgent
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
from dotenv import load_dotenv

# Load environment variables (for API key)
load_dotenv()

# Create session service and agent
session_service = InMemorySessionService()
agent = LlmAgent(
    name="memory_agent",
    model="gemini-2.5-flash",
    description="A simple agent that remembers conversations",
    instruction="You are a helpful assistant. Remember what users tell you and reference it in future conversations."
)

# Create runner with session service
runner = Runner(
    agent=agent,
    app_name="demo",
    session_service=session_service
)

async def chat(user_id: str, message: str) -> str:
    """Simple chat function with memory using Runner"""
    session_id = f"session_{user_id}"
    
    # Create or get session
    session = await session_service.get_session(app_name="demo", user_id=user_id, session_id=session_id)
    if not session:
        # Create new session with initial state
        session = await session_service.create_session(
            app_name="demo",
            user_id=user_id,
            session_id=session_id,
            state={"conversation_history": []}
        )
    
    # Create user content
    user_content = types.Content(
        role='user',
        parts=[types.Part(text=message)]
    )
    
    # Run the agent with session
    response_text = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=user_content
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                response_text = event.content.parts[0].text
            break
    
    return response_text

# Test the memory
if __name__ == "__main__":
    async def test():
        user_id = "test_user"
        messages = ["My name is Alice", "What's my name?", "I love pizza", "What do I love?"]
        
        for msg in messages:
            print(f"\nUser: {msg}")
            response = await chat(user_id, msg)
            print(f"Assistant: {response}")
    
    asyncio.run(test()) 
```

## Overview

This Python file contains:
- 0 class(es)
- 2 function(s)
- 8 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `asyncio`
- `os`
- `uuid`
- `google.adk.agents`
- `google.adk.sessions`
- `google.adk.runners`
- `google.genai`
- `dotenv`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/5_memory_agent/5_1_in_memory_conversation_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/5_memory_agent/5_1_in_memory_conversation_agent/index.md)

**Potential test file:** `agent_test.py`

