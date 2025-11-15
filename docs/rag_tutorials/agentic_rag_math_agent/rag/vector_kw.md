# vector.py - Keywords

**File:** `rag_tutorials/agentic_rag_math_agent/rag/vector.py`

**Total Keywords:** 101


## A

### `api_key`
- **Occurrences:** 1
- **Context:** `embed_model = OpenAIEmbedding(api_key=OPENAI_API_KEY)`
- **See:** [vector.py docs](./vector_docs.md)

### `append`
- **Occurrences:** 1
- **Context:** `documents.append(doc)`
- **See:** [vector.py docs](./vector_docs.md)


## B

### `Build`
- **Occurrences:** 1
- **Context:** `# ✅ Build the vector index using Qdrant`
- **See:** [vector.py docs](./vector_docs.md)

### `build`
- **Occurrences:** 1
- **Context:** `# ✅ Build the vector index using Qdrant`
- **See:** [vector.py docs](./vector_docs.md)

### `build_vector_index`
- **Occurrences:** 2
- **Context:** `def build_vector_index():`
- **See:** [vector.py docs](./vector_docs.md)

### `built`
- **Occurrences:** 1
- **Context:** `print("✅ Qdrant vector index built and saved successfully.")`
- **See:** [vector.py docs](./vector_docs.md)


## C

### `COSINE`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE)`
- **See:** [vector.py docs](./vector_docs.md)

### `client`
- **Occurrences:** 1
- **Context:** `vector_store = QdrantVectorStore(client=qdrant_client, collection_name=collection_name)`
- **See:** [vector.py docs](./vector_docs.md)

### `collection_exists`
- **Occurrences:** 1
- **Context:** `if not qdrant_client.collection_exists(collection_name=collection_name):`
- **See:** [vector.py docs](./vector_docs.md)

### `collection_name`
- **Occurrences:** 7
- **Context:** `collection_name = "math_agent"`
- **See:** [vector.py docs](./vector_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `load_dotenv("config/.env")`
- **See:** [vector.py docs](./vector_docs.md)

### `core`
- **Occurrences:** 3
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)

### `cosine`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE)`
- **See:** [vector.py docs](./vector_docs.md)

### `create_collection`
- **Occurrences:** 1
- **Context:** `qdrant_client.create_collection(`
- **See:** [vector.py docs](./vector_docs.md)


## D

### `Distance`
- **Occurrences:** 3
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [vector.py docs](./vector_docs.md)

### `Document`
- **Occurrences:** 2
- **Context:** `from llama_index.core.schema import Document`
- **See:** [vector.py docs](./vector_docs.md)

### `Documents`
- **Occurrences:** 6
- **Context:** `# ✅ Load JEEBench dataset as Documents`
- **See:** [vector.py docs](./vector_docs.md)

### `daman1209arora`
- **Occurrences:** 1
- **Context:** `df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")`
- **See:** [vector.py docs](./vector_docs.md)

### `dataset`
- **Occurrences:** 1
- **Context:** `# ✅ Load JEEBench dataset as Documents`
- **See:** [vector.py docs](./vector_docs.md)

### `datasets`
- **Occurrences:** 1
- **Context:** `df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")`
- **See:** [vector.py docs](./vector_docs.md)

### `def`
- **Occurrences:** 2
- **Context:** `def load_jeebench_documents():`
- **See:** [vector.py docs](./vector_docs.md)

### `distance`
- **Occurrences:** 3
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [vector.py docs](./vector_docs.md)

### `doc`
- **Occurrences:** 2
- **Context:** `doc = Document(text=text, metadata={"source": "jee_bench", "index": i})`
- **See:** [vector.py docs](./vector_docs.md)

### `document`
- **Occurrences:** 2
- **Context:** `from llama_index.core.schema import Document`
- **See:** [vector.py docs](./vector_docs.md)

