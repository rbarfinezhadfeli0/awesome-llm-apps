# page_congif.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/page_congif.py`
**Size:** 812 bytes
**Last Modified:** 2025-11-15T12:51:45.709495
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
- **Characters:** 802

## Source Code
```python
import streamlit as st
from sidebar import render_sidebar

def render_page_config():
    # Set page configuration
    st.set_page_config(
        page_icon="🎙️", 
        page_title="AI Speech Trainer", 
        initial_sidebar_state="auto",
        layout="wide")

    # Load external CSS
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    
    # Sidebar
    render_sidebar()

    # Main title with an icon
    st.markdown(
        """
        <div class="custom-header"'>
            <span>🗣️ AI Speech Trainer</span><br>
            <span>Your personal coach for public speaking</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Horizontal line
    st.markdown("<hr class='custom-hr'>", unsafe_allow_html=True)
```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 2 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`render_page_config()`**

## Dependencies
- `streamlit`
- `sidebar`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/index.md)

**Potential test file:** `page_congif_test.py`

