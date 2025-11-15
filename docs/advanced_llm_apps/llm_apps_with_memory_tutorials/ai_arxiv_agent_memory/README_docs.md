# README.md Documentation
**File Path:** `advanced_llm_apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory/README.md`
**Size:** 1344 bytes
**Last Modified:** 2025-11-15T12:51:45.899498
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
- **Characters:** 1341

## Source Code
```markdown
## 📚 AI Research Agent with Memory
This Streamlit app implements an AI-powered research assistant that helps users search for academic papers on arXiv while maintaining a memory of user interests and past interactions. It utilizes OpenAI's GPT-4o-mini model for processing search results, MultiOn for web browsing, and Mem0 with Qdrant for maintaining user context.

### Features

- Search interface for querying arXiv papers
- AI-powered processing of search results for improved readability
- Persistent memory of user interests and past searches
- Utilizes OpenAI's GPT-4o-mini model for intelligent processing
- Implements memory storage and retrieval using Mem0 and Qdrant

### How to get Started?

1. Clone the GitHub repository
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory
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
streamlit run ai_arxiv_agent_memory.py
```

```

## Overview

This Markdown document contains:
- 3 heading(s)
- 0 link(s)

## Detailed Analysis

### Document Structure
  - 📚 AI Research Agent with Memory
    - Features
    - How to get Started?


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory/` - [View folder docs](../advanced_llm_apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory/index.md)

**Potential test file:** `README_test.md`

