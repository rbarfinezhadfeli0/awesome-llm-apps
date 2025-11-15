# vector.py Documentation
**File Path:** `rag_tutorials/agentic_rag_math_agent/rag/vector.py`
**Size:** 2007 bytes
**Last Modified:** 2025-11-15T12:51:46.092501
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
- **Lines:** 54
- **Characters:** 1999

## Source Code
```python
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.core.schema import Document
from llama_index.core.node_parser import SimpleNodeParser
from llama_index.vector_stores.qdrant import QdrantVectorStore
from llama_index.embeddings.openai import OpenAIEmbedding
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from dotenv import load_dotenv
import pandas as pd
import os

# ✅ Load environment variables
load_dotenv("config/.env")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ✅ Load JEEBench dataset as Documents
def load_jeebench_documents():
    df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")
    documents = []
    for i, row in df.iterrows():
        q = row["question"]
        a = row["gold"]
        text = f"Q: {q}\nA: {a}"
        doc = Document(text=text, metadata={"source": "jee_bench", "index": i})
        documents.append(doc)
    return documents

# ✅ Build the vector index using Qdrant
def build_vector_index():
    documents = load_jeebench_documents()

    node_parser = SimpleNodeParser()
    nodes = node_parser.get_nodes_from_documents(documents)

    qdrant_client = QdrantClient(host="localhost", port=6333)
    collection_name = "math_agent"

    if not qdrant_client.collection_exists(collection_name=collection_name):
        qdrant_client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=1536, distance=Distance.COSINE)
        )

    vector_store = QdrantVectorStore(client=qdrant_client, collection_name=collection_name)
    embed_model = OpenAIEmbedding(api_key=OPENAI_API_KEY)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    index = VectorStoreIndex(nodes=nodes, embed_model=embed_model, storage_context=storage_context)
    index.storage_context.persist()

    print("✅ Qdrant vector index built and saved successfully.")

if __name__ == "__main__":
    build_vector_index()

```

## Overview

This Python file contains:
- 0 class(es)
- 2 function(s)
- 10 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`load_jeebench_documents()`**
- **`build_vector_index()`**

## Dependencies
- `llama_index.core`
- `llama_index.core.schema`
- `llama_index.core.node_parser`
- `llama_index.vector_stores.qdrant`
- `llama_index.embeddings.openai`
- `qdrant_client`
- `qdrant_client.models`
- `dotenv`
- `pandas`
- `os`

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `rag_tutorials/agentic_rag_math_agent/rag/` - [View folder docs](../rag_tutorials/agentic_rag_math_agent/rag/index.md)

**Potential test file:** `vector_test.py`