### `documents`
- **Occurrences:** 6
- **Context:** `# ✅ Load JEEBench dataset as Documents`
- **See:** [vector.py docs](./vector_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [vector.py docs](./vector_docs.md)


## E

### `embed_model`
- **Occurrences:** 3
- **Context:** `embed_model = OpenAIEmbedding(api_key=OPENAI_API_KEY)`
- **See:** [vector.py docs](./vector_docs.md)

### `embeddings`
- **Occurrences:** 1
- **Context:** `from llama_index.embeddings.openai import OpenAIEmbedding`
- **See:** [vector.py docs](./vector_docs.md)

### `env`
- **Occurrences:** 1
- **Context:** `load_dotenv("config/.env")`
- **See:** [vector.py docs](./vector_docs.md)

### `environment`
- **Occurrences:** 1
- **Context:** `# ✅ Load environment variables`
- **See:** [vector.py docs](./vector_docs.md)


## F

### `from_defaults`
- **Occurrences:** 1
- **Context:** `storage_context = StorageContext.from_defaults(vector_store=vector_store)`
- **See:** [vector.py docs](./vector_docs.md)


## G

### `get_nodes_from_documents`
- **Occurrences:** 1
- **Context:** `nodes = node_parser.get_nodes_from_documents(documents)`
- **See:** [vector.py docs](./vector_docs.md)

### `getenv`
- **Occurrences:** 1
- **Context:** `OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")`
- **See:** [vector.py docs](./vector_docs.md)

### `gold`
- **Occurrences:** 1
- **Context:** `a = row["gold"]`
- **See:** [vector.py docs](./vector_docs.md)


## H

### `host`
- **Occurrences:** 1
- **Context:** `qdrant_client = QdrantClient(host="localhost", port=6333)`
- **See:** [vector.py docs](./vector_docs.md)


## I

### `index`
- **Occurrences:** 5
- **Context:** `doc = Document(text=text, metadata={"source": "jee_bench", "index": i})`
- **See:** [vector.py docs](./vector_docs.md)

### `iterrows`
- **Occurrences:** 1
- **Context:** `for i, row in df.iterrows():`
- **See:** [vector.py docs](./vector_docs.md)


## J

### `JEEBench`
- **Occurrences:** 2
- **Context:** `# ✅ Load JEEBench dataset as Documents`
- **See:** [vector.py docs](./vector_docs.md)

### `jee_bench`
- **Occurrences:** 1
- **Context:** `doc = Document(text=text, metadata={"source": "jee_bench", "index": i})`
- **See:** [vector.py docs](./vector_docs.md)

### `jeebench`
- **Occurrences:** 2
- **Context:** `# ✅ Load JEEBench dataset as Documents`
- **See:** [vector.py docs](./vector_docs.md)

### `json`
- **Occurrences:** 1
- **Context:** `df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")`
- **See:** [vector.py docs](./vector_docs.md)


## L

### `Load`
- **Occurrences:** 2
- **Context:** `# ✅ Load environment variables`
- **See:** [vector.py docs](./vector_docs.md)

### `llama_index`
- **Occurrences:** 5
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)

### `llama_index.core`
- **Occurrences:** 3
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)

### `llama_index.core.node_parser`
- **Occurrences:** 1
- **Context:** `from llama_index.core.node_parser import SimpleNodeParser`
- **See:** [vector.py docs](./vector_docs.md)

### `llama_index.core.schema`
- **Occurrences:** 1
- **Context:** `from llama_index.core.schema import Document`
- **See:** [vector.py docs](./vector_docs.md)

### `llama_index.embeddings.openai`
- **Occurrences:** 1
- **Context:** `from llama_index.embeddings.openai import OpenAIEmbedding`
- **See:** [vector.py docs](./vector_docs.md)

### `llama_index.vector_stores.qdrant`
- **Occurrences:** 1
- **Context:** `from llama_index.vector_stores.qdrant import QdrantVectorStore`
- **See:** [vector.py docs](./vector_docs.md)

