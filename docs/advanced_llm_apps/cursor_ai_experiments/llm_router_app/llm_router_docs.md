# llm_router.py Documentation
**File Path:** `advanced_llm_apps/cursor_ai_experiments/llm_router_app/llm_router.py`
**Size:** 1696 bytes
**Last Modified:** 2025-11-15T12:51:45.896498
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
- **Lines:** 52
- **Characters:** 1696

## Source Code
```python
import os

os.environ["OPENAI_API_KEY"] = "your_openai_api_key"
os.environ['TOGETHERAI_API_KEY'] = "your_togetherai_api_key"

import streamlit as st
from routellm.controller import Controller

# Initialize RouteLLM client
client = Controller(
    routers=["mf"],
    strong_model="gpt-4o-mini",
    weak_model="together_ai/meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
)

# Set up Streamlit app
st.title("RouteLLM Chat App")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "model" in message:
            st.caption(f"Model used: {message['model']}")

# Chat input
if prompt := st.chat_input("What is your message?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get RouteLLM response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        response = client.chat.completions.create(
            model="router-mf-0.11593",
            messages=[{"role": "user", "content": prompt}]
        )
        message_content = response['choices'][0]['message']['content']
        model_name = response['model']
        
        # Display assistant's response
        message_placeholder.markdown(message_content)
        st.caption(f"Model used: {model_name}")
    
    # Add assistant's response to chat history
    st.session_state.messages.append({"role": "assistant", "content": message_content, "model": model_name})
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `os`
- `streamlit`
- `routellm.controller`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_llm_apps/cursor_ai_experiments/llm_router_app/` - [View folder docs](../advanced_llm_apps/cursor_ai_experiments/llm_router_app/index.md)

**Potential test file:** `llm_router_test.py`

