# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/2_model_agnostic_agent/2_2_anthropic_adk_agent/agent.py`
**Size:** 1464 bytes
**Last Modified:** 2025-11-15T12:51:45.989499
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
- **Characters:** 1464

## Source Code
```python
import os
import random
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

def get_fun_fact():
    """Return a random fun fact"""
    facts = [
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still perfectly edible.",
        "Octopuses have three hearts and blue blood.",
        "A group of flamingos is called a 'flamboyance'.",
        "Bananas are berries, but strawberries aren't.",
        "A day on Venus is longer than its year.",
        "Wombat poop is cube-shaped.",
        "There are more possible games of chess than atoms in the observable universe.",
        "Dolphins have names for each other.",
    ]
    return random.choice(facts)

# Anthropic model via OpenRouter
model = LiteLlm(
    model="openrouter/anthropic/claude-sonnet-4-20250514",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

root_agent = Agent(
    name="anthropic_adk_agent",
    model=model,
    description="Fun fact agent using Anthropic Claude 4 Sonnet via OpenRouter",
    instruction="""
    You are a helpful assistant powered by Anthropic Claude 4 Sonnet that shares interesting fun facts. 
    Use the `get_fun_fact` tool when users ask for a fun fact or interesting information.
    Be enthusiastic and friendly in your responses.
    Always mention that you're powered by Anthropic Claude when introducing yourself.
    """,
    tools=[get_fun_fact],
) 
```

## Overview
Return a random fun fact

This Python file contains:
- 0 class(es)
- 1 function(s)
- 4 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`get_fun_fact()`**

## Dependencies
- `os`
- `random`
- `google.adk.agents`
- `google.adk.models.lite_llm`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/2_model_agnostic_agent/2_2_anthropic_adk_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/2_model_agnostic_agent/2_2_anthropic_adk_agent/index.md)

**Potential test file:** `agent_test.py`