### `load`
- **Occurrences:** 2
- **Context:** `# ✅ Load environment variables`
- **See:** [vector.py docs](./vector_docs.md)

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [vector.py docs](./vector_docs.md)

### `load_jeebench_documents`
- **Occurrences:** 2
- **Context:** `def load_jeebench_documents():`
- **See:** [vector.py docs](./vector_docs.md)

### `localhost`
- **Occurrences:** 1
- **Context:** `qdrant_client = QdrantClient(host="localhost", port=6333)`
- **See:** [vector.py docs](./vector_docs.md)


## M

### `math_agent`
- **Occurrences:** 1
- **Context:** `collection_name = "math_agent"`
- **See:** [vector.py docs](./vector_docs.md)

### `metadata`
- **Occurrences:** 1
- **Context:** `doc = Document(text=text, metadata={"source": "jee_bench", "index": i})`
- **See:** [vector.py docs](./vector_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [vector.py docs](./vector_docs.md)


## N

### `node_parser`
- **Occurrences:** 3
- **Context:** `from llama_index.core.node_parser import SimpleNodeParser`
- **See:** [vector.py docs](./vector_docs.md)

### `nodes`
- **Occurrences:** 3
- **Context:** `nodes = node_parser.get_nodes_from_documents(documents)`
- **See:** [vector.py docs](./vector_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `if not qdrant_client.collection_exists(collection_name=collection_name):`
- **See:** [vector.py docs](./vector_docs.md)


## O

### `OpenAIEmbedding`
- **Occurrences:** 2
- **Context:** `from llama_index.embeddings.openai import OpenAIEmbedding`
- **See:** [vector.py docs](./vector_docs.md)

### `openai`
- **Occurrences:** 1
- **Context:** `from llama_index.embeddings.openai import OpenAIEmbedding`
- **See:** [vector.py docs](./vector_docs.md)

### `openai_api_key`
- **Occurrences:** 3
- **Context:** `OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")`
- **See:** [vector.py docs](./vector_docs.md)

### `openaiembedding`
- **Occurrences:** 2
- **Context:** `from llama_index.embeddings.openai import OpenAIEmbedding`
- **See:** [vector.py docs](./vector_docs.md)


## P

### `pandas`
- **Occurrences:** 1
- **Context:** `import pandas as pd`
- **See:** [vector.py docs](./vector_docs.md)

### `persist`
- **Occurrences:** 1
- **Context:** `index.storage_context.persist()`
- **See:** [vector.py docs](./vector_docs.md)

### `port`
- **Occurrences:** 1
- **Context:** `qdrant_client = QdrantClient(host="localhost", port=6333)`
- **See:** [vector.py docs](./vector_docs.md)

### `print`
- **Occurrences:** 1
- **Context:** `print("✅ Qdrant vector index built and saved successfully.")`
- **See:** [vector.py docs](./vector_docs.md)


## Q

### `Qdrant`
- **Occurrences:** 3
- **Context:** `from llama_index.vector_stores.qdrant import QdrantVectorStore`
- **See:** [vector.py docs](./vector_docs.md)

### `QdrantClient`
- **Occurrences:** 2
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [vector.py docs](./vector_docs.md)

### `QdrantVectorStore`
- **Occurrences:** 2
- **Context:** `from llama_index.vector_stores.qdrant import QdrantVectorStore`
- **See:** [vector.py docs](./vector_docs.md)

### `qdrant`
- **Occurrences:** 3
- **Context:** `from llama_index.vector_stores.qdrant import QdrantVectorStore`
- **See:** [vector.py docs](./vector_docs.md)

### `qdrant_client`
- **Occurrences:** 6
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [vector.py docs](./vector_docs.md)

### `qdrant_client.models`
- **Occurrences:** 1
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [vector.py docs](./vector_docs.md)

### `qdrantclient`
- **Occurrences:** 2
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [vector.py docs](./vector_docs.md)

### `qdrantvectorstore`
- **Occurrences:** 2
- **Context:** `from llama_index.vector_stores.qdrant import QdrantVectorStore`
- **See:** [vector.py docs](./vector_docs.md)

### `question`
- **Occurrences:** 1
- **Context:** `q = row["question"]`
- **See:** [vector.py docs](./vector_docs.md)


## R

### `read_json`
- **Occurrences:** 1
- **Context:** `df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")`
- **See:** [vector.py docs](./vector_docs.md)

### `row`
- **Occurrences:** 3
- **Context:** `for i, row in df.iterrows():`
- **See:** [vector.py docs](./vector_docs.md)


## S

### `SimpleNodeParser`
- **Occurrences:** 2
- **Context:** `from llama_index.core.node_parser import SimpleNodeParser`
- **See:** [vector.py docs](./vector_docs.md)

### `StorageContext`
- **Occurrences:** 2
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)

### `saved`
- **Occurrences:** 1
- **Context:** `print("✅ Qdrant vector index built and saved successfully.")`
- **See:** [vector.py docs](./vector_docs.md)

### `schema`
- **Occurrences:** 1
- **Context:** `from llama_index.core.schema import Document`
- **See:** [vector.py docs](./vector_docs.md)

### `simplenodeparser`
- **Occurrences:** 2
- **Context:** `from llama_index.core.node_parser import SimpleNodeParser`
- **See:** [vector.py docs](./vector_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE)`
- **See:** [vector.py docs](./vector_docs.md)

### `source`
- **Occurrences:** 1
- **Context:** `doc = Document(text=text, metadata={"source": "jee_bench", "index": i})`
- **See:** [vector.py docs](./vector_docs.md)

### `storage_context`
- **Occurrences:** 4
- **Context:** `storage_context = StorageContext.from_defaults(vector_store=vector_store)`
- **See:** [vector.py docs](./vector_docs.md)

### `storagecontext`
- **Occurrences:** 2
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)

### `successfully`
- **Occurrences:** 1
- **Context:** `print("✅ Qdrant vector index built and saved successfully.")`
- **See:** [vector.py docs](./vector_docs.md)


## T

### `test`
- **Occurrences:** 1
- **Context:** `df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")`
- **See:** [vector.py docs](./vector_docs.md)

### `text`
- **Occurrences:** 3
- **Context:** `text = f"Q: {q}\nA: {a}"`
- **See:** [vector.py docs](./vector_docs.md)


## U

### `using`
- **Occurrences:** 1
- **Context:** `# ✅ Build the vector index using Qdrant`
- **See:** [vector.py docs](./vector_docs.md)


## V

### `VectorParams`
- **Occurrences:** 2
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [vector.py docs](./vector_docs.md)

### `VectorStoreIndex`
- **Occurrences:** 2
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)

### `variables`
- **Occurrences:** 1
- **Context:** `# ✅ Load environment variables`
- **See:** [vector.py docs](./vector_docs.md)

### `vector`
- **Occurrences:** 2
- **Context:** `# ✅ Build the vector index using Qdrant`
- **See:** [vector.py docs](./vector_docs.md)

### `vector_store`
- **Occurrences:** 3
- **Context:** `vector_store = QdrantVectorStore(client=qdrant_client, collection_name=collection_name)`
- **See:** [vector.py docs](./vector_docs.md)

### `vector_stores`
- **Occurrences:** 1
- **Context:** `from llama_index.vector_stores.qdrant import QdrantVectorStore`
- **See:** [vector.py docs](./vector_docs.md)

### `vectorparams`
- **Occurrences:** 2
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [vector.py docs](./vector_docs.md)

### `vectors_config`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE)`
- **See:** [vector.py docs](./vector_docs.md)

### `vectorstoreindex`
- **Occurrences:** 2
- **Context:** `from llama_index.core import VectorStoreIndex, StorageContext`
- **See:** [vector.py docs](./vector_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [vector.py docs](./vector_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [vector.py docs](./vector_docs.md)

