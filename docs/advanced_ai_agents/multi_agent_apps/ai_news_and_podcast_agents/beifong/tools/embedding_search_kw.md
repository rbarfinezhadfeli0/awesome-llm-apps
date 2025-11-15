# embedding_search.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/embedding_search.py`

**Total Keywords:** 196


## A

### `API`
- **Occurrences:** 1
- **Context:** `return None, "OpenAI API key not found"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Agent`
- **Occurrences:** 6
- **Context:** `from agno.agent import Agent`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Agno`
- **Occurrences:** 2
- **Context:** `from agno.agent import Agent`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `agent`
- **Occurrences:** 6
- **Context:** `from agno.agent import Agent`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `agno`
- **Occurrences:** 2
- **Context:** `from agno.agent import Agent`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `agno.agent`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `api`
- **Occurrences:** 1
- **Context:** `return None, "OpenAI API key not found"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `api_key`
- **Occurrences:** 4
- **Context:** `api_key = load_api_key("OPENAI_API_KEY")`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `results_with_metrics.append((idx, distance, similarity, article_id))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `are`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `article_id`
- **Occurrences:** 5
- **Context:** `article_id = id_map[idx]`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `article_ids`
- **Occurrences:** 4
- **Context:** `def get_article_details(tracking_db_path, article_ids):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `articles`
- **Occurrences:** 2
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `astype`
- **Occurrences:** 1
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `return "Embedding search not available: index files not found. Continuing with other search methods....`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## C

### `Continuing`
- **Occurrences:** 6
- **Context:** `return "Embedding search not available: index files not found. Continuing with other search methods....`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `categories`
- **Occurrences:** 1
- **Context:** `"categories": ["semantic"],`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `check_query`
- **Occurrences:** 2
- **Context:** `check_query = """`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `client`
- **Occurrences:** 2
- **Context:** `client = OpenAI(api_key=api_key)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path, get_faiss_db_path, get_sources_db_path`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `from db.connection import execute_query`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `content`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `continuing`
- **Occurrences:** 6
- **Context:** `return "Embedding search not available: index files not found. Continuing with other search methods....`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `crawled`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `crawled_articles`
- **Occurrences:** 1
- **Context:** `FROM crawled_articles`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## D

