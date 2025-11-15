# rag_agent_cohere.py - Keywords

**File:** `rag_tutorials/rag_agent_cohere/rag_agent_cohere.py`

**Total Keywords:** 403


## A

### `AIMessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `API`
- **Occurrences:** 7
- **Context:** `st.header("API Credentials")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Add`
- **Occurrences:** 1
- **Context:** `sleep(2)  # Add delay between requests`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Agent`
- **Occurrences:** 5
- **Context:** `"""State schema for the agent."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `AgentState`
- **Occurrences:** 1
- **Context:** `class AgentState(TypedDict):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `All`
- **Occurrences:** 2
- **Context:** `if st.button('Clear All Data'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Answer`
- **Occurrences:** 19
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Ask`
- **Occurrences:** 1
- **Context:** `if query := st.chat_input("Ask a question about the document:"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `about`
- **Occurrences:** 1
- **Context:** `if query := st.chat_input("Ask a question about the document:"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `sleep(2)  # Add delay between requests`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `add_documents`
- **Occurrences:** 1
- **Context:** `vector_store.add_documents(texts)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `again`
- **Occurrences:** 2
- **Context:** `st.error('Failed to process file. Please try again.')`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `agent`
- **Occurrences:** 5
- **Context:** `"""State schema for the agent."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `agent_error`
- **Occurrences:** 1
- **Context:** `except Exception as agent_error:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `agent_input`
- **Occurrences:** 2
- **Context:** `agent_input = {`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `agentstate`
- **Occurrences:** 1
- **Context:** `class AgentState(TypedDict):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `aimessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `all`
- **Occurrences:** 2
- **Context:** `if st.button('Clear All Data'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `already`
- **Occurrences:** 1
- **Context:** `if "already exists" not in str(e).lower():`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `answer`
- **Occurrences:** 19
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `answers`
- **Occurrences:** 1
- **Context:** `# Summarize long answers`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `api`
- **Occurrences:** 7
- **Context:** `st.header("API Credentials")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `api_credentials`
- **Occurrences:** 1
- **Context:** `with st.form("api_credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `api_key`
- **Occurrences:** 2
- **Context:** `client = QdrantClient(url=qdrant_url, api_key=qdrant_key, timeout=60)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `api_keys_submitted`
- **Occurrences:** 4
- **Context:** `if 'api_keys_submitted' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `append`
- **Occurrences:** 3
- **Context:** `formatted_sources.append(formatted_source)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `as_retriever`
- **Occurrences:** 1
- **Context:** `retriever = vectorstore.as_retriever(`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `ask`
- **Occurrences:** 1
- **Context:** `if query := st.chat_input("Ask a question about the document:"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `asking`
- **Occurrences:** 1
- **Context:** `st.info("Please try asking your question again.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `assistant`
- **Occurrences:** 2
- **Context:** `with st.chat_message("assistant"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `aws`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## B

### `BaseLanguageModel`
- **Occurrences:** 2
- **Context:** `from langchain_core.language_models import BaseLanguageModel`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `based`
- **Occurrences:** 1
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `baselanguagemodel`
- **Occurrences:** 2
- **Context:** `from langchain_core.language_models import BaseLanguageModel`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `between`
- **Occurrences:** 1
- **Context:** `sleep(2)  # Add delay between requests`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `is_last_step: bool`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `button`
- **Occurrences:** 3
- **Context:** `if st.button("Reset Credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## C

### `COSINE`
- **Occurrences:** 1
- **Context:** `distance=Distance.COSINE))`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Chat`
- **Occurrences:** 2
- **Context:** `retrieval_qa_prompt = hub.pull("langchain-ai/retrieval-qa-chat")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `ChatCohere`
- **Occurrences:** 2
- **Context:** `from langchain_cohere import CohereEmbeddings, ChatCohere`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Choose`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Clear`
- **Occurrences:** 3
- **Context:** `st.session_state.clear()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Cohere`
- **Occurrences:** 2
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `CohereEmbeddings`
- **Occurrences:** 2
- **Context:** `from langchain_cohere import CohereEmbeddings, ChatCohere`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Create`
- **Occurrences:** 2
- **Context:** `"""Create and populate vector store with documents."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Created`
- **Occurrences:** 1
- **Context:** `st.success(f"Created new collection: {COLLECTION_NAME}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Credentials`
- **Occurrences:** 6
- **Context:** `st.header("API Credentials")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `central`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chains`
- **Occurrences:** 2
- **Context:** `from langchain.chains.combine_documents import create_stuff_documents_chain`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chat`
- **Occurrences:** 2
- **Context:** `retrieval_qa_prompt = hub.pull("langchain-ai/retrieval-qa-chat")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chat_history`
- **Occurrences:** 7
- **Context:** `if 'chat_history' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chat_input`
- **Occurrences:** 1
- **Context:** `if query := st.chat_input("Ask a question about the document:"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chat_message`
- **Occurrences:** 3
- **Context:** `with st.chat_message(message["role"]):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chat_model`
- **Occurrences:** 7
- **Context:** `chat_model = ChatCohere(model="command-r7b-12-2024",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chatcohere`
- **Occurrences:** 2
- **Context:** `from langchain_cohere import CohereEmbeddings, ChatCohere`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `choose`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chunk_overlap`
- **Occurrences:** 1
- **Context:** `text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `chunk_size`
- **Occurrences:** 1
- **Context:** `text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `class`
- **Occurrences:** 2
- **Context:** `class AgentState(TypedDict):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `clear`
- **Occurrences:** 3
- **Context:** `st.session_state.clear()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cleared`
- **Occurrences:** 1
- **Context:** `st.success("All data cleared successfully!")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `clearing`
- **Occurrences:** 1
- **Context:** `st.error(f"Error clearing data: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `client`
- **Occurrences:** 9
- **Context:** `client = QdrantClient(url=qdrant_url, api_key=qdrant_key, timeout=60)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cloud`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cohere`
- **Occurrences:** 2
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cohere_api_key`
- **Occurrences:** 5
- **Context:** `st.session_state.cohere_api_key = cohere_key`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cohere_key`
- **Occurrences:** 2
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cohere_rag`
- **Occurrences:** 1
- **Context:** `COLLECTION_NAME = "cohere_rag"`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cohereembeddings`
- **Occurrences:** 2
- **Context:** `from langchain_cohere import CohereEmbeddings, ChatCohere`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `col`
- **Occurrences:** 2
- **Context:** `collection_names = [col.name for col in collections]`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `col1`
- **Occurrences:** 2
- **Context:** `col1, col2 = st.columns(2)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `col2`
- **Occurrences:** 2
- **Context:** `col1, col2 = st.columns(2)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `collection`
- **Occurrences:** 1
- **Context:** `st.success(f"Created new collection: {COLLECTION_NAME}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `collection_name`
- **Occurrences:** 10
- **Context:** `COLLECTION_NAME = "cohere_rag"`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `collection_names`
- **Occurrences:** 3
- **Context:** `collection_names = [col.name for col in collections]`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `collections`
- **Occurrences:** 3
- **Context:** `collections = client.get_collections().collections`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `columns`
- **Occurrences:** 1
- **Context:** `col1, col2 = st.columns(2)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `combine_docs_chain`
- **Occurrences:** 2
- **Context:** `combine_docs_chain = create_stuff_documents_chain(chat_model, retrieval_qa_prompt)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `combine_documents`
- **Occurrences:** 1
- **Context:** `from langchain.chains.combine_documents import create_stuff_documents_chain`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `command`
- **Occurrences:** 1
- **Context:** `chat_model = ChatCohere(model="command-r7b-12-2024",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `comprehensive`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `config`
- **Occurrences:** 3
- **Context:** `config = {"recursion_limit": 100}`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `st.error(f"Qdrant connection failed: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `content`
- **Occurrences:** 8
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `continue`
- **Occurrences:** 1
- **Context:** `st.info("Please enter your API credentials in the sidebar to continue.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `cosine`
- **Occurrences:** 1
- **Context:** `distance=Distance.COSINE))`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `create`
- **Occurrences:** 2
- **Context:** `"""Create and populate vector store with documents."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## D

### `Data`
- **Occurrences:** 3
- **Context:** `if st.button('Clear All Data'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Define`
- **Occurrences:** 1
- **Context:** `# Define the state schema using TypedDict`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Distance`
- **Occurrences:** 3
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Documents`
- **Occurrences:** 6
- **Context:** `documents = loader.load()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `DuckDuckGoSearchRun`
- **Occurrences:** 3
- **Context:** `from langchain_community.tools import DuckDuckGoSearchRun`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `data`
- **Occurrences:** 3
- **Context:** `if st.button('Clear All Data'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `debug`
- **Occurrences:** 1
- **Context:** `debug=False)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `def`
- **Occurrences:** 10
- **Context:** `def init_session_state():`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `define`
- **Occurrences:** 1
- **Context:** `# Define the state schema using TypedDict`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `delay`
- **Occurrences:** 2
- **Context:** `sleep(2)  # Add delay between requests`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `delete_collection`
- **Occurrences:** 2
- **Context:** `client.delete_collection(COLLECTION_NAME)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `detailed`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `if isinstance(response, dict) and "messages" in response:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `distance`
- **Occurrences:** 3
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `divider`
- **Occurrences:** 1
- **Context:** `st.divider()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `document`
- **Occurrences:** 3
- **Context:** `st.error(f"Error processing document: {e}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `document_loaders`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import PyPDFLoader`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `documents`
- **Occurrences:** 6
- **Context:** `documents = loader.load()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `duckduckgosearchrun`
- **Occurrences:** 3
- **Context:** `from langchain_community.tools import DuckDuckGoSearchRun`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## E

### `Enter`
- **Occurrences:** 3
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Error`
- **Occurrences:** 14
- **Context:** `st.error(f"Qdrant connection failed: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Exception`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `embed`
- **Occurrences:** 1
- **Context:** `embedding = CohereEmbeddings(model="embed-english-v3.0",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `embedding`
- **Occurrences:** 3
- **Context:** `embedding = CohereEmbeddings(model="embed-english-v3.0",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `return "I encountered an error. Please try rephrasing your question.", []`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `english`
- **Occurrences:** 1
- **Context:** `embedding = CohereEmbeddings(model="embed-english-v3.0",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `enter`
- **Occurrences:** 3
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `enumerate`
- **Occurrences:** 1
- **Context:** `for i, source in enumerate(sources, 1):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `error`
- **Occurrences:** 14
- **Context:** `st.error(f"Qdrant connection failed: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `example`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `except`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `exception`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `exists`
- **Occurrences:** 1
- **Context:** `if "already exists" not in str(e).lower():`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `expander`
- **Occurrences:** 1
- **Context:** `with st.expander("Sources"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## F

### `Failed`
- **Occurrences:** 3
- **Context:** `st.error(f"Qdrant connection failed: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `File`
- **Occurrences:** 6
- **Context:** `def process_document(file):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `failed`
- **Occurrences:** 3
- **Context:** `st.error(f"Qdrant connection failed: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `fallback`
- **Occurrences:** 1
- **Context:** `"""Process a query using RAG with fallback to web search."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `fallback_agent`
- **Occurrences:** 2
- **Context:** `fallback_agent = create_fallback_agent(chat_model)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `fallback_response`
- **Occurrences:** 2
- **Context:** `fallback_response = chat_model.invoke(f"Please provide a general answer to: {query}").content`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `file`
- **Occurrences:** 6
- **Context:** `def process_document(file):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `file_uploader`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `first`
- **Occurrences:** 1
- **Context:** `st.error("Please upload a document first.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `following`
- **Occurrences:** 1
- **Context:** `summary_prompt = f"Summarize the following answer in 2-3 sentences: {answer}"`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `form`
- **Occurrences:** 1
- **Context:** `with st.form("api_credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `form_submit_button`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Submit Credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `"""Post-process the answer and format sources."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `formatted_source`
- **Occurrences:** 2
- **Context:** `formatted_source = f"{i}. {source.page_content[:200]}..."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `formatted_sources`
- **Occurrences:** 3
- **Context:** `formatted_sources = []`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `formatting`
- **Occurrences:** 1
- **Context:** `"""Web search with result formatting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `st.info("No relevant documents found. Searching web...")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## G

### `General`
- **Occurrences:** 3
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `gather`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `general`
- **Occurrences:** 3
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `get`
- **Occurrences:** 2
- **Context:** `if not st.session_state.get("qdrant_api_key"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `get_collections`
- **Occurrences:** 2
- **Context:** `client.get_collections()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `get_relevant_documents`
- **Occurrences:** 1
- **Context:** `relevant_docs = retriever.get_relevant_documents(query)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `getvalue`
- **Occurrences:** 1
- **Context:** `tmp_file.write(file.getvalue())`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## H

### `History`
- **Occurrences:** 1
- **Context:** `if st.button('Clear Chat History'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `HumanMessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `hasattr`
- **Occurrences:** 1
- **Context:** `answer = last_message.content if hasattr(last_message, 'content') else str(last_message)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `header`
- **Occurrences:** 1
- **Context:** `st.header("API Credentials")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `help`
- **Occurrences:** 2
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `history`
- **Occurrences:** 1
- **Context:** `if st.button('Clear Chat History'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `https`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `hub`
- **Occurrences:** 2
- **Context:** `from langchain import hub`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `humanmessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## I

### `Image`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `image`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `images`
- **Occurrences:** 1
- **Context:** `with st.spinner('Processing file... This may take a while for images.'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `info`
- **Occurrences:** 3
- **Context:** `st.info("Please enter your API credentials in the sidebar to continue.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `information`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `init_qdrant`
- **Occurrences:** 2
- **Context:** `def init_qdrant() -> QdrantClient:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `init_session_state`
- **Occurrences:** 2
- **Context:** `def init_session_state():`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `response = retrieval_chain.invoke({"input": query})`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `instance`
- **Occurrences:** 1
- **Context:** `help="Enter your Qdrant instance URL")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `invoke`
- **Occurrences:** 4
- **Context:** `response = retrieval_chain.invoke({"input": query})`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `is_last_step`
- **Occurrences:** 2
- **Context:** `is_last_step: bool`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `isinstance`
- **Occurrences:** 1
- **Context:** `if isinstance(response, dict) and "messages" in response:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## J

### `jpeg`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `jpg`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## K

### `Key`
- **Occurrences:** 4
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `key`
- **Occurrences:** 4
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `knowledge`
- **Occurrences:** 1
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## L

### `LangGraph`
- **Occurrences:** 2
- **Context:** `from langgraph.prebuilt import create_react_agent`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `List`
- **Occurrences:** 3
- **Context:** `from typing import TypedDict, List`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Longer`
- **Occurrences:** 1
- **Context:** `sleep(5)  # Longer delay on rate limit`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain`
- **Occurrences:** 5
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain.chains`
- **Occurrences:** 2
- **Context:** `from langchain.chains.combine_documents import create_stuff_documents_chain`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain.chains.combine_documents`
- **Occurrences:** 1
- **Context:** `from langchain.chains.combine_documents import create_stuff_documents_chain`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain.text_splitter`
- **Occurrences:** 1
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_cohere`
- **Occurrences:** 1
- **Context:** `from langchain_cohere import CohereEmbeddings, ChatCohere`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_community`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_community.document_loaders`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import PyPDFLoader`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_community.tools`
- **Occurrences:** 1
- **Context:** `from langchain_community.tools import DuckDuckGoSearchRun`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_core`
- **Occurrences:** 2
- **Context:** `from langchain_core.language_models import BaseLanguageModel`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_core.language_models`
- **Occurrences:** 1
- **Context:** `from langchain_core.language_models import BaseLanguageModel`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_core.messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langchain_qdrant`
- **Occurrences:** 1
- **Context:** `from langchain_qdrant import QdrantVectorStore`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langgraph`
- **Occurrences:** 2
- **Context:** `from langgraph.prebuilt import create_react_agent`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `langgraph.prebuilt`
- **Occurrences:** 1
- **Context:** `from langgraph.prebuilt import create_react_agent`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `language_models`
- **Occurrences:** 1
- **Context:** `from langchain_core.language_models import BaseLanguageModel`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `last_message`
- **Occurrences:** 4
- **Context:** `last_message = response["messages"][-1]`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `latest`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `if len(answer) > 500:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `limit`
- **Occurrences:** 1
- **Context:** `sleep(5)  # Longer delay on rate limit`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `limiting`
- **Occurrences:** 1
- **Context:** `"""Run search with rate limiting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `list`
- **Occurrences:** 3
- **Context:** `from typing import TypedDict, List`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `documents = loader.load()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `loader`
- **Occurrences:** 2
- **Context:** `loader = PyPDFLoader(tmp_path)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `long`
- **Occurrences:** 1
- **Context:** `# Summarize long answers`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `longer`
- **Occurrences:** 1
- **Context:** `sleep(5)  # Longer delay on rate limit`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `if "already exists" not in str(e).lower():`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## M

### `Make`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Minimum`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `make`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `markdown`
- **Occurrences:** 4
- **Context:** `st.markdown(message["content"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `max`
- **Occurrences:** 1
- **Context:** `@retry(wait=wait_exponential(multiplier=1, min=4, max=10),`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `max_tokens`
- **Occurrences:** 1
- **Context:** `max_tokens=512,`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `may`
- **Occurrences:** 1
- **Context:** `with st.spinner('Processing file... This may take a while for images.'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `message`
- **Occurrences:** 3
- **Context:** `for message in st.session_state.chat_history:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `messages`
- **Occurrences:** 5
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `min`
- **Occurrences:** 1
- **Context:** `@retry(wait=wait_exponential(multiplier=1, min=4, max=10),`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `minimum`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `model`
- **Occurrences:** 3
- **Context:** `embedding = CohereEmbeddings(model="embed-english-v3.0",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `multiplier`
- **Occurrences:** 1
- **Context:** `@retry(wait=wait_exponential(multiplier=1, min=4, max=10),`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## N

### `NamedTemporaryFile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `name`
- **Occurrences:** 2
- **Context:** `tmp_path = tmp_file.name`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `namedtemporaryfile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `new`
- **Occurrences:** 1
- **Context:** `st.success(f"Created new collection: {COLLECTION_NAME}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `nfull`
- **Occurrences:** 1
- **Context:** `answer = f"{summary}\n\nFull Answer: {answer}"`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `not`
- **Occurrences:** 13
- **Context:** `if 'api_keys_submitted' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `num_results`
- **Occurrences:** 1
- **Context:** `search = DuckDuckGoSearchRun(num_results=5)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## P

### `PDF`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Please`
- **Occurrences:** 7
- **Context:** `st.info("Please enter your API credentials in the sidebar to continue.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Post`
- **Occurrences:** 1
- **Context:** `"""Post-process the answer and format sources."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Process`
- **Occurrences:** 3
- **Context:** `"""Process a query using RAG with fallback to web search."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Processing`
- **Occurrences:** 2
- **Context:** `st.error(f"Error processing document: {e}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Providing`
- **Occurrences:** 1
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `PyPDFLoader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `page_content`
- **Occurrences:** 2
- **Context:** `formatted_source = f"{i}. {source.page_content[:200]}..."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `password`
- **Occurrences:** 2
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `pdf`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `placeholder`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `please`
- **Occurrences:** 7
- **Context:** `st.info("Please enter your API credentials in the sidebar to continue.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `populate`
- **Occurrences:** 1
- **Context:** `"""Create and populate vector store with documents."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `post`
- **Occurrences:** 1
- **Context:** `"""Post-process the answer and format sources."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `post_process`
- **Occurrences:** 1
- **Context:** `def post_process(answer, sources):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `prebuilt`
- **Occurrences:** 1
- **Context:** `from langgraph.prebuilt import create_react_agent`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `process`
- **Occurrences:** 3
- **Context:** `"""Process a query using RAG with fallback to web search."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `process_document`
- **Occurrences:** 2
- **Context:** `def process_document(file):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `process_query`
- **Occurrences:** 2
- **Context:** `def process_query(vectorstore, query) -> tuple[str, list]:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `processed`
- **Occurrences:** 1
- **Context:** `st.success('File uploaded and processed successfully!')`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `processed_file`
- **Occurrences:** 2
- **Context:** `if uploaded_file is not None and 'processed_file' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `processing`
- **Occurrences:** 2
- **Context:** `st.error(f"Error processing document: {e}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `provide`
- **Occurrences:** 2
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `provided`
- **Occurrences:** 2
- **Context:** `raise ValueError("Qdrant API key not provided")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `providing`
- **Occurrences:** 1
- **Context:** `return f"Search failed: {str(e)}. Providing answer based on general knowledge."`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `pull`
- **Occurrences:** 1
- **Context:** `retrieval_qa_prompt = hub.pull("langchain-ai/retrieval-qa-chat")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `pypdfloader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## Q

### `Qdrant`
- **Occurrences:** 10
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `QdrantClient`
- **Occurrences:** 4
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `QdrantVectorStore`
- **Occurrences:** 2
- **Context:** `from langchain_qdrant import QdrantVectorStore`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrant`
- **Occurrences:** 10
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrant_api_key`
- **Occurrences:** 5
- **Context:** `if 'qdrant_api_key' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrant_client`
- **Occurrences:** 2
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrant_client.models`
- **Occurrences:** 1
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrant_key`
- **Occurrences:** 3
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrant_url`
- **Occurrences:** 8
- **Context:** `if 'qdrant_url' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrantclient`
- **Occurrences:** 4
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `qdrantvectorstore`
- **Occurrences:** 2
- **Context:** `from langchain_qdrant import QdrantVectorStore`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `query`
- **Occurrences:** 15
- **Context:** `def run(self, query: str) -> str:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `question`
- **Occurrences:** 4
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## R

### `RAG`
- **Occurrences:** 2
- **Context:** `"""Process a query using RAG with fallback to web search."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `RateLimitedDuckDuckGo`
- **Occurrences:** 1
- **Context:** `class RateLimitedDuckDuckGo(DuckDuckGoSearchRun):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Ratelimit`
- **Occurrences:** 1
- **Context:** `if "Ratelimit" in str(e):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `RecursiveCharacterTextSplitter`
- **Occurrences:** 2
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Researching`
- **Occurrences:** 1
- **Context:** `with st.spinner('Researching...'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Reset`
- **Occurrences:** 1
- **Context:** `if st.button("Reset Credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Result`
- **Occurrences:** 2
- **Context:** `"""Web search with result formatting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Run`
- **Occurrences:** 5
- **Context:** `def run(self, query: str) -> str:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `r7b`
- **Occurrences:** 1
- **Context:** `chat_model = ChatCohere(model="command-r7b-12-2024",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `rag`
- **Occurrences:** 2
- **Context:** `"""Process a query using RAG with fallback to web search."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `raise`
- **Occurrences:** 4
- **Context:** `raise ValueError("Qdrant API key not provided")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `rate`
- **Occurrences:** 2
- **Context:** `"""Run search with rate limiting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `ratelimit`
- **Occurrences:** 1
- **Context:** `if "Ratelimit" in str(e):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `ratelimitedduckduckgo`
- **Occurrences:** 1
- **Context:** `class RateLimitedDuckDuckGo(DuckDuckGoSearchRun):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `recursion_limit`
- **Occurrences:** 1
- **Context:** `config = {"recursion_limit": 100}`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `recursivecharactertextsplitter`
- **Occurrences:** 2
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `relevant`
- **Occurrences:** 1
- **Context:** `st.info("No relevant documents found. Searching web...")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `relevant_docs`
- **Occurrences:** 3
- **Context:** `relevant_docs = retriever.get_relevant_documents(query)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `rephrasing`
- **Occurrences:** 1
- **Context:** `return "I encountered an error. Please try rephrasing your question.", []`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `requests`
- **Occurrences:** 1
- **Context:** `sleep(2)  # Add delay between requests`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `rerun`
- **Occurrences:** 4
- **Context:** `st.rerun()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `research`
- **Occurrences:** 2
- **Context:** `"""Create a LangGraph agent for web research."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `researching`
- **Occurrences:** 1
- **Context:** `with st.spinner('Researching...'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `reset`
- **Occurrences:** 1
- **Context:** `if st.button("Reset Credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `response`
- **Occurrences:** 8
- **Context:** `response = retrieval_chain.invoke({"input": query})`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `result`
- **Occurrences:** 2
- **Context:** `"""Web search with result formatting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `results`
- **Occurrences:** 2
- **Context:** `results = search.run(query)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `retrieval`
- **Occurrences:** 1
- **Context:** `retrieval_qa_prompt = hub.pull("langchain-ai/retrieval-qa-chat")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `retrieval_chain`
- **Occurrences:** 2
- **Context:** `retrieval_chain = create_retrieval_chain(retriever, combine_docs_chain)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `retrieval_qa_prompt`
- **Occurrences:** 2
- **Context:** `retrieval_qa_prompt = hub.pull("langchain-ai/retrieval-qa-chat")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `retriever`
- **Occurrences:** 3
- **Context:** `retriever = vectorstore.as_retriever(`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `retry`
- **Occurrences:** 2
- **Context:** `from tenacity import retry, wait_exponential, stop_after_attempt`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `role`
- **Occurrences:** 3
- **Context:** `with st.chat_message(message["role"]):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `run`
- **Occurrences:** 5
- **Context:** `def run(self, query: str) -> str:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## S

### `Search`
- **Occurrences:** 8
- **Context:** `"""Run search with rate limiting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Searching`
- **Occurrences:** 1
- **Context:** `st.info("No relevant documents found. Searching web...")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Sources`
- **Occurrences:** 8
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `State`
- **Occurrences:** 2
- **Context:** `# Define the state schema using TypedDict`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Storing`
- **Occurrences:** 1
- **Context:** `with st.spinner('Storing documents in Qdrant...'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Submit`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Submit Credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `Summarize`
- **Occurrences:** 2
- **Context:** `# Summarize long answers`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `SystemMessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `schema`
- **Occurrences:** 2
- **Context:** `# Define the state schema using TypedDict`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `score_threshold`
- **Occurrences:** 1
- **Context:** `"score_threshold": 0.7`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `search`
- **Occurrences:** 8
- **Context:** `"""Run search with rate limiting."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `search_kwargs`
- **Occurrences:** 1
- **Context:** `search_kwargs={`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `search_type`
- **Occurrences:** 1
- **Context:** `search_type="similarity_score_threshold",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `searching`
- **Occurrences:** 1
- **Context:** `st.info("No relevant documents found. Searching web...")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `self`
- **Occurrences:** 1
- **Context:** `def run(self, query: str) -> str:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `sentences`
- **Occurrences:** 1
- **Context:** `summary_prompt = f"Summarize the following answer in 2-3 sentences: {answer}"`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `session_state`
- **Occurrences:** 33
- **Context:** `if 'api_keys_submitted' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `sidebar`
- **Occurrences:** 3
- **Context:** `with st.sidebar:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `sidebar_api_form`
- **Occurrences:** 2
- **Context:** `def sidebar_api_form():`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `similarity_score_threshold`
- **Occurrences:** 1
- **Context:** `search_type="similarity_score_threshold",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1024,`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `sleep`
- **Occurrences:** 3
- **Context:** `from time import sleep`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `source`
- **Occurrences:** 4
- **Context:** `for i, source in enumerate(sources, 1):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `sources`
- **Occurrences:** 8
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `spinner`
- **Occurrences:** 3
- **Context:** `with st.spinner('Storing documents in Qdrant...'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `split_documents`
- **Occurrences:** 1
- **Context:** `texts = text_splitter.split_documents(documents)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `state`
- **Occurrences:** 2
- **Context:** `# Define the state schema using TypedDict`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `stop`
- **Occurrences:** 2
- **Context:** `st.stop()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `stop_after_attempt`
- **Occurrences:** 2
- **Context:** `from tenacity import retry, wait_exponential, stop_after_attempt`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `store`
- **Occurrences:** 2
- **Context:** `"""Create and populate vector store with documents."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `stored`
- **Occurrences:** 1
- **Context:** `st.success("Documents successfully stored in Qdrant!")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `storing`
- **Occurrences:** 1
- **Context:** `with st.spinner('Storing documents in Qdrant...'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `str`
- **Occurrences:** 14
- **Context:** `st.error(f"Qdrant connection failed: {str(e)}")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `streamlit`
- **Occurrences:** 1
- **Context:** `import streamlit as st`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `answer = answer.strip()`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `submit`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Submit Credentials"):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `success`
- **Occurrences:** 6
- **Context:** `st.success("API credentials verified")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `successfully`
- **Occurrences:** 3
- **Context:** `st.success("Documents successfully stored in Qdrant!")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `suffix`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `summarize`
- **Occurrences:** 2
- **Context:** `# Summarize long answers`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `summary`
- **Occurrences:** 2
- **Context:** `summary = chat_model.invoke(summary_prompt).content`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `summary_prompt`
- **Occurrences:** 2
- **Context:** `summary_prompt = f"Summarize the following answer in 2-3 sentences: {answer}"`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `super`
- **Occurrences:** 2
- **Context:** `return super().run(query)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `sure`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `systemmessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import AIMessage, HumanMessage, SystemMessage`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## T

### `This`
- **Occurrences:** 1
- **Context:** `with st.spinner('Processing file... This may take a while for images.'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `TypedDict`
- **Occurrences:** 3
- **Context:** `from typing import TypedDict, List`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `take`
- **Occurrences:** 1
- **Context:** `with st.spinner('Processing file... This may take a while for images.'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `temperature`
- **Occurrences:** 1
- **Context:** `temperature=0.1,`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `tempfile`
- **Occurrences:** 2
- **Context:** `import tempfile`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `tenacity`
- **Occurrences:** 1
- **Context:** `from tenacity import retry, wait_exponential, stop_after_attempt`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `text_input`
- **Occurrences:** 3
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `text_splitter`
- **Occurrences:** 3
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `texts`
- **Occurrences:** 6
- **Context:** `texts = text_splitter.split_documents(documents)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `with st.spinner('Processing file... This may take a while for images.'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `thoroughly`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `time`
- **Occurrences:** 1
- **Context:** `from time import sleep`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `timeout`
- **Occurrences:** 2
- **Context:** `client = QdrantClient(url=qdrant_url, api_key=qdrant_key, timeout=60)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `title`
- **Occurrences:** 1
- **Context:** `st.title("RAG Agent with Cohere ⌘R")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `tmp_file`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `tmp_path`
- **Occurrences:** 3
- **Context:** `tmp_path = tmp_file.name`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `tools`
- **Occurrences:** 4
- **Context:** `from langchain_community.tools import DuckDuckGoSearchRun`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `try`
- **Occurrences:** 13
- **Context:** `try:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `def process_query(vectorstore, query) -> tuple[str, list]:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `type`
- **Occurrences:** 3
- **Context:** `cohere_key = st.text_input("Cohere API Key", type="password")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `typeddict`
- **Occurrences:** 3
- **Context:** `from typing import TypedDict, List`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import TypedDict, List`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## U

### `URL`
- **Occurrences:** 5
- **Context:** `qdrant_url = st.text_input("Qdrant URL",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `unavailable`
- **Occurrences:** 1
- **Context:** `return f"Web search unavailable. General response: {fallback_response}", []`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `unlink`
- **Occurrences:** 1
- **Context:** `os.unlink(tmp_path)`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `upload`
- **Occurrences:** 1
- **Context:** `st.error("Please upload a document first.")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `uploaded`
- **Occurrences:** 1
- **Context:** `st.success('File uploaded and processed successfully!')`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `uploaded_file`
- **Occurrences:** 3
- **Context:** `uploaded_file = st.file_uploader("Choose a PDF or Image File", type=["pdf", "jpg", "jpeg"])`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `url`
- **Occurrences:** 5
- **Context:** `qdrant_url = st.text_input("Qdrant URL",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `user`
- **Occurrences:** 2
- **Context:** `st.session_state.chat_history.append({"role": "user", "content": query})`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `using`
- **Occurrences:** 2
- **Context:** `# Define the state schema using TypedDict`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## V

### `ValueError`
- **Occurrences:** 2
- **Context:** `raise ValueError("Qdrant API key not provided")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `VectorParams`
- **Occurrences:** 2
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `valueerror`
- **Occurrences:** 2
- **Context:** `raise ValueError("Qdrant API key not provided")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `vector`
- **Occurrences:** 2
- **Context:** `"""Create and populate vector store with documents."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `vector_store`
- **Occurrences:** 3
- **Context:** `vector_store = QdrantVectorStore(client=client,`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `vectorparams`
- **Occurrences:** 2
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `vectors_config`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1024,`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `vectorstore`
- **Occurrences:** 11
- **Context:** `if 'vectorstore' not in st.session_state:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `verbose`
- **Occurrences:** 1
- **Context:** `verbose=True,`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `verified`
- **Occurrences:** 2
- **Context:** `st.success("API credentials verified")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## W

### `Web`
- **Occurrences:** 6
- **Context:** `"""Create a LangGraph agent for web research."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `wait`
- **Occurrences:** 1
- **Context:** `@retry(wait=wait_exponential(multiplier=1, min=4, max=10),`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `wait_exponential`
- **Occurrences:** 2
- **Context:** `from tenacity import retry, wait_exponential, stop_after_attempt`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `web`
- **Occurrences:** 6
- **Context:** `"""Create a LangGraph agent for web research."""`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `web_research`
- **Occurrences:** 2
- **Context:** `def web_research(query: str) -> str:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `with st.spinner('Processing file... This may take a while for images.'):`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `words`
- **Occurrences:** 1
- **Context:** `HumanMessage(content=f"""Please thoroughly research the question: '{query}' and provide a detailed a...`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

### `write`
- **Occurrences:** 1
- **Context:** `tmp_file.write(file.getvalue())`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## X

### `xyz`
- **Occurrences:** 1
- **Context:** `placeholder="https://xyz-example.eu-central.aws.cloud.qdrant.io:6333",`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## Y

### `your`
- **Occurrences:** 5
- **Context:** `qdrant_key = st.text_input("Qdrant API Key", type="password", help="Enter your Qdrant API key")`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)


## _

### `_compressed`
- **Occurrences:** 2
- **Context:** `if f"{COLLECTION_NAME}_compressed" in collection_names:`
- **See:** [rag_agent_cohere.py docs](./rag_agent_cohere_docs.md)

