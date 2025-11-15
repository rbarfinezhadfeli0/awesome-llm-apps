# main.py - Keywords

**File:** `rag_tutorials/hybrid_search_rag/main.py`

**Total Keywords:** 354


## A

### `API`
- **Occurrences:** 9
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `All`
- **Occurrences:** 2
- **Context:** `if not all([openai_key, anthropic_key, cohere_key, db_url]):`
- **See:** [main.py docs](./main_docs.md)

### `Answer`
- **Occurrences:** 3
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `Anthropic`
- **Occurrences:** 5
- **Context:** `import anthropic`
- **See:** [main.py docs](./main_docs.md)

### `App`
- **Occurrences:** 1
- **Context:** `st.title("👀 RAG App with Hybrid Search")`
- **See:** [main.py docs](./main_docs.md)

### `Args`
- **Occurrences:** 3
- **Context:** `Args:`
- **See:** [main.py docs](./main_docs.md)

### `Ask`
- **Occurrences:** 2
- **Context:** `st.success("Documents are ready! You can now ask questions about them.")`
- **See:** [main.py docs](./main_docs.md)

### `Assistant`
- **Occurrences:** 6
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `about`
- **Occurrences:** 3
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `accept_multiple_files`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `according`
- **Occurrences:** 1
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `accurate`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `again`
- **Occurrences:** 1
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `all`
- **Occurrences:** 2
- **Context:** `if not all([openai_key, anthropic_key, cohere_key, db_url]):`
- **See:** [main.py docs](./main_docs.md)

### `answer`
- **Occurrences:** 3
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `answers`
- **Occurrences:** 1
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `ant`
- **Occurrences:** 1
- **Context:** `anthropic_key = st.text_input("Anthropic API Key", value=st.session_state.get('anthropic_key', ''), ...`
- **See:** [main.py docs](./main_docs.md)

### `anthropic`
- **Occurrences:** 5
- **Context:** `import anthropic`
- **See:** [main.py docs](./main_docs.md)

### `anthropic_api_key`
- **Occurrences:** 3
- **Context:** `os.environ["ANTHROPIC_API_KEY"] = anthropic_key`
- **See:** [main.py docs](./main_docs.md)

### `anthropic_key`
- **Occurrences:** 11
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `api`
- **Occurrences:** 9
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `api_key`
- **Occurrences:** 2
- **Context:** `reranker=Reranker("cohere", api_key=cohere_key, lang="en")`
- **See:** [main.py docs](./main_docs.md)

### `apologize`
- **Occurrences:** 1
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `app`
- **Occurrences:** 1
- **Context:** `st.title("👀 RAG App with Hybrid Search")`
- **See:** [main.py docs](./main_docs.md)

### `append`
- **Occurrences:** 1
- **Context:** `st.session_state.chat_history.append((user_input, full_response))`
- **See:** [main.py docs](./main_docs.md)

### `are`
- **Occurrences:** 6
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `args`
- **Occurrences:** 3
- **Context:** `Args:`
- **See:** [main.py docs](./main_docs.md)

### `ask`
- **Occurrences:** 2
- **Context:** `st.success("Documents are ready! You can now ask questions about them.")`
- **See:** [main.py docs](./main_docs.md)

### `assistant`
- **Occurrences:** 6
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `attempts`
- **Occurrences:** 1
- **Context:** `If the configuration is present, it attempts to insert the document located`
- **See:** [main.py docs](./main_docs.md)


## B

### `back`
- **Occurrences:** 1
- **Context:** `logger.info("No relevant documents found. Falling back to Claude.")`
- **See:** [main.py docs](./main_docs.md)

### `based`
- **Occurrences:** 1
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `basicconfig`
- **Occurrences:** 1
- **Context:** `logging.basicConfig(level=logging.INFO)`
- **See:** [main.py docs](./main_docs.md)

### `below`
- **Occurrences:** 1
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `bool`
- **Occurrences:** 2
- **Context:** `def process_document(file_path: str) -> bool:`
- **See:** [main.py docs](./main_docs.md)

### `but`
- **Occurrences:** 1
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `button`
- **Occurrences:** 1
- **Context:** `if st.button("Save Configuration"):`
- **See:** [main.py docs](./main_docs.md)


## C

### `Claude`
- **Occurrences:** 3
- **Context:** `llm="claude-3-opus-20240229",`
- **See:** [main.py docs](./main_docs.md)

### `Cohere`
- **Occurrences:** 4
- **Context:** `cohere_key (str): The API key for Cohere services.`
- **See:** [main.py docs](./main_docs.md)

### `Conducts`
- **Occurrences:** 1
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `Configuration`
- **Occurrences:** 12
- **Context:** `RAGLiteConfig: A configuration object initialized with the specified parameters.`
- **See:** [main.py docs](./main_docs.md)

### `can`
- **Occurrences:** 1
- **Context:** `st.success("Documents are ready! You can now ask questions about them.")`
- **See:** [main.py docs](./main_docs.md)

### `chat_history`
- **Occurrences:** 5
- **Context:** `for state_var in ['chat_history', 'documents_loaded', 'my_config', 'user_env']:`
- **See:** [main.py docs](./main_docs.md)

### `chat_input`
- **Occurrences:** 1
- **Context:** `user_input = st.chat_input("Ask a question about the documents...")`
- **See:** [main.py docs](./main_docs.md)

### `chat_message`
- **Occurrences:** 4
- **Context:** `with st.chat_message("user"): st.write(msg[0])`
- **See:** [main.py docs](./main_docs.md)

