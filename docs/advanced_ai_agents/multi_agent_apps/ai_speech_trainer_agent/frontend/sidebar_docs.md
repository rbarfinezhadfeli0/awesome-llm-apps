# sidebar.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/sidebar.py`
**Size:** 616 bytes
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
- **Lines:** 24
- **Characters:** 603

## Source Code
```python
# Sidebar with About section
import streamlit as st

def render_sidebar():
    st.sidebar.header("About")
    st.sidebar.info(
        """
        **AI Speech Trainer** helps users improve their public speaking skills through:\
        
        
        📽️ Video Analysis\
        
        🗣️ Voice Analysis\
                
        📊 Content Analysis & Feedback\
        

        - Upload your video to receive a detailed feedback.

        - Improve your public speaking skills with AI-powered analysis.
        
        - Get personalized suggestions to enhance your performance.
        """
    ) 
```

## Overview
        **AI Speech Trainer** helps users improve their public speaking skills through:\
        
        
        📽️ Video Analysis\
        
        🗣️ Voice Analysis\
                
        📊 Content Analysis & Feedback\
        

        - Upload your video to receive a detailed feedback.

        - Improve your public speaking skills with AI-powered analysis.
        
        - Get personalized suggestions to enhance your performance.
        

This Python file contains:
- 0 class(es)
- 1 function(s)
- 1 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`render_sidebar()`**

## Dependencies
- `streamlit`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/index.md)

**Potential test file:** `sidebar_test.py`