### `data`
- **Occurrences:** 1
- **Context:** `return response.data[0].embedding, None`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `databse`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_tracking_db_path, get_faiss_db_path, get_sources_db_path`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `db.connection`
- **Occurrences:** 1
- **Context:** `from db.connection import execute_query`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `def`
- **Occurrences:** 6
- **Context:** `def generate_query_embedding(query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `"description": result.get("summary", result.get("content", "")),`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `distance`
- **Occurrences:** 4
- **Context:** `distance = float(distances[0][i])`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `distances`
- **Occurrences:** 2
- **Context:** `distances, indices = faiss_index.search(query_vector, top_k)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `dumps`
- **Occurrences:** 1
- **Context:** `return f"Found {len(formatted_results)}, results: {json.dumps(formatted_results, indent=2)}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## E

### `Embedding`
- **Occurrences:** 4
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Error`
- **Occurrences:** 11
- **Context:** `return None, f"Error loading FAISS index: {str(e)}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Exception`
- **Occurrences:** 5
- **Context:** `except Exception as e:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `embedding`
- **Occurrences:** 4
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `embedding_model`
- **Occurrences:** 2
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `embedding_search`
- **Occurrences:** 1
- **Context:** `def embedding_search(agent: Agent, prompt: str) -> str:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `embeddings`
- **Occurrences:** 2
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `enumerate`
- **Occurrences:** 2
- **Context:** `for i, idx in enumerate(indices[0]):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `error`
- **Occurrences:** 11
- **Context:** `return None, f"Error loading FAISS index: {str(e)}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `except`
- **Occurrences:** 5
- **Context:** `except Exception as e:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `exception`
- **Occurrences:** 5
- **Context:** `except Exception as e:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `execute_query`
- **Occurrences:** 4
- **Context:** `from db.connection import execute_query`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `exists`
- **Occurrences:** 4
- **Context:** `if not os.path.exists(index_path):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `exp`
- **Occurrences:** 1
- **Context:** `similarity = float(np.exp(-distance)) if distance > 0 else 0`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## F

### `FAISS`
- **Occurrences:** 4
- **Context:** `import faiss`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Found`
- **Occurrences:** 6
- **Context:** `return None, "OpenAI API key not found"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `faiss`
- **Occurrences:** 4
- **Context:** `import faiss`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `faiss_index`
- **Occurrences:** 2
- **Context:** `faiss_index, error = load_faiss_index(index_path)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `feed_id`
- **Occurrences:** 1
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `feeds`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `fetch`
- **Occurrences:** 3
- **Context:** `return execute_query(tracking_db_path, query, article_ids, fetch=True)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `files`
- **Occurrences:** 1
- **Context:** `return "Embedding search not available: index files not found. Continuing with other search methods....`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `find`
- **Occurrences:** 2
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `float`
- **Occurrences:** 2
- **Context:** `distance = float(distances[0][i])`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `float32`
- **Occurrences:** 1
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `formatted_result`
- **Occurrences:** 2
- **Context:** `formatted_result = {`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `formatted_results`
- **Occurrences:** 4
- **Context:** `formatted_results = []`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `found`
- **Occurrences:** 6
- **Context:** `return None, "OpenAI API key not found"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## G

### `generate_query_embedding`
- **Occurrences:** 2
- **Context:** `def generate_query_embedding(query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `get`
- **Occurrences:** 10
- **Context:** `source_ids = [result.get("source_id") for result in results if result.get("source_id")]`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `get_article_details`
- **Occurrences:** 2
- **Context:** `def get_article_details(tracking_db_path, article_ids):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `get_faiss_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path, get_faiss_db_path, get_sources_db_path`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `get_source_names`
- **Occurrences:** 2
- **Context:** `def get_source_names(source_ids):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `get_sources_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path, get_faiss_db_path, get_sources_db_path`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `get_tracking_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_tracking_db_path, get_faiss_db_path, get_sources_db_path`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## H

### `high`
- **Occurrences:** 2
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## I

### `Input`
- **Occurrences:** 2
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `id_map`
- **Occurrences:** 3
- **Context:** `id_map, error = load_id_mapping(mapping_path)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `idx`
- **Occurrences:** 5
- **Context:** `for i, idx in enumerate(indices[0]):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `indent`
- **Occurrences:** 1
- **Context:** `return f"Found {len(formatted_results)}, results: {json.dumps(formatted_results, indent=2)}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `index`
- **Occurrences:** 3
- **Context:** `return None, f"FAISS index not found at {index_path}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `index_path`
- **Occurrences:** 7
- **Context:** `def load_faiss_index(index_path):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `indices`
- **Occurrences:** 2
- **Context:** `distances, indices = faiss_index.search(query_vector, top_k)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `input`
- **Occurrences:** 2
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `instance`
- **Occurrences:** 1
- **Context:** `agent: The Agno agent instance`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `int`
- **Occurrences:** 1
- **Context:** `similarity_percent = int(similarity * 100)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `internal`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `is_scrapping_required`
- **Occurrences:** 1
- **Context:** `"is_scrapping_required": False,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `item`
- **Occurrences:** 5
- **Context:** `result_article_ids = [item[3] for item in results_with_metrics]`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## J

### `join`
- **Occurrences:** 2
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `json`
- **Occurrences:** 2
- **Context:** `import json`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## K

### `key`
- **Occurrences:** 2
- **Context:** `return None, "OpenAI API key not found"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## L

### `lambda`
- **Occurrences:** 1
- **Context:** `results_with_metrics.sort(key=lambda x: x[2], reverse=True)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `len`
- **Occurrences:** 4
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `unique_ids = list(set([src_id for src_id in source_ids if src_id]))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `return np.load(mapping_path).tolist(), None`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `load_api_key`
- **Occurrences:** 2
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `load_faiss_index`
- **Occurrences:** 2
- **Context:** `def load_faiss_index(index_path):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `load_id_mapping`
- **Occurrences:** 2
- **Context:** `def load_id_mapping(mapping_path):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `loading`
- **Occurrences:** 2
- **Context:** `return None, f"Error loading FAISS index: {str(e)}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## M

### `mapping`
- **Occurrences:** 2
- **Context:** `return None, f"ID mapping not found at {mapping_path}"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `mapping_path`
- **Occurrences:** 7
- **Context:** `def load_id_mapping(mapping_path):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `matches`
- **Occurrences:** 2
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `methods`
- **Occurrences:** 6
- **Context:** `return "Embedding search not available: index files not found. Continuing with other search methods....`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `model`
- **Occurrences:** 3
- **Context:** `def generate_query_embedding(query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## N

### `name`
- **Occurrences:** 4
- **Context:** `SELECT name FROM sqlite_master`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `similarity = next((item[2] for item in results_with_metrics if item[3] == article_id), 0)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `not`
- **Occurrences:** 16
- **Context:** `if not api_key:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## O

### `OpenAI`
- **Occurrences:** 4
- **Context:** `from openai import OpenAI`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `only`
- **Occurrences:** 1
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `openai`
- **Occurrences:** 4
- **Context:** `from openai import OpenAI`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `openai_api_key`
- **Occurrences:** 1
- **Context:** `api_key = load_api_key("OPENAI_API_KEY")`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `other`
- **Occurrences:** 6
- **Context:** `return "Embedding search not available: index files not found. Continuing with other search methods....`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## P

### `Perform`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `path`
- **Occurrences:** 4
- **Context:** `if not os.path.exists(index_path):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `perform`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `placeholders`
- **Occurrences:** 4
- **Context:** `placeholders = ",".join(["?"] * len(article_ids))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `preselected`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `print`
- **Occurrences:** 1
- **Context:** `print("Embedding Search Input:", prompt)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `print_exc`
- **Occurrences:** 1
- **Context:** `traceback.print_exc()`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `prompt`
- **Occurrences:** 4
- **Context:** `def embedding_search(agent: Agent, prompt: str) -> str:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `published_date`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## Q

### `quality`
- **Occurrences:** 2
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `query`
- **Occurrences:** 6
- **Context:** `query = f"""`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `query_embedding`
- **Occurrences:** 3
- **Context:** `query_embedding, error = generate_query_embedding(prompt)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `query_text`
- **Occurrences:** 2
- **Context:** `def generate_query_embedding(query_text, model=EMBEDDING_MODEL):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `query_vector`
- **Occurrences:** 2
- **Context:** `query_vector = np.array([query_embedding]).astype(np.float32)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## R

### `Relevance`
- **Occurrences:** 1
- **Context:** `"title": f"{result.get('title', 'Untitled')} (Relevance: {similarity_percent}%)",`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `read_index`
- **Occurrences:** 1
- **Context:** `return faiss.read_index(index_path), None`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `related`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `relevance`
- **Occurrences:** 1
- **Context:** `"title": f"{result.get('title', 'Untitled')} (Relevance: {similarity_percent}%)",`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `representations`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `response`
- **Occurrences:** 2
- **Context:** `response = client.embeddings.create(input=query_text, model=model)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `result`
- **Occurrences:** 11
- **Context:** `source_ids = [result.get("source_id") for result in results if result.get("source_id")]`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `result_article_ids`
- **Occurrences:** 3
- **Context:** `result_article_ids = [item[3] for item in results_with_metrics]`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `results`
- **Occurrences:** 8
- **Context:** `results = execute_query(sources_db_path, query, unique_ids, fetch=True)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `results_with_metrics`
- **Occurrences:** 5
- **Context:** `results_with_metrics = []`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `reverse`
- **Occurrences:** 1
- **Context:** `results_with_metrics.sort(key=lambda x: x[2], reverse=True)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `row`
- **Occurrences:** 3
- **Context:** `return {str(row["id"]): row["name"] for row in results} if results else {}`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `rss`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## S

### `SELECT`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Search`
- **Occurrences:** 17
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `Semantic`
- **Occurrences:** 7
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `score`
- **Occurrences:** 1
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `search`
- **Occurrences:** 17
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `select`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `semantic`
- **Occurrences:** 7
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `semantically`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `unique_ids = list(set([src_id for src_id in source_ids if src_id]))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `similar`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `similarity`
- **Occurrences:** 8
- **Context:** `filtering for only high-quality matches (similarity score ≥ 85%).`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `similarity_percent`
- **Occurrences:** 2
- **Context:** `similarity_percent = int(similarity * 100)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `similarity_threshold`
- **Occurrences:** 2
- **Context:** `similarity_threshold = 0.85`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `small`
- **Occurrences:** 1
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `sort`
- **Occurrences:** 1
- **Context:** `results_with_metrics.sort(key=lambda x: x[2], reverse=True)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `source_id`
- **Occurrences:** 9
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `source_ids`
- **Occurrences:** 5
- **Context:** `def get_source_names(source_ids):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `source_name`
- **Occurrences:** 3
- **Context:** `source_name = source_names.get(source_id, source_id)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `source_names`
- **Occurrences:** 2
- **Context:** `source_names = get_source_names(source_ids)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `sources`
- **Occurrences:** 2
- **Context:** `WHERE type='table' AND name='sources'`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `sources_db_path`
- **Occurrences:** 3
- **Context:** `sources_db_path = get_sources_db_path()`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `sqlite_master`
- **Occurrences:** 1
- **Context:** `SELECT name FROM sqlite_master`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `src_id`
- **Occurrences:** 3
- **Context:** `unique_ids = list(set([src_id for src_id in source_ids if src_id]))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `str`
- **Occurrences:** 8
- **Context:** `return None, str(e)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `summary`
- **Occurrences:** 2
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## T

### `This`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `table`
- **Occurrences:** 1
- **Context:** `WHERE type='table' AND name='sources'`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `table_exists`
- **Occurrences:** 2
- **Context:** `table_exists = execute_query(sources_db_path, check_query, fetch=True)`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `text`
- **Occurrences:** 1
- **Context:** `EMBEDDING_MODEL = "text-embedding-3-small"`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `threshold`
- **Occurrences:** 1
- **Context:** `return "No high-quality semantic matches found (threshold: 85%). Continuing with other search method...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `title`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `tolist`
- **Occurrences:** 1
- **Context:** `return np.load(mapping_path).tolist(), None`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `top_k`
- **Occurrences:** 2
- **Context:** `top_k = 20`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `traceback`
- **Occurrences:** 2
- **Context:** `import traceback`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `tracking_db_path`
- **Occurrences:** 4
- **Context:** `def get_article_details(tracking_db_path, article_ids):`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `try`
- **Occurrences:** 5
- **Context:** `try:`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `type`
- **Occurrences:** 1
- **Context:** `WHERE type='table' AND name='sources'`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## U

### `Untitled`
- **Occurrences:** 1
- **Context:** `"title": f"{result.get('title', 'Untitled')} (Relevance: {similarity_percent}%)",`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `unavailable`
- **Occurrences:** 3
- **Context:** `return f"Semantic search unavailable: {error}. Continuing with other search methods."`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `unique_ids`
- **Occurrences:** 4
- **Context:** `unique_ids = list(set([src_id for src_id in source_ids if src_id]))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `source_id = str(result.get("source_id", "unknown"))`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `untitled`
- **Occurrences:** 1
- **Context:** `"title": f"{result.get('title', 'Untitled')} (Relevance: {similarity_percent}%)",`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `SELECT id, title, url, published_date, summary, source_id, feed_id, content`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `user`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `uses`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `utils.load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## V

### `vector`
- **Occurrences:** 1
- **Context:** `This search uses vector representations to find semantically similar content,`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)


## W

### `WHERE`
- **Occurrences:** 3
- **Context:** `WHERE id IN ({placeholders})`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `where`
- **Occurrences:** 3
- **Context:** `WHERE id IN ({placeholders})`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

### `which`
- **Occurrences:** 1
- **Context:** `Perform a semantic search using embeddings to find articles related to the query on internal article...`
- **See:** [embedding_search.py docs](./embedding_search_docs.md)