### `checks`
- **Occurrences:** 1
- **Context:** `This function checks if a configuration is initialized in the session state.`
- **See:** [main.py docs](./main_docs.md)

### `chunk`
- **Occurrences:** 2
- **Context:** `for chunk in response_stream:`
- **See:** [main.py docs](./main_docs.md)

### `chunk_ids`
- **Occurrences:** 3
- **Context:** `chunk_ids, scores = hybrid_search(query, num_results=10, config=st.session_state.my_config)`
- **See:** [main.py docs](./main_docs.md)

### `chunk_max_size`
- **Occurrences:** 1
- **Context:** `chunk_max_size=2000,`
- **See:** [main.py docs](./main_docs.md)

### `chunks`
- **Occurrences:** 5
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `classes`
- **Occurrences:** 1
- **Context:** `warnings.filterwarnings("ignore", message=".*torch.classes.*")`
- **See:** [main.py docs](./main_docs.md)

### `claude`
- **Occurrences:** 3
- **Context:** `llm="claude-3-opus-20240229",`
- **See:** [main.py docs](./main_docs.md)

### `clear`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `client`
- **Occurrences:** 2
- **Context:** `client = anthropic.Anthropic(api_key=st.session_state.user_env["ANTHROPIC_API_KEY"])`
- **See:** [main.py docs](./main_docs.md)

### `cohere`
- **Occurrences:** 4
- **Context:** `cohere_key (str): The API key for Cohere services.`
- **See:** [main.py docs](./main_docs.md)

### `cohere_api_key`
- **Occurrences:** 1
- **Context:** `os.environ["COHERE_API_KEY"] = cohere_key`
- **See:** [main.py docs](./main_docs.md)

### `cohere_key`
- **Occurrences:** 11
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `complete`
- **Occurrences:** 1
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `concise`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `conducts`
- **Occurrences:** 1
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `config`
- **Occurrences:** 5
- **Context:** `insert_document(Path(file_path), config=st.session_state.my_config)`
- **See:** [main.py docs](./main_docs.md)

### `configuration`
- **Occurrences:** 12
- **Context:** `RAGLiteConfig: A configuration object initialized with the specified parameters.`
- **See:** [main.py docs](./main_docs.md)

### `configure`
- **Occurrences:** 1
- **Context:** `st.info("Please configure your API keys and upload documents to get started." if not st.session_stat...`
- **See:** [main.py docs](./main_docs.md)

### `configured`
- **Occurrences:** 1
- **Context:** `RAGLiteConfig object configured with the given database URL and pre-defined settings for`
- **See:** [main.py docs](./main_docs.md)

### `connecting`
- **Occurrences:** 1
- **Context:** `db_url (str): The database URL for connecting to the desired data source.`
- **See:** [main.py docs](./main_docs.md)

### `content`
- **Occurrences:** 3
- **Context:** `messages=[{"role": "user", "content": query}],`
- **See:** [main.py docs](./main_docs.md)

### `contents`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `context`
- **Occurrences:** 3
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `message = client.messages.create(`
- **See:** [main.py docs](./main_docs.md)


## D

### `Database`
- **Occurrences:** 4
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `Documents`
- **Occurrences:** 7
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `db_url (str): The database URL for connecting to the desired data source.`
- **See:** [main.py docs](./main_docs.md)

### `database`
- **Occurrences:** 4
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `db_url`
- **Occurrences:** 11
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `defined`
- **Occurrences:** 1
- **Context:** `RAGLiteConfig object configured with the given database URL and pre-defined settings for`
- **See:** [main.py docs](./main_docs.md)

### `desired`
- **Occurrences:** 1
- **Context:** `db_url (str): The database URL for connecting to the desired data source.`
- **See:** [main.py docs](./main_docs.md)

### `details`
- **Occurrences:** 1
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `dict`
- **Occurrences:** 2
- **Context:** `def perform_search(query: str) -> List[dict]:`
- **See:** [main.py docs](./main_docs.md)

### `dictionaries`
- **Occurrences:** 1
- **Context:** `List[dict]: A list of dictionaries representing the ranked chunks. Returns an`
- **See:** [main.py docs](./main_docs.md)

### `directly`
- **Occurrences:** 1
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `document`
- **Occurrences:** 6
- **Context:** `"""Processes a document by inserting it into a system with a given configuration.`
- **See:** [main.py docs](./main_docs.md)

### `documents`
- **Occurrences:** 7
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `documents_loaded`
- **Occurrences:** 4
- **Context:** `for state_var in ['chat_history', 'documents_loaded', 'my_config', 'user_env']:`
- **See:** [main.py docs](./main_docs.md)

### `don`
- **Occurrences:** 1
- **Context:** `system_prompt = """You are a helpful AI assistant. When you don't know something,`
- **See:** [main.py docs](./main_docs.md)

### `during`
- **Occurrences:** 1
- **Context:** `during the process and logs the errors.`
- **See:** [main.py docs](./main_docs.md)


## E

