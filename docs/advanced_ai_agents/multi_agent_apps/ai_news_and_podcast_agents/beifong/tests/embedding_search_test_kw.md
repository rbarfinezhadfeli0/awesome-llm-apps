# embedding_search_test.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tests/embedding_search_test.py`

**Total Keywords:** 190


## A

### `API`
- **Occurrences:** 3
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `ArgumentParser`
- **Occurrences:** 1
- **Context:** `parser = argparse.ArgumentParser(description="Search for articles using FAISS")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `add_argument`
- **Occurrences:** 7
- **Context:** `parser.add_argument(`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `api`
- **Occurrences:** 3
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `api_key`
- **Occurrences:** 7
- **Context:** `client = OpenAI(api_key=openai_api_key)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `argparse`
- **Occurrences:** 2
- **Context:** `import argparse`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `args`
- **Occurrences:** 10
- **Context:** `args = parse_arguments()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `argumentparser`
- **Occurrences:** 1
- **Context:** `parser = argparse.ArgumentParser(description="Search for articles using FAISS")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `article_id_map`
- **Occurrences:** 1
- **Context:** `mapping_path="databases/faiss/article_id_map.npy",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `article_ids`
- **Occurrences:** 4
- **Context:** `def get_article_details(tracking_db_path, article_ids):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `article_index`
- **Occurrences:** 1
- **Context:** `index_path="databases/faiss/article_index.faiss",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `articles`
- **Occurrences:** 2
- **Context:** `print(f"Searching {index_type} FAISS index with {len(id_map)} articles...")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `astype`
- **Occurrences:** 1
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## C

### `client`
- **Occurrences:** 4
- **Context:** `def generate_query_embedding(client, query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `clusters`
- **Occurrences:** 1
- **Context:** `help="Number of clusters to search (for IVF indexes)",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `config`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `from db.connection import execute_query`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `crawled_articles`
- **Occurrences:** 1
- **Context:** `FROM crawled_articles`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## D

### `data`
- **Occurrences:** 1
- **Context:** `return response.data[0].embedding, model`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `databases`
- **Occurrences:** 2
- **Context:** `index_path="databases/faiss/article_index.faiss",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `db.config`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `db.connection`
- **Occurrences:** 1
- **Context:** `from db.connection import execute_query`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `def`
- **Occurrences:** 7
- **Context:** `def generate_query_embedding(client, query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `default`
- **Occurrences:** 3
- **Context:** `default=5,`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `depth`
- **Occurrences:** 1
- **Context:** `help="Search depth (for HNSW indexes)",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `parser = argparse.ArgumentParser(description="Search for articles using FAISS")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `distance`
- **Occurrences:** 7
- **Context:** `distance = float(distances[0][i])`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `distances`
- **Occurrences:** 2
- **Context:** `distances, indices = faiss_index.search(query_vector, top_k)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `during`
- **Occurrences:** 1
- **Context:** `print(f"Error during search: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## E

### `Error`
- **Occurrences:** 4
- **Context:** `print(f"Error generating query embedding: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Exception`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `efsearch`
- **Occurrences:** 5
- **Context:** `faiss_index.hnsw.efSearch = search_params["ef"]`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `elif`
- **Occurrences:** 3
- **Context:** `elif isinstance(faiss_index, faiss.IndexIVFFlat):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `embedding`
- **Occurrences:** 4
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `embedding_model`
- **Occurrences:** 2
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `embeddings`
- **Occurrences:** 1
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `enumerate`
- **Occurrences:** 2
- **Context:** `for i, result in enumerate(results):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `env`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `environment`
- **Occurrences:** 1
- **Context:** `help="OpenAI API Key (overrides environment variables)",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `error`
- **Occurrences:** 4
- **Context:** `print(f"Error generating query embedding: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `except`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `exception`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `execute_query`
- **Occurrences:** 2
- **Context:** `from db.connection import execute_query`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `exists`
- **Occurrences:** 2
- **Context:** `if not os.path.exists(index_path):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `exit`
- **Occurrences:** 2
- **Context:** `exit(1)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `exp`
- **Occurrences:** 1
- **Context:** `similarity = float(np.exp(-distance))`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## F

### `FAISS`
- **Occurrences:** 13
- **Context:** `import faiss`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Failed`
- **Occurrences:** 1
- **Context:** `raise ValueError("Failed to generate query embedding")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `FileNotFoundError`
- **Occurrences:** 2
- **Context:** `raise FileNotFoundError(f"FAISS index not found at {index_path}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `raise ValueError("Failed to generate query embedding")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `fais_mapping_path`
- **Occurrences:** 3
- **Context:** `FAISS_INDEX_PATH, FAIS_MAPPING_PATH = get_faiss_db_path()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `faiss`
- **Occurrences:** 13
- **Context:** `import faiss`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `faiss_index`
- **Occurrences:** 15
- **Context:** `faiss_index = load_faiss_index(index_path)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `faiss_index_path`
- **Occurrences:** 3
- **Context:** `FAISS_INDEX_PATH, FAIS_MAPPING_PATH = get_faiss_db_path()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `fetch`
- **Occurrences:** 1
- **Context:** `return execute_query(tracking_db_path, query, article_ids, fetch=True)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `file`
- **Occurrences:** 3
- **Context:** `help="Path to the FAISS index file",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `filenotfounderror`
- **Occurrences:** 2
- **Context:** `raise FileNotFoundError(f"FAISS index not found at {index_path}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `flat`
- **Occurrences:** 1
- **Context:** `index_type = "flat"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `float`
- **Occurrences:** 2
- **Context:** `distance = float(distances[0][i])`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `float32`
- **Occurrences:** 1
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `found`
- **Occurrences:** 3
- **Context:** `raise FileNotFoundError(f"FAISS index not found at {index_path}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## G

### `generate`
- **Occurrences:** 1
- **Context:** `raise ValueError("Failed to generate query embedding")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `generate_query_embedding`
- **Occurrences:** 2
- **Context:** `def generate_query_embedding(client, query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `generating`
- **Occurrences:** 1
- **Context:** `print(f"Error generating query embedding: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `get`
- **Occurrences:** 1
- **Context:** `similarity_pct = result.get("similarity", 0) * 100`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `get_article_details`
- **Occurrences:** 2
- **Context:** `def get_article_details(tracking_db_path, article_ids):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `get_faiss_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_faiss_db_path`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `get_tracking_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## H

### `HNSW`
- **Occurrences:** 8
- **Context:** `if hasattr(faiss_index, "hnsw") and "ef" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `hasattr`
- **Occurrences:** 2
- **Context:** `if hasattr(faiss_index, "hnsw") and "ef" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `help`
- **Occurrences:** 7
- **Context:** `help="Search query text",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `hnsw`
- **Occurrences:** 8
- **Context:** `if hasattr(faiss_index, "hnsw") and "ef" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## I

### `IVF`
- **Occurrences:** 3
- **Context:** `print(f"Using IVF index with nprobe = {faiss_index.nprobe}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `IndexFlatL2`
- **Occurrences:** 1
- **Context:** `if isinstance(faiss_index, faiss.IndexFlatL2):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `IndexIVF`
- **Occurrences:** 1
- **Context:** `if isinstance(faiss_index, faiss.IndexIVF) and "nprobe" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `IndexIVFFlat`
- **Occurrences:** 1
- **Context:** `elif isinstance(faiss_index, faiss.IndexIVFFlat):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `IndexIVFPQ`
- **Occurrences:** 1
- **Context:** `elif isinstance(faiss_index, faiss.IndexIVFPQ):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `id_map`
- **Occurrences:** 4
- **Context:** `id_map = load_id_mapping(mapping_path)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `idx`
- **Occurrences:** 3
- **Context:** `result_article_ids = [id_map[idx] for idx in indices[0] if idx < len(id_map)]`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `index`
- **Occurrences:** 6
- **Context:** `raise FileNotFoundError(f"FAISS index not found at {index_path}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `index_path`
- **Occurrences:** 9
- **Context:** `def load_faiss_index(index_path=FAISS_INDEX_PATH):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `index_type`
- **Occurrences:** 6
- **Context:** `index_type = "unknown"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `indexes`
- **Occurrences:** 2
- **Context:** `help="Number of clusters to search (for IVF indexes)",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `indexflatl2`
- **Occurrences:** 1
- **Context:** `if isinstance(faiss_index, faiss.IndexFlatL2):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `indexivf`
- **Occurrences:** 1
- **Context:** `if isinstance(faiss_index, faiss.IndexIVF) and "nprobe" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `indexivfflat`
- **Occurrences:** 1
- **Context:** `elif isinstance(faiss_index, faiss.IndexIVFFlat):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `indexivfpq`
- **Occurrences:** 1
- **Context:** `elif isinstance(faiss_index, faiss.IndexIVFPQ):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `indices`
- **Occurrences:** 2
- **Context:** `distances, indices = faiss_index.search(query_vector, top_k)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `int`
- **Occurrences:** 3
- **Context:** `type=int,`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `isinstance`
- **Occurrences:** 4
- **Context:** `if isinstance(faiss_index, faiss.IndexIVF) and "nprobe" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `ivf`
- **Occurrences:** 3
- **Context:** `print(f"Using IVF index with nprobe = {faiss_index.nprobe}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `ivfflat`
- **Occurrences:** 1
- **Context:** `index_type = "ivfflat"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `ivfpq`
- **Occurrences:** 1
- **Context:** `index_type = "ivfpq"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## K

### `Key`
- **Occurrences:** 3
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `key`
- **Occurrences:** 3
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## L

### `len`
- **Occurrences:** 5
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `return np.load(mapping_path).tolist()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `load_api_key`
- **Occurrences:** 3
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `load_faiss_index`
- **Occurrences:** 2
- **Context:** `def load_faiss_index(index_path=FAISS_INDEX_PATH):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `load_id_mapping`
- **Occurrences:** 2
- **Context:** `def load_id_mapping(mapping_path=FAIS_MAPPING_PATH):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## M

### `mapping`
- **Occurrences:** 2
- **Context:** `raise FileNotFoundError(f"ID mapping not found at {mapping_path}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `mapping_path`
- **Occurrences:** 9
- **Context:** `def load_id_mapping(mapping_path=FAIS_MAPPING_PATH):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `model`
- **Occurrences:** 4
- **Context:** `def generate_query_embedding(client, query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## N

### `Number`
- **Occurrences:** 2
- **Context:** `help="Number of results to return",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `nfound`
- **Occurrences:** 1
- **Context:** `print(f"\nFound {len(results)} results:\n")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `not`
- **Occurrences:** 9
- **Context:** `if not os.path.exists(index_path):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `nprobe`
- **Occurrences:** 13
- **Context:** `if isinstance(faiss_index, faiss.IndexIVF) and "nprobe" in search_params:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `npy`
- **Occurrences:** 1
- **Context:** `mapping_path="databases/faiss/article_id_map.npy",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `number`
- **Occurrences:** 2
- **Context:** `help="Number of results to return",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## O

### `OpenAI`
- **Occurrences:** 6
- **Context:** `from openai import OpenAI`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `openai`
- **Occurrences:** 6
- **Context:** `from openai import OpenAI`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `openai_api_key`
- **Occurrences:** 7
- **Context:** `openai_api_key=None,`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `overrides`
- **Occurrences:** 1
- **Context:** `help="OpenAI API Key (overrides environment variables)",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## P

### `Path`
- **Occurrences:** 4
- **Context:** `if not os.path.exists(index_path):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Please`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Published`
- **Occurrences:** 1
- **Context:** `print(f"   Published: {result['published_date']}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `parse_args`
- **Occurrences:** 1
- **Context:** `return parser.parse_args()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `parse_arguments`
- **Occurrences:** 2
- **Context:** `def parse_arguments():`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `parser`
- **Occurrences:** 9
- **Context:** `parser = argparse.ArgumentParser(description="Search for articles using FAISS")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `path`
- **Occurrences:** 4
- **Context:** `if not os.path.exists(index_path):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `placeholders`
- **Occurrences:** 2
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `please`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `print`
- **Occurrences:** 20
- **Context:** `print(f"Error generating query embedding: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `print_exc`
- **Occurrences:** 2
- **Context:** `traceback.print_exc()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `print_search_results`
- **Occurrences:** 2
- **Context:** `def print_search_results(results):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `published`
- **Occurrences:** 1
- **Context:** `print(f"   Published: {result['published_date']}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `published_date`
- **Occurrences:** 2
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## Q

### `query`
- **Occurrences:** 7
- **Context:** `print(f"Error generating query embedding: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `query_embedding`
- **Occurrences:** 3
- **Context:** `query_embedding, _ = generate_query_embedding(client, query_text)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `query_text`
- **Occurrences:** 5
- **Context:** `def generate_query_embedding(client, query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `query_vector`
- **Occurrences:** 2
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## R

### `Relevance`
- **Occurrences:** 1
- **Context:** `print(f"   Relevance: {similarity_pct:.1f}%")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `raise`
- **Occurrences:** 4
- **Context:** `raise FileNotFoundError(f"FAISS index not found at {index_path}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `read_index`
- **Occurrences:** 1
- **Context:** `return faiss.read_index(index_path)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `relevance`
- **Occurrences:** 1
- **Context:** `print(f"   Relevance: {similarity_pct:.1f}%")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `required`
- **Occurrences:** 1
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `response`
- **Occurrences:** 2
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `result`
- **Occurrences:** 14
- **Context:** `for i, result in enumerate(results):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `result_article_ids`
- **Occurrences:** 2
- **Context:** `result_article_ids = [id_map[idx] for idx in indices[0] if idx < len(id_map)]`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `results`
- **Occurrences:** 12
- **Context:** `results = get_article_details(tracking_db_path, result_article_ids)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## S

### `SELECT`
- **Occurrences:** 1
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Search`
- **Occurrences:** 6
- **Context:** `distances, indices = faiss_index.search(query_vector, top_k)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Searching`
- **Occurrences:** 1
- **Context:** `print(f"Searching {index_type} FAISS index with {len(id_map)} articles...")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Set`
- **Occurrences:** 3
- **Context:** `print(f"Set nprobe to {faiss_index.nprobe}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Summary`
- **Occurrences:** 6
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `score`
- **Occurrences:** 1
- **Context:** `result["score"] = similarity`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `search`
- **Occurrences:** 6
- **Context:** `distances, indices = faiss_index.search(query_vector, top_k)`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `search_articles`
- **Occurrences:** 2
- **Context:** `def search_articles(`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `search_params`
- **Occurrences:** 11
- **Context:** `search_params=None,`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `searching`
- **Occurrences:** 1
- **Context:** `print(f"Searching {index_type} FAISS index with {len(id_map)} articles...")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `select`
- **Occurrences:** 1
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `set`
- **Occurrences:** 3
- **Context:** `print(f"Set nprobe to {faiss_index.nprobe}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `similarity`
- **Occurrences:** 5
- **Context:** `similarity = float(np.exp(-distance))`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `similarity_pct`
- **Occurrences:** 2
- **Context:** `similarity_pct = result.get("similarity", 0) * 100`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `small`
- **Occurrences:** 1
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `str`
- **Occurrences:** 3
- **Context:** `print(f"Error generating query embedding: {str(e)}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `summary`
- **Occurrences:** 6
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## T

### `text`
- **Occurrences:** 2
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `title`
- **Occurrences:** 2
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `tolist`
- **Occurrences:** 1
- **Context:** `return np.load(mapping_path).tolist()`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `top_k`
- **Occurrences:** 5
- **Context:** `top_k=5,`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `traceback`
- **Occurrences:** 4
- **Context:** `import traceback`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `tracking_db_path`
- **Occurrences:** 6
- **Context:** `def get_article_details(tracking_db_path, article_ids):`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `try`
- **Occurrences:** 3
- **Context:** `try:`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `type`
- **Occurrences:** 3
- **Context:** `type=int,`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## U

### `URL`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Using`
- **Occurrences:** 4
- **Context:** `print(f"Using IVF index with nprobe = {faiss_index.nprobe}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `index_type = "unknown"`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `using`
- **Occurrences:** 4
- **Context:** `print(f"Using IVF index with nprobe = {faiss_index.nprobe}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `utils.load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## V

### `ValueError`
- **Occurrences:** 2
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `Vector`
- **Occurrences:** 1
- **Context:** `print(f"   Vector distance: {result['distance']:.4f}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `valueerror`
- **Occurrences:** 2
- **Context:** `raise ValueError("OpenAI API key is required")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `variables`
- **Occurrences:** 1
- **Context:** `help="OpenAI API Key (overrides environment variables)",`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `vector`
- **Occurrences:** 1
- **Context:** `print(f"   Vector distance: {result['distance']:.4f}")`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `via`
- **Occurrences:** 1
- **Context:** `print("Error: No OpenAI API key provided. Please provide via --api_key or set OPENAI_API_KEY in .env...`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## W

### `WHERE`
- **Occurrences:** 1
- **Context:** `WHERE id IN ({placeholders})`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `where`
- **Occurrences:** 1
- **Context:** `WHERE id IN ({placeholders})`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [embedding_search_test.py docs](./embedding_search_test_docs.md)

