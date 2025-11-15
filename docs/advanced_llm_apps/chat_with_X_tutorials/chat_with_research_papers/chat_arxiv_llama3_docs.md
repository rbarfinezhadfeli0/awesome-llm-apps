# chat_arxiv_llama3.py Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/chat_arxiv_llama3.py`
**Size:** 714 bytes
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
- **Lines:** 23
- **Characters:** 708

## Source Code
```python
# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.arxiv import ArxivTools

# Set up the Streamlit app
st.title("Chat with Research Papers 🔎🤖")
st.caption("This app allows you to chat with arXiv research papers using Llama-3 running locally.")

# Create an instance of the Assistant
assistant = Agent(
model=Ollama(
    id="llama3.1:8b") , tools=[ArxivTools()], show_tool_calls=True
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
- `agno.models.ollama`
- `agno.tools.arxiv`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/index.md)

**Potential test file:** `chat_arxiv_llama3_test.py`

