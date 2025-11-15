# app.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_1_agent_lifecycle_callbacks/app.py`
**Size:** 4877 bytes
**Last Modified:** 2025-11-15T12:51:46.011500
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
- **Lines:** 165
- **Characters:** 4834

## Source Code
```python
#!/usr/bin/env python3
"""
Streamlit App for Agent Lifecycle Callbacks Demo
"""

import streamlit as st
import asyncio
from agent import llm_agent_with_callbacks, runner
from google.genai import types

# Page configuration
st.set_page_config(
    page_title="Agent Lifecycle Callbacks Demo",
    page_icon="🔄",
    layout="wide"
)

# Title and description
st.title("🔄 Agent Lifecycle Callbacks Demo")
st.markdown("""
This demo shows how to use `before_agent_callback` and `after_agent_callback` to monitor agent execution.
Watch the console output to see the callback timing information.
""")

# Sidebar
with st.sidebar:
    st.header("📊 Callback Information")
    st.markdown("""
    **Before Callback:**
    - Records start time
    - Logs agent execution start
    
    **After Callback:**
    - Calculates execution duration
    - Logs completion time
    """)
    
    st.header("🔧 Technical Details")
    st.markdown("""
    - Uses `InMemoryRunner` for session management
    - Callbacks receive `CallbackContext` with agent info
    - State is shared between callbacks via session
    """)

# Main chat interface
st.header("💬 Chat with Agent")

# Define the get_response function
async def get_response(prompt_text: str) -> str:
    """Run agent with the given prompt"""
    user_id = "demo_user"
    session_id = "demo_session"
    
    # Get the bundled session service
    session_service = runner.session_service
    
    # Get or create session
    session = await session_service.get_session(
        app_name="agent_lifecycle_callback_demo", 
        user_id=user_id, 
        session_id=session_id
    )
    if not session:
        session = await session_service.create_session(
            app_name="agent_lifecycle_callback_demo",
            user_id=user_id,
            session_id=session_id
        )
    
    # Create user content
    user_content = types.Content(
        role='user',
        parts=[types.Part(text=prompt_text)]
    )
    
    # Run agent and get response
    response_text = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=user_content
    ):
        if event.is_final_response() and event.content:
            response_text = event.content.parts[0].text.strip()
            # Don't break - let the loop complete to ensure callbacks run
    
    return response_text

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add assistant response to chat history
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Show loading message
        message_placeholder.markdown("🤔 Thinking...")
        
        # Get response
        response = asyncio.run(get_response(prompt))
        
        # Update placeholder with response
        message_placeholder.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Quick test buttons
st.markdown("---")
st.header("⚡ Quick Tests")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("👋 Greeting Test"):
        with st.chat_message("user"):
            st.markdown("Hello, how are you?")
        with st.chat_message("assistant"):
            with st.spinner("🤖 Agent is processing..."):
                response = asyncio.run(get_response("Hello, how are you?"))
                st.markdown(response)

with col2:
    if st.button("🧮 Math Test"):
        with st.chat_message("user"):
            st.markdown("What's 2 + 2?")
        with st.chat_message("assistant"):
            with st.spinner("🤖 Agent is processing..."):
                response = asyncio.run(get_response("What's 2 + 2?"))
                st.markdown(response)

with col3:
    if st.button("😄 Joke Test"):
        with st.chat_message("user"):
            st.markdown("Tell me a short joke")
        with st.chat_message("assistant"):
            with st.spinner("🤖 Agent is processing..."):
                response = asyncio.run(get_response("Tell me a short joke"))
                st.markdown(response)

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Check the console/terminal for callback timing information</p>
</div>
""", unsafe_allow_html=True) 
```

## Overview
Streamlit App for Agent Lifecycle Callbacks Demo


This Python file contains:
- 0 class(es)
- 1 function(s)
- 4 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `streamlit`
- `asyncio`
- `agent`
- `google.genai`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_1_agent_lifecycle_callbacks/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_1_agent_lifecycle_callbacks/index.md)

**Potential test file:** `app_test.py`