### `Enter`
- **Occurrences:** 1
- **Context:** `cohere_key = st.text_input("Cohere API Key", value=st.session_state.get('cohere_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `Error`
- **Occurrences:** 19
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `Exception`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [main.py docs](./main_docs.md)

### `embedder`
- **Occurrences:** 2
- **Context:** `language model, embedder, and reranker.`
- **See:** [main.py docs](./main_docs.md)

### `embedder_normalize`
- **Occurrences:** 1
- **Context:** `embedder_normalize=True,`
- **See:** [main.py docs](./main_docs.md)

### `embedder_sentence_window_size`
- **Occurrences:** 1
- **Context:** `embedder_sentence_window_size=2,`
- **See:** [main.py docs](./main_docs.md)

### `embedding`
- **Occurrences:** 1
- **Context:** `embedder="text-embedding-3-large",`
- **See:** [main.py docs](./main_docs.md)

### `empty`
- **Occurrences:** 2
- **Context:** `empty list if no results are found or if an error occurs."""`
- **See:** [main.py docs](./main_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `enter`
- **Occurrences:** 1
- **Context:** `cohere_key = st.text_input("Cohere API Key", value=st.session_state.get('cohere_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `entirely`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `enumerate`
- **Occurrences:** 1
- **Context:** `for i, msg in enumerate([m for pair in st.session_state.chat_history for m in pair]) if msg]`
- **See:** [main.py docs](./main_docs.md)

### `environ`
- **Occurrences:** 3
- **Context:** `os.environ["OPENAI_API_KEY"] = openai_key`
- **See:** [main.py docs](./main_docs.md)

### `environment`
- **Occurrences:** 1
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)

### `error`
- **Occurrences:** 19
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `errors`
- **Occurrences:** 1
- **Context:** `during the process and logs the errors.`
- **See:** [main.py docs](./main_docs.md)

### `except`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [main.py docs](./main_docs.md)

### `exception`
- **Occurrences:** 6
- **Context:** `except Exception as e:`
- **See:** [main.py docs](./main_docs.md)

### `exceptions`
- **Occurrences:** 1
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `existence`
- **Occurrences:** 1
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)


## F

### `Failed`
- **Occurrences:** 1
- **Context:** `st.error(f"Failed to process: {uploaded_file.name}")`
- **See:** [main.py docs](./main_docs.md)

### `Fallback`
- **Occurrences:** 2
- **Context:** `logger.error(f"Fallback error: {str(e)}")`
- **See:** [main.py docs](./main_docs.md)

### `Falling`
- **Occurrences:** 1
- **Context:** `logger.info("No relevant documents found. Falling back to Claude.")`
- **See:** [main.py docs](./main_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `st.error(f"Failed to process: {uploaded_file.name}")`
- **See:** [main.py docs](./main_docs.md)

### `fallback`
- **Occurrences:** 2
- **Context:** `logger.error(f"Fallback error: {str(e)}")`
- **See:** [main.py docs](./main_docs.md)

### `falling`
- **Occurrences:** 1
- **Context:** `logger.info("No relevant documents found. Falling back to Claude.")`
- **See:** [main.py docs](./main_docs.md)

### `fields`
- **Occurrences:** 1
- **Context:** `st.error("All fields are required!")`
- **See:** [main.py docs](./main_docs.md)

### `file`
- **Occurrences:** 1
- **Context:** `at the given file path using this configuration.`
- **See:** [main.py docs](./main_docs.md)

### `file_path`
- **Occurrences:** 3
- **Context:** `def process_document(file_path: str) -> bool:`
- **See:** [main.py docs](./main_docs.md)

### `file_uploader`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `filterwarnings`
- **Occurrences:** 1
- **Context:** `warnings.filterwarnings("ignore", message=".*torch.classes.*")`
- **See:** [main.py docs](./main_docs.md)

### `formatted_messages`
- **Occurrences:** 2
- **Context:** `formatted_messages = [{"role": "user" if i % 2 == 0 else "assistant", "content": msg}`
- **See:** [main.py docs](./main_docs.md)

### `found`
- **Occurrences:** 3
- **Context:** `empty list if no results are found or if an error occurs."""`
- **See:** [main.py docs](./main_docs.md)

### `friendly`
- **Occurrences:** 1
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `full_response`
- **Occurrences:** 6
- **Context:** `full_response = handle_fallback(user_input)`
- **See:** [main.py docs](./main_docs.md)

### `function`
- **Occurrences:** 3
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)


## G

### `general`
- **Occurrences:** 2
- **Context:** `is not related to any specific document, use your general knowledge to answer."""`
- **See:** [main.py docs](./main_docs.md)

### `get`
- **Occurrences:** 7
- **Context:** `if not st.session_state.get('my_config'):`
- **See:** [main.py docs](./main_docs.md)

### `getlogger`
- **Occurrences:** 1
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [main.py docs](./main_docs.md)

### `getvalue`
- **Occurrences:** 1
- **Context:** `f.write(uploaded_file.getvalue())`
- **See:** [main.py docs](./main_docs.md)

### `given`
- **Occurrences:** 3
- **Context:** `RAGLiteConfig object configured with the given database URL and pre-defined settings for`
- **See:** [main.py docs](./main_docs.md)


## H

### `Hybrid`
- **Occurrences:** 4
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `handle_fallback`
- **Occurrences:** 2
- **Context:** `def handle_fallback(query: str) -> str:`
- **See:** [main.py docs](./main_docs.md)

### `handles`
- **Occurrences:** 1
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `helpful`
- **Occurrences:** 1
- **Context:** `system_prompt = """You are a helpful AI assistant. When you don't know something,`
- **See:** [main.py docs](./main_docs.md)

### `honest`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `hybrid`
- **Occurrences:** 4
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `hybrid_search`
- **Occurrences:** 3
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)


## I

### `INFO`
- **Occurrences:** 4
- **Context:** `logging.basicConfig(level=logging.INFO)`
- **See:** [main.py docs](./main_docs.md)

