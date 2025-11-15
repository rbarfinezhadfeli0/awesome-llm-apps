# chat_arxiv.py Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/chat_arxiv.py`
**Size:** 1018 bytes
**Last Modified:** 2025-11-15T12:51:45.794496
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
- **Lines:** 31
- **Characters:** 1012

## Source Code
```python
# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.arxiv import ArxivTools

# Set up the Streamlit app
st.title("Chat with Research Papers 🔎🤖")
st.caption("This app allows you to chat with arXiv research papers using OpenAI GPT-4o model.")

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API Key", type="password")

# If OpenAI API key is provided, create an instance of Assistant
if openai_access_token:
    # Create an instance of the Assistant
    assistant = Agent(
    model=OpenAIChat(
        id="gpt-4o",
        max_tokens=1024,
        temperature=0.9,
        api_key=openai_access_token) , tools=[ArxivTools()]
    )

    # Get the search query from the user
    query= st.text_input("Enter the Search Query", type="default")
    
    if query:
        # Search the web using the AI Assistant
        response = assistant.run(query, stream=False)
        st.write(response.content)
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 4 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `streamlit`
- `agno.agent`
- `agno.models.openai`
- `agno.tools.arxiv`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/index.md)

**Potential test file:** `chat_arxiv_test.py`

