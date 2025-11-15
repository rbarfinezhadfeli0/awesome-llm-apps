# facial_expression_agent.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/agents/facial_expression_agent.py`
**Size:** 2491 bytes
**Last Modified:** 2025-11-15T12:51:45.706495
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
- **Lines:** 50
- **Characters:** 2491

## Source Code
```python
from agno.agent import Agent, RunResponse
from agno.models.together import Together
from agents.tools.facial_expression_tool import analyze_facial_expressions as facial_expression_tool
from agno.utils.pprint import pprint_run_response
from dotenv import load_dotenv
import os

load_dotenv()

# Define the facial expression agent
facial_expression_agent = Agent(
    name="facial-expression-agent",
    model=Together(id="meta-llama/Llama-3.3-70B-Instruct-Turbo-Free", api_key=os.getenv("TOGETHER_API_KEY")), 
    tools=[facial_expression_tool],
    description=
    '''
        You are a facial expression agent that will analyze facial expressions in videos to detect emotions and engagement.
        You will return the emotion timeline and engagement metrics.
    ''',
    instructions=[
        "You will be provided with a video file of a person speaking in a public setting.",
        "Your task is to analyze the facial expressions in the video to detect emotions and engagement.",
        "You will analyze the video frame by frame to detect and classify facial expressions such as happiness, sadness, anger, surprise, and neutrality.",
        "You will also analyze the engagement metrics such as eye contact count and smile count",
        "The response MUST be in the following JSON format:",
        "{",
            '"emotion_timeline": [emotion_timeline]',
                "engagement_metrics: {",
                    '"eye_contact_frequency": [eye contact_frequency]',
                    '"smile_frequency": [smile_frequency]',
                "}",
        "}",
        "The response MUST be in proper JSON format with keys and values in double quotes.",
        "The final response MUST not include any other text or anything else other than the JSON response.",
        "The final response MUST not include any backslashes in the JSON response.",
        "The final response MUST be a valid JSON object and MUST not have any unterminated strings in the JSON response."
    ],
    markdown=True,
    show_tool_calls=True,
    debug_mode=True
)

# video = "../../videos/my_video.mp4"
# prompt = f"Analyze facial expressions in the video file to detect emotions and engagement in the following video: {video}"
# facial_expression_agent.print_response(prompt, stream=True)

# # Run agent and return the response as a variable
# response: RunResponse = facial_expression_agent.run(prompt)
# # Print the response in markdown format
# pprint_run_response(response, markdown=True)
```

## Overview
        You are a facial expression agent that will analyze facial expressions in videos to detect emotions and engagement.
        You will return the emotion timeline and engagement metrics.
    

This Python file contains:
- 0 class(es)
- 0 function(s)
- 6 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `agno.models.together`
- `agents.tools.facial_expression_tool`
- `agno.utils.pprint`
- `dotenv`
- `os`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/agents/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/agents/index.md)

**Potential test file:** `facial_expression_agent_test.py`

