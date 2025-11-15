# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/realtime/agent.py`
**Size:** 3564 bytes
**Last Modified:** 2025-11-15T12:51:46.032500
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
- **Lines:** 105
- **Characters:** 3543

## Source Code
```python
import asyncio
from agents import function_tool
from agents.realtime import RealtimeAgent, RealtimeRunner, realtime_handoff

"""
Basic realtime voice agent example using OpenAI's Realtime API.
Run it via: python agent.py

This demonstrates the core realtime components from the official guide:
https://openai.github.io/openai-agents-python/realtime/guide/

Core Components:
1. RealtimeAgent - Agent with instructions, tools, and handoffs
2. RealtimeRunner - Manages configuration and sessions
3. RealtimeSession - Single conversation session
4. Event handling - Process audio, transcripts, and tool calls
"""

# Basic function tool
@function_tool
def get_weather(city: str) -> str:
    """Get current weather for a city."""
    print(f"[debug] get_weather called with city: {city}")
    return f"The weather in {city} is sunny, 72°F"

@function_tool
def book_appointment(date: str, time: str, service: str) -> str:
    """Book an appointment."""
    print(f"[debug] book_appointment called: {service} on {date} at {time}")
    return f"Appointment booked for {service} on {date} at {time}"

# Specialized agent for handoffs
billing_agent = RealtimeAgent(
    name="Billing Support",
    instructions="You specialize in billing and payment issues.",
)

# Main realtime agent
agent = RealtimeAgent(
    name="Assistant",
    instructions="You are a helpful voice assistant. Keep responses brief and conversational.",
    tools=[get_weather, book_appointment],
    handoffs=[
        realtime_handoff(billing_agent, tool_description="Transfer to billing support")
    ]
)

async def main():
    """Basic realtime session example"""
    
    print("🎙️ Basic Realtime Voice Agent")
    print("=" * 40)
    
    # Set up the runner with basic configuration
    runner = RealtimeRunner(
        starting_agent=agent,
        config={
            "model_settings": {
                "model_name": "gpt-4o-realtime-preview",
                "voice": "alloy",
                "modalities": ["text", "audio"],
                "input_audio_transcription": {
                    "model": "whisper-1"
                },
                "turn_detection": {
                    "type": "server_vad",
                    "threshold": 0.5,
                    "silence_duration_ms": 200
                }
            }
        }
    )
    
    # Start the session
    print("Starting realtime session...")
    session = await runner.run()
    
    print("Session started! Speak naturally - agent will respond in real-time.")
    print("Try: 'What's the weather in Paris?' or 'Book appointment tomorrow at 2pm'")
    print("Press Ctrl+C to end")
    print("-" * 40)
    
    # Handle session events
    async with session:
        try:
            async for event in session:
                # Handle key event types
                if event.type == "response.audio_transcript.done":
                    print(f"🤖 Assistant: {event.transcript}")
                    
                elif event.type == "conversation.item.input_audio_transcription.completed":
                    print(f"👤 User: {event.transcript}")
                    
                elif event.type == "response.function_call_arguments.done":
                    print(f"🔧 Tool called: {event.name}")
                    
                elif event.type == "error":
                    print(f"❌ Error: {event.error}")
                    break
                    
        except KeyboardInterrupt:
            print("\n⏹️ Session ended")

if __name__ == "__main__":
    asyncio.run(main())

```

## Overview
Basic realtime voice agent example using OpenAI's Realtime API.
Run it via: python agent.py

This demonstrates the core realtime components from the official guide:
https://openai.github.io/openai-agents-python/realtime/guide/

Core Components:
1. RealtimeAgent - Agent with instructions, tools, and handoffs
2. RealtimeRunner - Manages configuration and sessions
3. RealtimeSession - Single conversation session
4. Event handling - Process audio, transcripts, and tool calls


This Python file contains:
- 0 class(es)
- 3 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `asyncio`
- `agents`
- `agents.realtime`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/realtime/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/realtime/index.md)

**Potential test file:** `agent_test.py`

