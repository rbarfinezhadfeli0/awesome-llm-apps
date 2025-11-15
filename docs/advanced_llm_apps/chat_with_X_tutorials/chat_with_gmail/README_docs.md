# README.md Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/README.md`
**Size:** 1368 bytes
**Last Modified:** 2025-11-15T12:51:45.791496
**Extension:** `.md`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Markdown Documentation
- **Lines:** 43
- **Characters:** 1365

## Source Code
```markdown
## 📨 Chat with Gmail Inbox 

LLM app with RAG to chat with Gmail in just 30 lines of Python Code. The app uses Retrieval Augmented Generation (RAG) to provide accurate answers to questions based on the content of your Gmail Inbox.

### Features

- Connect to your Gmail Inbox
- Ask questions about the content of your emails
- Get accurate answers using RAG and the selected LLM

### Installation

1. Clone the repository

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail
```
2. Install the required dependencies

```bash
pip install -r requirements.txt
```

3. Set up your Google Cloud project and enable the Gmail API:

- Go to the [Google Cloud Console](https://console.cloud.google.com/) and create a new project.
- Navigate to "APIs & Services > OAuth consent screen" and configure the OAuth consent screen.
- Publish the OAuth consent screen by providing the necessary app information.
- Enable the Gmail API and create OAuth client ID credentials.
- Download the credentials in JSON format and save them as `credentials.json` in your working directory.

4. Get your OpenAI API Key

- Sign up for an [OpenAI account](https://platform.openai.com/) (or the LLM provider of your choice) and obtain your API key.

4. Run the Streamlit App

```bash
streamlit run chat_gmail.py
```



```

## Overview

This Markdown document contains:
- 3 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
  - 📨 Chat with Gmail Inbox 
    - Features
    - Installation


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/index.md)

**Potential test file:** `README_test.md`

