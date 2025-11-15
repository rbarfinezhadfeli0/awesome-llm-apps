# chat_gmail.py Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/chat_gmail.py`
**Size:** 1427 bytes
**Last Modified:** 2025-11-15T12:51:45.792496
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
- **Lines:** 40
- **Characters:** 1424

## Source Code
```python
import tempfile
import streamlit as st
from embedchain import App

# Define the embedchain_bot function
def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4-turbo", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

# Create Streamlit app
st.title("Chat with your Gmail Inbox 📧")
st.caption("This app allows you to chat with your Gmail inbox using OpenAI API")

# Get the OpenAI API key from the user
openai_access_token = st.text_input("Enter your OpenAI API Key", type="password")

# Set the Gmail filter statically
gmail_filter = "to: me label:inbox"

# Add the Gmail data to the knowledge base if the OpenAI API key is provided
if openai_access_token:
    # Create a temporary directory to store the database
    db_path = tempfile.mkdtemp()
    # Create an instance of Embedchain App
    app = embedchain_bot(db_path, openai_access_token)
    app.add(gmail_filter, data_type="gmail")
    st.success(f"Added emails from Inbox to the knowledge base!")

    # Ask a question about the emails
    prompt = st.text_input("Ask any question about your emails")

    # Chat with the emails
    if prompt:
        answer = app.query(prompt)
        st.write(answer)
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
- `tempfile`
- `streamlit`
- `embedchain`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/index.md)

**Potential test file:** `chat_gmail_test.py`

