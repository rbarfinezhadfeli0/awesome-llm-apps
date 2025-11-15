# chat_pdf.py Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_pdf/chat_pdf.py`
**Size:** 1104 bytes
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
- **Lines:** 38
- **Characters:** 1104

## Source Code
```python
import os
import tempfile
import streamlit as st
from embedchain import App

def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

st.title("Chat with PDF")

openai_access_token = st.text_input("OpenAI API Key", type="password")

if openai_access_token:
    db_path = tempfile.mkdtemp()
    app = embedchain_bot(db_path, openai_access_token)

    pdf_file = st.file_uploader("Upload a PDF file", type="pdf")

    if pdf_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
            f.write(pdf_file.getvalue())
            app.add(f.name, data_type="pdf_file")
        os.remove(f.name)
        st.success(f"Added {pdf_file.name} to knowledge base!")

    prompt = st.text_input("Ask a question about the PDF")

    if prompt:
        answer = app.chat(prompt)
        st.write(answer)

        
```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 4 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`embedchain_bot(db_path, api_key)`**

## Dependencies
- `os`
- `tempfile`
- `streamlit`
- `embedchain`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_pdf/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/chat_with_pdf/index.md)

**Potential test file:** `chat_pdf_test.py`

