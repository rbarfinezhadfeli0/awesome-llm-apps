# README.md Documentation
**File Path:** `rag_tutorials/autonomous_rag/README.md`
**Size:** 1409 bytes
**Last Modified:** 2025-11-15T12:51:46.094501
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
- **Lines:** 44
- **Characters:** 1406

## Source Code
```markdown
# 🤖 AutoRAG: Autonomous RAG with GPT-4o and Vector Database
This Streamlit application implements an Autonomous Retrieval-Augmented Generation (RAG) system using OpenAI's GPT-4o model and PgVector database. It allows users to upload PDF documents, add them to a knowledge base, and query the AI assistant with context from both the knowledge base and web searches.
Features

### Freatures 
- Chat interface for interacting with the AI assistant
- PDF document upload and processing
- Knowledge base integration using PostgreSQL and Pgvector
- Web search capability using DuckDuckGo
- Persistent storage of assistant data and conversations

### How to get Started?

1. Clone the GitHub repository
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/autonomous_rag
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure PgVector Database is running:
The app expects PgVector to be running on [localhost:5532](http://localhost:5532/). Adjust the configuration in the code if your setup is different.

```bash
docker run -d \
  -e POSTGRES_DB=ai \
  -e POSTGRES_USER=ai \
  -e POSTGRES_PASSWORD=ai \
  -e PGDATA=/var/lib/postgresql/data/pgdata \
  -v pgvolume:/var/lib/postgresql/data \
  -p 5532:5432 \
  --name pgvector \
  phidata/pgvector:16
```

4. Run the Streamlit App
```bash
streamlit run autorag.py
```

```

## Overview

This Markdown document contains:
- 3 heading(s)
- 1 link(s)

## Detailed Analysis

### Document Structure
- 🤖 AutoRAG: Autonomous RAG with GPT-4o and Vector Database
    - Freatures 
    - How to get Started?


## Dependencies
*No external dependencies detected.*

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.

## Related Files
**Same directory:** `rag_tutorials/autonomous_rag/` - [View folder docs](../rag_tutorials/autonomous_rag/index.md)

**Potential test file:** `README_test.md`

