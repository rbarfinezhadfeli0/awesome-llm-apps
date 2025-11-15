# chatgpt_clone_llama3.py Documentation
**File Path:** `advanced_llm_apps/cursor_ai_experiments/local_chatgpt_clone/chatgpt_clone_llama3.py`
**Size:** 1380 bytes
**Last Modified:** 2025-11-15T12:51:45.897498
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
- **Lines:** 36
- **Characters:** 1374

## Source Code
```python
import streamlit as st
from openai import OpenAI

# Set up the Streamlit App
st.title("ChatGPT Clone using Llama-3 🦙")
st.caption("Chat with locally hosted Llama-3 using the LM Studio 💯")

# Point to the local server setup using LM Studio
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

# Initialize the chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display the chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    # Generate response
    response = client.chat.completions.create(
        model="lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF",
        messages=st.session_state.messages, temperature=0.7
    )
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response.choices[0].message.content)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `streamlit`
- `openai`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_llm_apps/cursor_ai_experiments/local_chatgpt_clone/` - [View folder docs](../advanced_llm_apps/cursor_ai_experiments/local_chatgpt_clone/index.md)

**Potential test file:** `chatgpt_clone_llama3_test.py`