### `Initializes`
- **Occurrences:** 1
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `Instead`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `ignore`
- **Occurrences:** 1
- **Context:** `warnings.filterwarnings("ignore", message=".*torch.classes.*")`
- **See:** [main.py docs](./main_docs.md)

### `indirectly`
- **Occurrences:** 1
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `info`
- **Occurrences:** 4
- **Context:** `logging.basicConfig(level=logging.INFO)`
- **See:** [main.py docs](./main_docs.md)

### `initialize_config`
- **Occurrences:** 2
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `initialized`
- **Occurrences:** 3
- **Context:** `RAGLiteConfig: A configuration object initialized with the specified parameters.`
- **See:** [main.py docs](./main_docs.md)

### `initializes`
- **Occurrences:** 1
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `insert`
- **Occurrences:** 1
- **Context:** `If the configuration is present, it attempts to insert the document located`
- **See:** [main.py docs](./main_docs.md)

### `insert_document`
- **Occurrences:** 2
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `inserting`
- **Occurrences:** 1
- **Context:** `"""Processes a document by inserting it into a system with a given configuration.`
- **See:** [main.py docs](./main_docs.md)

### `insightful`
- **Occurrences:** 1
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `instead`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `"""Processes a document by inserting it into a system with a given configuration.`
- **See:** [main.py docs](./main_docs.md)

### `issue`
- **Occurrences:** 1
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `for key, value in {'openai_key': openai_key, 'anthropic_key': anthropic_key, 'cohere_key': cohere_ke...`
- **See:** [main.py docs](./main_docs.md)

### `its`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)


## K

### `Key`
- **Occurrences:** 10
- **Context:** `openai_key (str): The API key for OpenAI services.`
- **See:** [main.py docs](./main_docs.md)

### `key`
- **Occurrences:** 10
- **Context:** `openai_key (str): The API key for OpenAI services.`
- **See:** [main.py docs](./main_docs.md)

### `keys`
- **Occurrences:** 3
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `know`
- **Occurrences:** 1
- **Context:** `system_prompt = """You are a helpful AI assistant. When you don't know something,`
- **See:** [main.py docs](./main_docs.md)

### `knowledge`
- **Occurrences:** 2
- **Context:** `is not related to any specific document, use your general knowledge to answer."""`
- **See:** [main.py docs](./main_docs.md)

### `knowledgeable`
- **Occurrences:** 1
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)


## L

### `LLM`
- **Occurrences:** 2
- **Context:** `llm="claude-3-opus-20240229",`
- **See:** [main.py docs](./main_docs.md)

### `List`
- **Occurrences:** 6
- **Context:** `from typing import List`
- **See:** [main.py docs](./main_docs.md)

### `lang`
- **Occurrences:** 1
- **Context:** `reranker=Reranker("cohere", api_key=cohere_key, lang="en")`
- **See:** [main.py docs](./main_docs.md)

### `language`
- **Occurrences:** 1
- **Context:** `language model, embedder, and reranker.`
- **See:** [main.py docs](./main_docs.md)

### `large`
- **Occurrences:** 1
- **Context:** `embedder="text-embedding-3-large",`
- **See:** [main.py docs](./main_docs.md)

