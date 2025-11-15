# chat_substack.py Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_substack/chat_substack.py`
**Size:** 1497 bytes
**Last Modified:** 2025-11-15T12:51:45.795496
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
- **Lines:** 41
- **Characters:** 1494

## Source Code
```python
import streamlit as st
from embedchain import App
import tempfile

# Define the embedchain_bot function
def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4-turbo", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

st.title("Chat with Substack Newsletter 📝")
st.caption("This app allows you to chat with Substack newsletter using OpenAI API")

# Get OpenAI API key from user
openai_access_token = st.text_input("OpenAI API Key", type="password")

if openai_access_token:
    # Create a temporary directory to store the database
    db_path = tempfile.mkdtemp()
    # Create an instance of Embedchain App
    app = embedchain_bot(db_path, openai_access_token)

    # Get the Substack blog URL from the user
    substack_url = st.text_input("Enter Substack Newsletter URL", type="default")

    if substack_url:
        # Add the Substack blog to the knowledge base
        app.add(substack_url, data_type='substack')
        st.success(f"Added {substack_url} to knowledge base!")

        # Ask a question about the Substack blog
        query = st.text_input("Ask any question about the substack newsletter!")

        # Query the Substack blog
        if query:
            result = app.query(query)
            st.write(result)

```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 3 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`embedchain_bot(db_path, api_key)`**

## Dependencies
- `streamlit`
- `embedchain`
- `tempfile`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_substack/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/chat_with_substack/index.md)

**Potential test file:** `chat_substack_test.py`

