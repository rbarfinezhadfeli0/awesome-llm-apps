# local_rag_agent.py Documentation
**File Path:** `rag_tutorials/local_rag_agent/local_rag_agent.py`
**Size:** 1180 bytes
**Last Modified:** 2025-11-15T12:51:46.101501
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
- **Lines:** 42
- **Characters:** 1180

## Source Code
```python
# Import necessary libraries
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.qdrant import Qdrant
from agno.knowledge.embedder.ollama import OllamaEmbedder
from agno.os import AgentOS

# Define the collection name for the vector database
collection_name = "thai-recipe-index"

# Set up Qdrant as the vector database with the embedder
vector_db = Qdrant(
    collection=collection_name,
    url="http://localhost:6333/",
    embedder=OllamaEmbedder()
)

# Define the knowledge base
knowledge_base = Knowledge(
    vector_db=vector_db,
)

# Add content to the knowledge base, comment out after the first run to avoid reloading
knowledge_base.add_content(
    url="https://phi-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf"
)

# Create the Agent using Ollama's llama3.2 model and the knowledge base
agent = Agent(
    name="Local RAG Agent",
    model=Ollama(id="llama3.2"),
    knowledge=knowledge_base,
)

# UI for RAG agent
agent_os = AgentOS(agents=[agent])
app = agent_os.get_app()

# Run the AgentOS app
if __name__ == "__main__":
    agent_os.serve(app="local_rag_agent:app", reload=True)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 6 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `agno.models.ollama`
- `agno.knowledge.knowledge`
- `agno.vectordb.qdrant`
- `agno.knowledge.embedder.ollama`
- `agno.os`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `rag_tutorials/local_rag_agent/` - [View folder docs](../rag_tutorials/local_rag_agent/index.md)

**Potential test file:** `local_rag_agent_test.py`