### `layout`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="LLM-Powered Hybrid Search-RAG Assistant", layout="wide")`
- **See:** [main.py docs](./main_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `if not reranked_chunks or len(reranked_chunks) == 0:`
- **See:** [main.py docs](./main_docs.md)

### `level`
- **Occurrences:** 1
- **Context:** `logging.basicConfig(level=logging.INFO)`
- **See:** [main.py docs](./main_docs.md)

### `list`
- **Occurrences:** 6
- **Context:** `from typing import List`
- **See:** [main.py docs](./main_docs.md)

### `llm`
- **Occurrences:** 2
- **Context:** `llm="claude-3-opus-20240229",`
- **See:** [main.py docs](./main_docs.md)

### `located`
- **Occurrences:** 1
- **Context:** `If the configuration is present, it attempts to insert the document located`
- **See:** [main.py docs](./main_docs.md)

### `logger`
- **Occurrences:** 5
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [main.py docs](./main_docs.md)

### `logging`
- **Occurrences:** 4
- **Context:** `import logging`
- **See:** [main.py docs](./main_docs.md)

### `logs`
- **Occurrences:** 1
- **Context:** `during the process and logs the errors.`
- **See:** [main.py docs](./main_docs.md)


## M

### `MUST`
- **Occurrences:** 2
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `main`
- **Occurrences:** 2
- **Context:** `def main():`
- **See:** [main.py docs](./main_docs.md)

### `markdown`
- **Occurrences:** 2
- **Context:** `message_placeholder.markdown(full_response + "▌")`
- **See:** [main.py docs](./main_docs.md)

### `max_contexts`
- **Occurrences:** 1
- **Context:** `max_contexts=5,`
- **See:** [main.py docs](./main_docs.md)

### `max_tokens`
- **Occurrences:** 1
- **Context:** `max_tokens=1024,`
- **See:** [main.py docs](./main_docs.md)

### `memory`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `message`
- **Occurrences:** 3
- **Context:** `warnings.filterwarnings("ignore", message=".*torch.classes.*")`
- **See:** [main.py docs](./main_docs.md)

### `message_placeholder`
- **Occurrences:** 3
- **Context:** `message_placeholder = st.empty()`
- **See:** [main.py docs](./main_docs.md)

### `messages`
- **Occurrences:** 3
- **Context:** `message = client.messages.create(`
- **See:** [main.py docs](./main_docs.md)

### `method`
- **Occurrences:** 1
- **Context:** `This function performs a search using a hybrid search method, retrieves the relevant`
- **See:** [main.py docs](./main_docs.md)

### `model`
- **Occurrences:** 2
- **Context:** `language model, embedder, and reranker.`
- **See:** [main.py docs](./main_docs.md)

### `msg`
- **Occurrences:** 6
- **Context:** `for msg in st.session_state.chat_history:`
- **See:** [main.py docs](./main_docs.md)

### `must`
- **Occurrences:** 2
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `my_config`
- **Occurrences:** 11
- **Context:** `if not st.session_state.get('my_config'):`
- **See:** [main.py docs](./main_docs.md)


## N

### `NOT`
- **Occurrences:** 9
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `name`
- **Occurrences:** 4
- **Context:** `with st.spinner(f"Processing {uploaded_file.name}..."):`
- **See:** [main.py docs](./main_docs.md)

### `not`
- **Occurrences:** 9
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `st.success("Documents are ready! You can now ask questions about them.")`
- **See:** [main.py docs](./main_docs.md)

### `num_results`
- **Occurrences:** 1
- **Context:** `chunk_ids, scores = hybrid_search(query, num_results=10, config=st.session_state.my_config)`
- **See:** [main.py docs](./main_docs.md)


## O

### `OpenAI`
- **Occurrences:** 2
- **Context:** `openai_key (str): The API key for OpenAI services.`
- **See:** [main.py docs](./main_docs.md)

### `object`
- **Occurrences:** 3
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `occur`
- **Occurrences:** 1
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `occurs`
- **Occurrences:** 1
- **Context:** `empty list if no results are found or if an error occurs."""`
- **See:** [main.py docs](./main_docs.md)

### `only`
- **Occurrences:** 1
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `open`
- **Occurrences:** 1
- **Context:** `with open(temp_path, "wb") as f:`
- **See:** [main.py docs](./main_docs.md)

### `openai`
- **Occurrences:** 2
- **Context:** `openai_key (str): The API key for OpenAI services.`
- **See:** [main.py docs](./main_docs.md)

### `openai_api_key`
- **Occurrences:** 1
- **Context:** `os.environ["OPENAI_API_KEY"] = openai_key`
- **See:** [main.py docs](./main_docs.md)

### `openai_key`
- **Occurrences:** 10
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `opus`
- **Occurrences:** 1
- **Context:** `llm="claude-3-opus-20240229",`
- **See:** [main.py docs](./main_docs.md)

### `otherwise`
- **Occurrences:** 1
- **Context:** `bool: True if the document was successfully processed; False otherwise."""`
- **See:** [main.py docs](./main_docs.md)


## P

### `PDF`
- **Occurrences:** 2
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `Path`
- **Occurrences:** 4
- **Context:** `from pathlib import Path`
- **See:** [main.py docs](./main_docs.md)

### `Please`
- **Occurrences:** 3
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `Powered`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="LLM-Powered Hybrid Search-RAG Assistant", layout="wide")`
- **See:** [main.py docs](./main_docs.md)

### `Processes`
- **Occurrences:** 1
- **Context:** `"""Processes a document by inserting it into a system with a given configuration.`
- **See:** [main.py docs](./main_docs.md)

### `Processing`
- **Occurrences:** 3
- **Context:** `logger.error(f"Error processing document: {str(e)}")`
- **See:** [main.py docs](./main_docs.md)

### `Provide`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `page_title`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="LLM-Powered Hybrid Search-RAG Assistant", layout="wide")`
- **See:** [main.py docs](./main_docs.md)

### `pair`
- **Occurrences:** 2
- **Context:** `for i, msg in enumerate([m for pair in st.session_state.chat_history for m in pair]) if msg]`
- **See:** [main.py docs](./main_docs.md)

### `parameters`
- **Occurrences:** 1
- **Context:** `RAGLiteConfig: A configuration object initialized with the specified parameters.`
- **See:** [main.py docs](./main_docs.md)

### `part`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `password`
- **Occurrences:** 3
- **Context:** `openai_key = st.text_input("OpenAI API Key", value=st.session_state.get('openai_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `path`
- **Occurrences:** 4
- **Context:** `from pathlib import Path`
- **See:** [main.py docs](./main_docs.md)

### `pathlib`
- **Occurrences:** 1
- **Context:** `from pathlib import Path`
- **See:** [main.py docs](./main_docs.md)

### `pdf`
- **Occurrences:** 2
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `pdf_uploader`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `perform_search`
- **Occurrences:** 2
- **Context:** `def perform_search(query: str) -> List[dict]:`
- **See:** [main.py docs](./main_docs.md)

### `performs`
- **Occurrences:** 1
- **Context:** `This function performs a search using a hybrid search method, retrieves the relevant`
- **See:** [main.py docs](./main_docs.md)

### `placeholder`
- **Occurrences:** 4
- **Context:** `openai_key = st.text_input("OpenAI API Key", value=st.session_state.get('openai_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `please`
- **Occurrences:** 3
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `powered`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="LLM-Powered Hybrid Search-RAG Assistant", layout="wide")`
- **See:** [main.py docs](./main_docs.md)

### `pre`
- **Occurrences:** 1
- **Context:** `RAGLiteConfig object configured with the given database URL and pre-defined settings for`
- **See:** [main.py docs](./main_docs.md)

### `present`
- **Occurrences:** 1
- **Context:** `If the configuration is present, it attempts to insert the document located`
- **See:** [main.py docs](./main_docs.md)

### `process`
- **Occurrences:** 2
- **Context:** `during the process and logs the errors.`
- **See:** [main.py docs](./main_docs.md)

### `process_document`
- **Occurrences:** 2
- **Context:** `def process_document(file_path: str) -> bool:`
- **See:** [main.py docs](./main_docs.md)

### `processed`
- **Occurrences:** 3
- **Context:** `file_path (str): The path to the document to be processed.`
- **See:** [main.py docs](./main_docs.md)

### `processes`
- **Occurrences:** 1
- **Context:** `"""Processes a document by inserting it into a system with a given configuration.`
- **See:** [main.py docs](./main_docs.md)

### `processing`
- **Occurrences:** 3
- **Context:** `logger.error(f"Error processing document: {str(e)}")`
- **See:** [main.py docs](./main_docs.md)

### `prompt`
- **Occurrences:** 1
- **Context:** `response_stream = rag(prompt=user_input,`
- **See:** [main.py docs](./main_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)

### `provides`
- **Occurrences:** 1
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)


## Q

### `query`
- **Occurrences:** 10
- **Context:** `def perform_search(query: str) -> List[dict]:`
- **See:** [main.py docs](./main_docs.md)

### `question`
- **Occurrences:** 3
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `questions`
- **Occurrences:** 1
- **Context:** `st.success("Documents are ready! You can now ask questions about them.")`
- **See:** [main.py docs](./main_docs.md)


## R

### `RAG`
- **Occurrences:** 4
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `RAGLiteConfig`
- **Occurrences:** 6
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `Raises`
- **Occurrences:** 1
- **Context:** `Raises:`
- **See:** [main.py docs](./main_docs.md)

### `Reranker`
- **Occurrences:** 4
- **Context:** `from rerankers import Reranker`
- **See:** [main.py docs](./main_docs.md)

### `Returns`
- **Occurrences:** 7
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `rag`
- **Occurrences:** 4
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `rag_system_prompt`
- **Occurrences:** 2
- **Context:** `RAG_SYSTEM_PROMPT = """`
- **See:** [main.py docs](./main_docs.md)

### `raglite`
- **Occurrences:** 3
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `ragliteconfig`
- **Occurrences:** 6
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `raise`
- **Occurrences:** 2
- **Context:** `raise ValueError(f"Configuration error: {e}")`
- **See:** [main.py docs](./main_docs.md)

### `raised`
- **Occurrences:** 1
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `raises`
- **Occurrences:** 1
- **Context:** `Raises:`
- **See:** [main.py docs](./main_docs.md)

### `ranked`
- **Occurrences:** 2
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `ready`
- **Occurrences:** 1
- **Context:** `st.success("Documents are ready! You can now ask questions about them.")`
- **See:** [main.py docs](./main_docs.md)

### `reference`
- **Occurrences:** 1
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `related`
- **Occurrences:** 1
- **Context:** `is not related to any specific document, use your general knowledge to answer."""`
- **See:** [main.py docs](./main_docs.md)

### `relevant`
- **Occurrences:** 3
- **Context:** `This function performs a search using a hybrid search method, retrieves the relevant`
- **See:** [main.py docs](./main_docs.md)

### `remove`
- **Occurrences:** 1
- **Context:** `os.remove(temp_path)`
- **See:** [main.py docs](./main_docs.md)

### `representing`
- **Occurrences:** 1
- **Context:** `List[dict]: A list of dictionaries representing the ranked chunks. Returns an`
- **See:** [main.py docs](./main_docs.md)

### `request`
- **Occurrences:** 1
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `required`
- **Occurrences:** 1
- **Context:** `st.error("All fields are required!")`
- **See:** [main.py docs](./main_docs.md)

### `rerank_chunks`
- **Occurrences:** 2
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `reranked_chunks`
- **Occurrences:** 3
- **Context:** `reranked_chunks = perform_search(query=user_input)`
- **See:** [main.py docs](./main_docs.md)

### `reranker`
- **Occurrences:** 4
- **Context:** `from rerankers import Reranker`
- **See:** [main.py docs](./main_docs.md)

### `rerankers`
- **Occurrences:** 1
- **Context:** `from rerankers import Reranker`
- **See:** [main.py docs](./main_docs.md)

### `reranks`
- **Occurrences:** 1
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `responding`
- **Occurrences:** 1
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `response_stream`
- **Occurrences:** 2
- **Context:** `response_stream = rag(prompt=user_input,`
- **See:** [main.py docs](./main_docs.md)

### `responses`
- **Occurrences:** 1
- **Context:** `be honest about it. Provide clear, concise, and accurate responses. If the question`
- **See:** [main.py docs](./main_docs.md)

### `results`
- **Occurrences:** 1
- **Context:** `empty list if no results are found or if an error occurs."""`
- **See:** [main.py docs](./main_docs.md)

### `retrieve_chunks`
- **Occurrences:** 2
- **Context:** `from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, r...`
- **See:** [main.py docs](./main_docs.md)

### `retrieves`
- **Occurrences:** 1
- **Context:** `This function performs a search using a hybrid search method, retrieves the relevant`
- **See:** [main.py docs](./main_docs.md)

### `returns`
- **Occurrences:** 7
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `role`
- **Occurrences:** 2
- **Context:** `messages=[{"role": "user", "content": query}],`
- **See:** [main.py docs](./main_docs.md)


## S

### `Save`
- **Occurrences:** 1
- **Context:** `if st.button("Save Configuration"):`
- **See:** [main.py docs](./main_docs.md)

### `Search`
- **Occurrences:** 8
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `Show`
- **Occurrences:** 1
- **Context:** `st.error(f"Fallback error: {str(e)}")  # Show error in UI`
- **See:** [main.py docs](./main_docs.md)

### `Successfully`
- **Occurrences:** 3
- **Context:** `bool: True if the document was successfully processed; False otherwise."""`
- **See:** [main.py docs](./main_docs.md)

### `save`
- **Occurrences:** 1
- **Context:** `if st.button("Save Configuration"):`
- **See:** [main.py docs](./main_docs.md)

### `saved`
- **Occurrences:** 1
- **Context:** `st.success("Configuration saved successfully!")`
- **See:** [main.py docs](./main_docs.md)

### `scores`
- **Occurrences:** 1
- **Context:** `chunk_ids, scores = hybrid_search(query, num_results=10, config=st.session_state.my_config)`
- **See:** [main.py docs](./main_docs.md)

### `search`
- **Occurrences:** 8
- **Context:** `"""Conducts a hybrid search and returns a list of ranked chunks based on the query.`
- **See:** [main.py docs](./main_docs.md)

### `services`
- **Occurrences:** 3
- **Context:** `openai_key (str): The API key for OpenAI services.`
- **See:** [main.py docs](./main_docs.md)

### `session`
- **Occurrences:** 1
- **Context:** `This function checks if a configuration is initialized in the session state.`
- **See:** [main.py docs](./main_docs.md)

### `session_state`
- **Occurrences:** 23
- **Context:** `if not st.session_state.get('my_config'):`
- **See:** [main.py docs](./main_docs.md)

### `set_page_config`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="LLM-Powered Hybrid Search-RAG Assistant", layout="wide")`
- **See:** [main.py docs](./main_docs.md)

### `sets`
- **Occurrences:** 1
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)

### `setting`
- **Occurrences:** 1
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `settings`
- **Occurrences:** 1
- **Context:** `RAGLiteConfig object configured with the given database URL and pre-defined settings for`
- **See:** [main.py docs](./main_docs.md)

### `show`
- **Occurrences:** 1
- **Context:** `st.error(f"Fallback error: {str(e)}")  # Show error in UI`
- **See:** [main.py docs](./main_docs.md)

### `sidebar`
- **Occurrences:** 1
- **Context:** `with st.sidebar:`
- **See:** [main.py docs](./main_docs.md)

### `some`
- **Occurrences:** 1
- **Context:** `st.info("Please configure your API keys and upload documents to get started." if not st.session_stat...`
- **See:** [main.py docs](./main_docs.md)

### `something`
- **Occurrences:** 1
- **Context:** `system_prompt = """You are a helpful AI assistant. When you don't know something,`
- **See:** [main.py docs](./main_docs.md)

### `sonnet`
- **Occurrences:** 1
- **Context:** `model="claude-3-sonnet-20240229",`
- **See:** [main.py docs](./main_docs.md)

### `source`
- **Occurrences:** 1
- **Context:** `db_url (str): The database URL for connecting to the desired data source.`
- **See:** [main.py docs](./main_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `is not related to any specific document, use your general knowledge to answer."""`
- **See:** [main.py docs](./main_docs.md)

### `specified`
- **Occurrences:** 2
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `spinner`
- **Occurrences:** 1
- **Context:** `with st.spinner(f"Processing {uploaded_file.name}..."):`
- **See:** [main.py docs](./main_docs.md)

### `sqlite`
- **Occurrences:** 4
- **Context:** `db_url = st.text_input("Database URL", value=st.session_state.get('db_url', 'sqlite:///raglite.sqlit...`
- **See:** [main.py docs](./main_docs.md)

### `started`
- **Occurrences:** 2
- **Context:** `st.info("Please configure your API keys and upload documents to get started." if not st.session_stat...`
- **See:** [main.py docs](./main_docs.md)

### `state`
- **Occurrences:** 1
- **Context:** `This function checks if a configuration is initialized in the session state.`
- **See:** [main.py docs](./main_docs.md)

### `state_var`
- **Occurrences:** 6
- **Context:** `for state_var in ['chat_history', 'documents_loaded', 'my_config', 'user_env']:`
- **See:** [main.py docs](./main_docs.md)

### `str`
- **Occurrences:** 20
- **Context:** `def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteC...`
- **See:** [main.py docs](./main_docs.md)

### `streamlit`
- **Occurrences:** 1
- **Context:** `import streamlit as st`
- **See:** [main.py docs](./main_docs.md)

### `string`
- **Occurrences:** 1
- **Context:** `query (str): The search query string.`
- **See:** [main.py docs](./main_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `""".strip()`
- **See:** [main.py docs](./main_docs.md)

### `success`
- **Occurrences:** 6
- **Context:** `st.success("Configuration saved successfully!")`
- **See:** [main.py docs](./main_docs.md)

### `successfully`
- **Occurrences:** 3
- **Context:** `bool: True if the document was successfully processed; False otherwise."""`
- **See:** [main.py docs](./main_docs.md)

### `system`
- **Occurrences:** 2
- **Context:** `"""Processes a document by inserting it into a system with a given configuration.`
- **See:** [main.py docs](./main_docs.md)

### `system_prompt`
- **Occurrences:** 3
- **Context:** `system_prompt = """You are a helpful AI assistant. When you don't know something,`
- **See:** [main.py docs](./main_docs.md)


## T

### `This`
- **Occurrences:** 4
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)

### `temp_`
- **Occurrences:** 1
- **Context:** `temp_path = f"temp_{uploaded_file.name}"`
- **See:** [main.py docs](./main_docs.md)

### `temp_path`
- **Occurrences:** 4
- **Context:** `temp_path = f"temp_{uploaded_file.name}"`
- **See:** [main.py docs](./main_docs.md)

### `temperature`
- **Occurrences:** 1
- **Context:** `temperature=0.7`
- **See:** [main.py docs](./main_docs.md)

### `text`
- **Occurrences:** 2
- **Context:** `embedder="text-embedding-3-large",`
- **See:** [main.py docs](./main_docs.md)

### `text_input`
- **Occurrences:** 4
- **Context:** `openai_key = st.text_input("OpenAI API Key", value=st.session_state.get('openai_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `that`
- **Occurrences:** 2
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `them`
- **Occurrences:** 2
- **Context:** `chunks, and reranks them according to the query. It handles any exceptions that occur`
- **See:** [main.py docs](./main_docs.md)

### `there`
- **Occurrences:** 1
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `this`
- **Occurrences:** 4
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)

### `time`
- **Occurrences:** 1
- **Context:** `import time`
- **See:** [main.py docs](./main_docs.md)

### `title`
- **Occurrences:** 2
- **Context:** `st.title("Configuration")`
- **See:** [main.py docs](./main_docs.md)

### `torch`
- **Occurrences:** 1
- **Context:** `warnings.filterwarnings("ignore", message=".*torch.classes.*")`
- **See:** [main.py docs](./main_docs.md)

### `treat`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `try`
- **Occurrences:** 7
- **Context:** `try:`
- **See:** [main.py docs](./main_docs.md)

### `type`
- **Occurrences:** 4
- **Context:** `openai_key = st.text_input("OpenAI API Key", value=st.session_state.get('openai_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List`
- **See:** [main.py docs](./main_docs.md)


## U

### `URL`
- **Occurrences:** 4
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `Upload`
- **Occurrences:** 3
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `Using`
- **Occurrences:** 4
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `upload`
- **Occurrences:** 3
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `uploaded_file`
- **Occurrences:** 6
- **Context:** `for uploaded_file in uploaded_files:`
- **See:** [main.py docs](./main_docs.md)

### `uploaded_files`
- **Occurrences:** 3
- **Context:** `uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True, ...`
- **See:** [main.py docs](./main_docs.md)

### `url`
- **Occurrences:** 4
- **Context:** `"""Initializes and returns a RAGLiteConfig object with the specified API keys and database URL.`
- **See:** [main.py docs](./main_docs.md)

### `use`
- **Occurrences:** 1
- **Context:** `is not related to any specific document, use your general knowledge to answer."""`
- **See:** [main.py docs](./main_docs.md)

### `user`
- **Occurrences:** 5
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)

### `user_env`
- **Occurrences:** 3
- **Context:** `client = anthropic.Anthropic(api_key=st.session_state.user_env["ANTHROPIC_API_KEY"])`
- **See:** [main.py docs](./main_docs.md)

### `user_input`
- **Occurrences:** 7
- **Context:** `user_input = st.chat_input("Ask a question about the documents...")`
- **See:** [main.py docs](./main_docs.md)

### `using`
- **Occurrences:** 4
- **Context:** `Answer the user's question using only the context below.`
- **See:** [main.py docs](./main_docs.md)


## V

### `ValueError`
- **Occurrences:** 3
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `value`
- **Occurrences:** 6
- **Context:** `openai_key = st.text_input("OpenAI API Key", value=st.session_state.get('openai_key', ''), type="pas...`
- **See:** [main.py docs](./main_docs.md)

### `valueerror`
- **Occurrences:** 3
- **Context:** `ValueError: If there is an issue setting up the configuration, an error is raised with details."""`
- **See:** [main.py docs](./main_docs.md)

### `variables`
- **Occurrences:** 1
- **Context:** `This function sets the provided API keys in the environment variables and returns a`
- **See:** [main.py docs](./main_docs.md)


## W

### `When`
- **Occurrences:** 2
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `warnings`
- **Occurrences:** 2
- **Context:** `import warnings`
- **See:** [main.py docs](./main_docs.md)

### `was`
- **Occurrences:** 1
- **Context:** `bool: True if the document was successfully processed; False otherwise."""`
- **See:** [main.py docs](./main_docs.md)

### `when`
- **Occurrences:** 2
- **Context:** `When responding, you MUST NOT reference the existence of the context, directly or indirectly.`
- **See:** [main.py docs](./main_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `return "I apologize, but I encountered an error while processing your request. Please try again."`
- **See:** [main.py docs](./main_docs.md)

### `wide`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="LLM-Powered Hybrid Search-RAG Assistant", layout="wide")`
- **See:** [main.py docs](./main_docs.md)

### `working`
- **Occurrences:** 1
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)

### `write`
- **Occurrences:** 4
- **Context:** `f.write(uploaded_file.getvalue())`
- **See:** [main.py docs](./main_docs.md)


## Y

### `You`
- **Occurrences:** 6
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `you`
- **Occurrences:** 6
- **Context:** `You are a friendly and knowledgeable assistant that provides complete and insightful answers.`
- **See:** [main.py docs](./main_docs.md)

### `your`
- **Occurrences:** 4
- **Context:** `Instead, you MUST treat the context as if its contents are entirely part of your working memory.`
- **See:** [main.py docs](./main_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [main.py docs](./main_docs.md)

### `__name__`
- **Occurrences:** 2
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [main.py docs](./main_docs.md)

