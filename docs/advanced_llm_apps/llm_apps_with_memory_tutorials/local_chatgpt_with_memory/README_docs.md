# README.md Documentation
**File Path:** `advanced_llm_apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory/README.md`
**Size:** 1263 bytes
**Last Modified:** 2025-11-15T12:51:45.903498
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
- **Lines:** 41
- **Characters:** 1260

## Source Code
```markdown
## 🧠 Local ChatGPT using Llama 3.1 with Personal Memory
This Streamlit application implements a fully local ChatGPT-like experience using Llama 3.1, featuring personalized memory storage for each user. All components, including the language model, embeddings, and vector store, run locally without requiring external API keys.

### Features
- Fully local implementation with no external API dependencies
- Powered by Llama 3.1 via Ollama
- Personal memory space for each user
- Local embedding generation using Nomic Embed
- Vector storage with Qdrant

### How to get Started?

1. Clone the GitHub repository
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory
```

2. Install the required dependencies:

```bash
cd awesome-llm-apps/rag_tutorials/local_rag_agent
pip install -r requirements.txt
```

3. Install and start [Qdrant](https://qdrant.tech/documentation/guides/installation/) vector database locally

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. Install [Ollama](https://ollama.com/download) and pull Llama 3.1
```bash
ollama pull llama3.1
```

5. Run the Streamlit App
```bash
streamlit run local_chatgpt_memory.py
```
```

## Overview

This Markdown document contains:
- 3 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
  - 🧠 Local ChatGPT using Llama 3.1 with Personal Memory
    - Features
    - How to get Started?


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory/` - [View folder docs](../advanced_llm_apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory/index.md)

**Potential test file:** `README_test.md`

