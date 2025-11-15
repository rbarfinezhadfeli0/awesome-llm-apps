# README.md Documentation
**File Path:** `advanced_llm_apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory/README.md`
**Size:** 1148 bytes
**Last Modified:** 2025-11-15T12:51:45.902498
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
- **Lines:** 40
- **Characters:** 1145

## Source Code
```markdown
## 🧠 LLM App with Memory
This Streamlit app is an AI-powered chatbot that uses OpenAI's GPT-4o model with a persistent memory feature. It allows users to have conversations with the AI while maintaining context across multiple interactions.

### Features

- Utilizes OpenAI's GPT-4o model for generating responses
- Implements persistent memory using Mem0 and Qdrant vector store
- Allows users to view their conversation history
- Provides a user-friendly interface with Streamlit


### How to get Started?

1. Clone the GitHub repository
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure Qdrant is running:
The app expects Qdrant to be running on localhost:6333. Adjust the configuration in the code if your setup is different.

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

4. Run the Streamlit App
```bash
streamlit run llm_app_memory.py
```

```

## Overview

This Markdown document contains:
- 3 heading(s)
- 0 link(s)

## Detailed Analysis

### Document Structure
  - 🧠 LLM App with Memory
    - Features
    - How to get Started?


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory/` - [View folder docs](../advanced_llm_apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory/index.md)

**Potential test file:** `README_test.md`

