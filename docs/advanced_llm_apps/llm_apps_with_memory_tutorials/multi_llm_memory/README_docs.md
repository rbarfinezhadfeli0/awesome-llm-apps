# README.md Documentation
**File Path:** `advanced_llm_apps/llm_apps_with_memory_tutorials/multi_llm_memory/README.md`
**Size:** 1112 bytes
**Last Modified:** 2025-11-15T12:51:45.904498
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
- **Characters:** 1109

## Source Code
```markdown
## 🧠 Multi-LLM App with Shared Memory
This Streamlit application demonstrates a multi-LLM system with a shared memory layer, allowing users to interact with different language models while maintaining conversation history and context across sessions.

### Features

- Support for multiple LLMs:
    - OpenAI's GPT-4o
    - Anthropic's Claude 3.5 Sonnet

- Persistent memory using Qdrant vector store
- User-specific conversation history
- Memory retrieval for contextual responses
- User-friendly interface with LLM selection

### How to get Started?

1. Clone the GitHub repository
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/multi_llm_memory
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure Qdrant is running:
The app expects Qdrant to be running on localhost:6333. Adjust the configuration in the code if your setup is different.

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. Run the Streamlit App
```bash
streamlit run multi_llm_memory.py
```
```

## Overview

This Markdown document contains:
- 3 heading(s)
- 0 link(s)

## Detailed Analysis

### Document Structure
  - 🧠 Multi-LLM App with Shared Memory
    - Features
    - How to get Started?


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/llm_apps_with_memory_tutorials/multi_llm_memory/` - [View folder docs](../advanced_llm_apps/llm_apps_with_memory_tutorials/multi_llm_memory/index.md)

**Potential test file:** `README_test.md`

