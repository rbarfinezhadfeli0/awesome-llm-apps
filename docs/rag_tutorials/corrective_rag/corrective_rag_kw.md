# corrective_rag.py - Keywords

**File:** `rag_tutorials/corrective_rag/corrective_rag.py`

**Total Keywords:** 473


## A

### `API`
- **Occurrences:** 12
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Add`
- **Occurrences:** 1
- **Context:** `# Add documents to the vectorstore`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Agent`
- **Occurrences:** 1
- **Context:** `st.title("🔄 Corrective RAG Agent")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Answer`
- **Occurrences:** 3
- **Context:** `"""Generate answer using Claude 3 model"""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Anthropic`
- **Occurrences:** 1
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `ablation`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `# Add documents to the vectorstore`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `add_conditional_edges`
- **Occurrences:** 1
- **Context:** `workflow.add_conditional_edges(`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `add_documents`
- **Occurrences:** 1
- **Context:** `vectorstore.add_documents(all_splits)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `add_edge`
- **Occurrences:** 4
- **Context:** `workflow.add_edge("retrieve", "grade_documents")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `add_node`
- **Occurrences:** 5
- **Context:** `workflow.add_node("retrieve", retrieve)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `added`
- **Occurrences:** 1
- **Context:** `progress_placeholder.success(f"Successfully added {len(web_results)} search results")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `additional`
- **Occurrences:** 1
- **Context:** `Return only the improved question with no additional text:""",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `advanced`
- **Occurrences:** 1
- **Context:** `search_depth="advanced"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `after`
- **Occurrences:** 1
- **Context:** `progress_placeholder.error(f"Search failed after retries: {str(search_error)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `agent`
- **Occurrences:** 1
- **Context:** `st.title("🔄 Corrective RAG Agent")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `if not all([st.session_state.openai_api_key, st.session_state.anthropic_api_key, st.session_state.qd...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `all_splits`
- **Occurrences:** 2
- **Context:** `all_splits = text_splitter.split_documents(docs)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `analyzing`
- **Occurrences:** 1
- **Context:** `analyzing its core semantic meaning and intent.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `answer`
- **Occurrences:** 3
- **Context:** `"""Generate answer using Claude 3 model"""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `anthropic`
- **Occurrences:** 1
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `anthropic_api_key`
- **Occurrences:** 10
- **Context:** `st.session_state.anthropic_api_key = ""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `keys: Dict[str, any]`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `api`
- **Occurrences:** 12
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `api_key`
- **Occurrences:** 6
- **Context:** `api_key=st.session_state.openai_api_key`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `app`
- **Occurrences:** 2
- **Context:** `app = workflow.compile()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `append`
- **Occurrences:** 4
- **Context:** `web_results.append(content)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `apply`
- **Occurrences:** 1
- **Context:** `nest_asyncio.apply()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `are`
- **Occurrences:** 3
- **Context:** `"""Determines whether the retrieved documents are relevant."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `arxiv`
- **Occurrences:** 1
- **Context:** `st.session_state.doc_url = "https://arxiv.org/pdf/2307.09288.pdf"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `as_retriever`
- **Occurrences:** 1
- **Context:** `retriever = vectorstore.as_retriever()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## B

### `BaseModel`
- **Occurrences:** 1
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Based`
- **Occurrences:** 2
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Build`
- **Occurrences:** 1
- **Context:** `# Build graph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `based`
- **Occurrences:** 2
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `basemodel`
- **Occurrences:** 1
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `better`
- **Occurrences:** 1
- **Context:** `"""Transform the query to produce a better question."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `better_question`
- **Occurrences:** 2
- **Context:** `better_question = chain.invoke({"question": question})`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `def load_documents(file_or_url: str, is_url: bool = True) -> list:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `build`
- **Occurrences:** 1
- **Context:** `# Build graph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## C

### `COSINE`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE),`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `ChatAnthropic`
- **Occurrences:** 4
- **Context:** `from langchain_anthropic import ChatAnthropic`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `ChatOpenAI`
- **Occurrences:** 1
- **Context:** `from langchain_openai import OpenAIEmbeddings, ChatOpenAI`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Check`
- **Occurrences:** 2
- **Context:** `print("~-check relevance-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Choose`
- **Occurrences:** 1
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Claude`
- **Occurrences:** 6
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Clean`
- **Occurrences:** 1
- **Context:** `# Clean up the temporary file`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Configuration`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Configuring`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Configuring search tool...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Content`
- **Occurrences:** 6
- **Context:** `content = (`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Context`
- **Occurrences:** 10
- **Context:** `prompt = PromptTemplate(template="""Based on the following context, please answer the question.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Corrective`
- **Occurrences:** 1
- **Context:** `st.title("🔄 Corrective RAG Agent")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Create`
- **Occurrences:** 6
- **Context:** `# Create progress placeholder`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `chain`
- **Occurrences:** 5
- **Context:** `# Create and run chain`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `chatanthropic`
- **Occurrences:** 4
- **Context:** `from langchain_anthropic import ChatAnthropic`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `chatopenai`
- **Occurrences:** 1
- **Context:** `from langchain_openai import OpenAIEmbeddings, ChatOpenAI`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `check`
- **Occurrences:** 2
- **Context:** `print("~-check relevance-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `choose`
- **Occurrences:** 1
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `chunk_overlap`
- **Occurrences:** 1
- **Context:** `chunk_size=500, chunk_overlap=100`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `chunk_size`
- **Occurrences:** 1
- **Context:** `chunk_size=500, chunk_overlap=100`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class GraphState(TypedDict):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `claude`
- **Occurrences:** 6
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `clean`
- **Occurrences:** 1
- **Context:** `# Clean up the temporary file`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `clear`
- **Occurrences:** 1
- **Context:** `- Use lenient grading to only filter clear mismatches`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `client`
- **Occurrences:** 7
- **Context:** `# Update Qdrant client initialization`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `collection`
- **Occurrences:** 1
- **Context:** `# Try to delete the collection if it exists`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `collection_name`
- **Occurrences:** 6
- **Context:** `collection_name = "rag-qdrant"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `compile`
- **Occurrences:** 1
- **Context:** `app = workflow.compile()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `# Use session state variables instead of config`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `configuration`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `configuring`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Configuring search tool...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `content`
- **Occurrences:** 6
- **Context:** `content = (`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `context`
- **Occurrences:** 10
- **Context:** `prompt = PromptTemplate(template="""Based on the following context, please answer the question.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `continue`
- **Occurrences:** 1
- **Context:** `continue`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `core`
- **Occurrences:** 1
- **Context:** `analyzing its core semantic meaning and intent.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `corrective`
- **Occurrences:** 1
- **Context:** `st.title("🔄 Corrective RAG Agent")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `cosine`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE),`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `create`
- **Occurrences:** 6
- **Context:** `# Create progress placeholder`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `create_collection`
- **Occurrences:** 1
- **Context:** `client.create_collection(`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## D

### `Define`
- **Occurrences:** 1
- **Context:** `# Define the nodes by langgraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Determines`
- **Occurrences:** 1
- **Context:** `"""Determines whether the retrieved documents are relevant."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Dict`
- **Occurrences:** 3
- **Context:** `from typing import Dict, TypedDict`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Distance`
- **Occurrences:** 3
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Document`
- **Occurrences:** 15
- **Context:** `from langchain.schema import Document`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `decide`
- **Occurrences:** 1
- **Context:** `print("~-decide to generate-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `decide_to_generate`
- **Occurrences:** 2
- **Context:** `def decide_to_generate(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `decision`
- **Occurrences:** 2
- **Context:** `print("~-decision: transform query and run web search-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `def initialize_session_state():`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `define`
- **Occurrences:** 1
- **Context:** `# Define the nodes by langgraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `delete`
- **Occurrences:** 2
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tm...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `delete_collection`
- **Occurrences:** 1
- **Context:** `client.delete_collection(collection_name)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `determines`
- **Occurrences:** 1
- **Context:** `"""Determines whether the retrieved documents are relevant."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `dict`
- **Occurrences:** 3
- **Context:** `from typing import Dict, TypedDict`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `distance`
- **Occurrences:** 3
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `doc`
- **Occurrences:** 8
- **Context:** `context = "\n\n".join(doc.page_content for doc in documents)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `doc_url`
- **Occurrences:** 4
- **Context:** `st.session_state.doc_url = "https://arxiv.org/pdf/2307.09288.pdf"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `docs`
- **Occurrences:** 5
- **Context:** `docs = None`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `document`
- **Occurrences:** 15
- **Context:** `from langchain.schema import Document`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `document_loaders`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `documents`
- **Occurrences:** 33
- **Context:** `documents = state_dict["documents"]`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## E

### `END`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Enter`
- **Occurrences:** 2
- **Context:** `url = st.text_input("Enter document URL:", value=st.session_state.doc_url)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Error`
- **Occurrences:** 12
- **Context:** `progress_placeholder.error(f"Search failed after retries: {str(search_error)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Exception`
- **Occurrences:** 6
- **Context:** `except Exception as search_error:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Execute`
- **Occurrences:** 1
- **Context:** `# Execute search with retry logic`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Executing`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Executing search query...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Extract`
- **Occurrences:** 1
- **Context:** `# Extract and format relevant information`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `either`
- **Occurrences:** 1
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif file_extension in ['.txt', '.md']:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `embedding`
- **Occurrences:** 1
- **Context:** `model="text-embedding-3-small",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `embeddings`
- **Occurrences:** 4
- **Context:** `# Update embeddings initialization`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `empty`
- **Occurrences:** 2
- **Context:** `progress_placeholder = st.empty()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `"generation": "Sorry, I encountered an error while generating the response."}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `end`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `enter`
- **Occurrences:** 2
- **Context:** `url = st.text_input("Enter document URL:", value=st.session_state.doc_url)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `error`
- **Occurrences:** 12
- **Context:** `progress_placeholder.error(f"Search failed after retries: {str(search_error)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `error_msg`
- **Occurrences:** 6
- **Context:** `error_msg = f"Web search error: {str(error)}"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `exactly`
- **Occurrences:** 1
- **Context:** `- Return exactly like this example: {{"score": "yes"}} or {{"score": "no"}}""",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `example`
- **Occurrences:** 1
- **Context:** `- Return exactly like this example: {{"score": "yes"}} or {{"score": "no"}}""",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `except`
- **Occurrences:** 6
- **Context:** `except Exception as search_error:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `exception`
- **Occurrences:** 6
- **Context:** `except Exception as search_error:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `execute`
- **Occurrences:** 1
- **Context:** `# Execute search with retry logic`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `execute_tavily_search`
- **Occurrences:** 2
- **Context:** `def execute_tavily_search(tool, query):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `executing`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Executing search query...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `exists`
- **Occurrences:** 1
- **Context:** `# Try to delete the collection if it exists`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `expander`
- **Occurrences:** 1
- **Context:** `with st.expander(f"Step '{key}':"):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `experiment`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `explanation`
- **Occurrences:** 1
- **Context:** `Do not include any other text or explanation.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `extract`
- **Occurrences:** 1
- **Context:** `# Extract and format relevant information`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## F

### `Field`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `File`
- **Occurrences:** 4
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Final`
- **Occurrences:** 2
- **Context:** `final_generation = value['keys'].get('generation', 'No final generation produced.')`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `progress_placeholder.error(f"Search failed after retries: {str(search_error)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `field`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `file`
- **Occurrences:** 4
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `file_extension`
- **Occurrences:** 4
- **Context:** `file_extension = os.path.splitext(file_or_url)[1].lower()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `file_or_url`
- **Occurrences:** 5
- **Context:** `def load_documents(file_or_url: str, is_url: bool = True) -> list:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `file_uploader`
- **Occurrences:** 1
- **Context:** `uploaded_file = st.file_uploader("Upload a document", type=['pdf', 'txt', 'md'])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `filter`
- **Occurrences:** 1
- **Context:** `- Use lenient grading to only filter clear mismatches`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `filtered_docs`
- **Occurrences:** 4
- **Context:** `filtered_docs = []`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `final`
- **Occurrences:** 2
- **Context:** `final_generation = value['keys'].get('generation', 'No final generation produced.')`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `final_generation`
- **Occurrences:** 2
- **Context:** `final_generation = value['keys'].get('generation', 'No final generation produced.')`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `following`
- **Occurrences:** 1
- **Context:** `prompt = PromptTemplate(template="""Based on the following context, please answer the question.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `# Extract and format relevant information`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `format_document`
- **Occurrences:** 2
- **Context:** `def format_document(doc: Document) -> str:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `format_state`
- **Occurrences:** 2
- **Context:** `def format_state(state: dict) -> str:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `formatted`
- **Occurrences:** 4
- **Context:** `formatted = {}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `progress_placeholder.warning("No search results found")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `from_tiktoken_encoder`
- **Occurrences:** 1
- **Context:** `text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `function`
- **Occurrences:** 1
- **Context:** `error_msg = f"Error in generate function: {str(e)}"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## G

### `Gemini`
- **Occurrences:** 1
- **Context:** `# Use Claude instead of Gemini`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Generate`
- **Occurrences:** 14
- **Context:** `def generate(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Generation`
- **Occurrences:** 7
- **Context:** `generation = rag_chain.invoke({})`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `GraphState`
- **Occurrences:** 2
- **Context:** `class GraphState(TypedDict):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `gemini`
- **Occurrences:** 1
- **Context:** `# Use Claude instead of Gemini`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `generate`
- **Occurrences:** 14
- **Context:** `def generate(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `generating`
- **Occurrences:** 1
- **Context:** `"generation": "Sorry, I encountered an error while generating the response."}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `generation`
- **Occurrences:** 7
- **Context:** `generation = rag_chain.invoke({})`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `get`
- **Occurrences:** 6
- **Context:** `f"Title: {result.get('title', 'No title')}\n"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `get_relevant_documents`
- **Occurrences:** 1
- **Context:** `documents = retriever.get_relevant_documents(question)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `getvalue`
- **Occurrences:** 1
- **Context:** `tmp_file.write(uploaded_file.getvalue())`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `grade`
- **Occurrences:** 2
- **Context:** `print("~-grade: document relevant-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `grade_documents`
- **Occurrences:** 5
- **Context:** `def grade_documents(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `grading`
- **Occurrences:** 3
- **Context:** `prompt = PromptTemplate(template="""You are grading the relevance of a retrieved document to a user ...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `graph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `graphstate`
- **Occurrences:** 2
- **Context:** `class GraphState(TypedDict):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `group`
- **Occurrences:** 1
- **Context:** `response = json_match.group()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## H

### `HumanMessage`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import HumanMessage`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `help`
- **Occurrences:** 1
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `http`
- **Occurrences:** 1
- **Context:** `st.session_state.qdrant_url = "http://localhost:6333"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `https`
- **Occurrences:** 1
- **Context:** `st.session_state.doc_url = "https://arxiv.org/pdf/2307.09288.pdf"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `hub`
- **Occurrences:** 1
- **Context:** `from langchain import hub`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `humanmessage`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import HumanMessage`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## I

### `Initialize`
- **Occurrences:** 3
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Initiating`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Initiating web search...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Input`
- **Occurrences:** 3
- **Context:** `st.subheader("Document Input")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `improved`
- **Occurrences:** 1
- **Context:** `Return only the improved question with no additional text:""",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `Do not include any other text or explanation.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `indent`
- **Occurrences:** 1
- **Context:** `st.text(pprint.pformat(format_state(value["keys"]), indent=2, width=80))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `info`
- **Occurrences:** 4
- **Context:** `progress_placeholder.info("Initiating web search...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `information`
- **Occurrences:** 1
- **Context:** `# Extract and format relevant information`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `initialization`
- **Occurrences:** 2
- **Context:** `# Update embeddings initialization`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `initialize`
- **Occurrences:** 3
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `initialize_session_state`
- **Occurrences:** 2
- **Context:** `def initialize_session_state():`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `initialized`
- **Occurrences:** 3
- **Context:** `if 'initialized' not in st.session_state:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `initiating`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Initiating web search...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `input`
- **Occurrences:** 3
- **Context:** `st.subheader("Document Input")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `input_option`
- **Occurrences:** 2
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `input_variables`
- **Occurrences:** 3
- **Context:** `Answer:""", input_variables=["context", "question"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `inputs`
- **Occurrences:** 2
- **Context:** `inputs = {`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `instead`
- **Occurrences:** 2
- **Context:** `# Use session state variables instead of config`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `intent`
- **Occurrences:** 1
- **Context:** `analyzing its core semantic meaning and intent.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `invoke`
- **Occurrences:** 4
- **Context:** `return tool.invoke({"query": query})`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `is_url`
- **Occurrences:** 4
- **Context:** `def load_documents(file_or_url: str, is_url: bool = True) -> list:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `for key, value in state.items():`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `its`
- **Occurrences:** 1
- **Context:** `analyzing its core semantic meaning and intent.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## J

### `JSON`
- **Occurrences:** 3
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `join`
- **Occurrences:** 2
- **Context:** `page_content="\n\n".join(web_results),`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `json`
- **Occurrences:** 3
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `json_match`
- **Occurrences:** 3
- **Context:** `json_match = re.search(r'\{.*\}', response)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## K

### `Key`
- **Occurrences:** 12
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `keep`
- **Occurrences:** 1
- **Context:** `# On error, keep the document to be safe`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `key`
- **Occurrences:** 12
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `keys`
- **Occurrences:** 24
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `keywords`
- **Occurrences:** 1
- **Context:** `- Check for related keywords or semantic meaning`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## L

### `lambda`
- **Occurrences:** 2
- **Context:** `{"context": lambda x: context, "question": lambda x: question}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain`
- **Occurrences:** 4
- **Context:** `from langchain import hub`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain.output_parsers`
- **Occurrences:** 1
- **Context:** `from langchain.output_parsers import PydanticOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain.schema`
- **Occurrences:** 1
- **Context:** `from langchain.schema import Document`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain.text_splitter`
- **Occurrences:** 1
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_anthropic`
- **Occurrences:** 1
- **Context:** `from langchain_anthropic import ChatAnthropic`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_community`
- **Occurrences:** 3
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_community.document_loaders`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_community.tools`
- **Occurrences:** 1
- **Context:** `from langchain_community.tools import TavilySearchResults`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_community.vectorstores`
- **Occurrences:** 1
- **Context:** `from langchain_community.vectorstores import Qdrant`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_core`
- **Occurrences:** 3
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_core.messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import HumanMessage`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_core.output_parsers`
- **Occurrences:** 1
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_core.prompts`
- **Occurrences:** 1
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langchain_openai`
- **Occurrences:** 1
- **Context:** `from langchain_openai import OpenAIEmbeddings, ChatOpenAI`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langgraph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `langgraph.graph`
- **Occurrences:** 1
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `len`
- **Occurrences:** 2
- **Context:** `"result_count": len(web_results)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `lenient`
- **Occurrences:** 1
- **Context:** `- Use lenient grading to only filter clear mismatches`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `- Return exactly like this example: {{"score": "yes"}} or {{"score": "no"}}""",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `def load_documents(file_or_url: str, is_url: bool = True) -> list:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `llm`
- **Occurrences:** 6
- **Context:** `llm = ChatAnthropic(model="claude-sonnet-4-5", api_key=st.session_state.anthropic_api_key,`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `return loader.load()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `load_documents`
- **Occurrences:** 3
- **Context:** `def load_documents(file_or_url: str, is_url: bool = True) -> list:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `loader`
- **Occurrences:** 5
- **Context:** `loader = WebBaseLoader(file_or_url)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `loading`
- **Occurrences:** 1
- **Context:** `st.error(f"Error loading document: {str(e)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `score = json.loads(response)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `localhost`
- **Occurrences:** 1
- **Context:** `st.session_state.qdrant_url = "http://localhost:6333"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `logic`
- **Occurrences:** 1
- **Context:** `# Execute search with retry logic`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `file_extension = os.path.splitext(file_or_url)[1].lower()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## M

### `max`
- **Occurrences:** 1
- **Context:** `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `max_results`
- **Occurrences:** 1
- **Context:** `max_results=3,`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `max_tokens`
- **Occurrences:** 3
- **Context:** `temperature=0, max_tokens=1000)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `meaning`
- **Occurrences:** 2
- **Context:** `- Check for related keywords or semantic meaning`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import HumanMessage`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `metadata`
- **Occurrences:** 3
- **Context:** `metadata={`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `method`
- **Occurrences:** 1
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `min`
- **Occurrences:** 1
- **Context:** `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `mismatches`
- **Occurrences:** 1
- **Context:** `- Use lenient grading to only filter clear mismatches`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `model`
- **Occurrences:** 6
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `multiplier`
- **Occurrences:** 1
- **Context:** `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## N

### `NamedTemporaryFile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tm...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `name`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tm...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `namedtemporaryfile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tm...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `nest_asyncio`
- **Occurrences:** 2
- **Context:** `import nest_asyncio`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `nodes`
- **Occurrences:** 1
- **Context:** `# Define the nodes by langgraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `not`
- **Occurrences:** 7
- **Context:** `if 'initialized' not in st.session_state:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## O

### `ONLY`
- **Occurrences:** 3
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `OpenAI`
- **Occurrences:** 1
- **Context:** `st.session_state.openai_api_key = st.text_input("OpenAI API Key", value=st.session_state.openai_api_...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `OpenAIEmbeddings`
- **Occurrences:** 2
- **Context:** `from langchain_openai import OpenAIEmbeddings, ChatOpenAI`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `object`
- **Occurrences:** 1
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `only`
- **Occurrences:** 3
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `openai`
- **Occurrences:** 1
- **Context:** `st.session_state.openai_api_key = st.text_input("OpenAI API Key", value=st.session_state.openai_api_...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `openai_api_key`
- **Occurrences:** 7
- **Context:** `st.session_state.openai_api_key = ""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `openaiembeddings`
- **Occurrences:** 2
- **Context:** `from langchain_openai import OpenAIEmbeddings, ChatOpenAI`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `optimized`
- **Occurrences:** 1
- **Context:** `template="""Generate a search-optimized version of this question by`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `org`
- **Occurrences:** 1
- **Context:** `st.session_state.doc_url = "https://arxiv.org/pdf/2307.09288.pdf"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `other`
- **Occurrences:** 1
- **Context:** `Do not include any other text or explanation.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `output`
- **Occurrences:** 2
- **Context:** `for output in app.stream(inputs):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `output_parsers`
- **Occurrences:** 2
- **Context:** `from langchain.output_parsers import PydanticOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## P

### `Please`
- **Occurrences:** 3
- **Context:** `st.warning("Please provide the required API keys and URLs")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Process`
- **Occurrences:** 1
- **Context:** `# Process results`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Processing`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Processing search results...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Prompt`
- **Occurrences:** 8
- **Context:** `prompt = PromptTemplate(template="""Based on the following context, please answer the question.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `PromptTemplate`
- **Occurrences:** 4
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `PyPDFLoader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `PydanticOutputParser`
- **Occurrences:** 1
- **Context:** `from langchain.output_parsers import PydanticOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `page_content`
- **Occurrences:** 4
- **Context:** `page_content="\n\n".join(web_results),`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `paper`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `password`
- **Occurrences:** 4
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `path`
- **Occurrences:** 2
- **Context:** `file_extension = os.path.splitext(file_or_url)[1].lower()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pdf`
- **Occurrences:** 4
- **Context:** `st.session_state.doc_url = "https://arxiv.org/pdf/2307.09288.pdf"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pformat`
- **Occurrences:** 1
- **Context:** `st.text(pprint.pformat(format_state(value["keys"]), indent=2, width=80))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `phrased`
- **Occurrences:** 1
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `placeholder`
- **Occurrences:** 1
- **Context:** `# Create progress placeholder`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `please`
- **Occurrences:** 3
- **Context:** `st.warning("Please provide the required API keys and URLs")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `possible`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pprint`
- **Occurrences:** 2
- **Context:** `import pprint`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `print`
- **Occurrences:** 13
- **Context:** `print("~-web search-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `process`
- **Occurrences:** 1
- **Context:** `# Process results`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `progress_placeholder.info("Processing search results...")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `produce`
- **Occurrences:** 1
- **Context:** `"""Transform the query to produce a better question."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `produced`
- **Occurrences:** 1
- **Context:** `final_generation = value['keys'].get('generation', 'No final generation produced.')`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `progress`
- **Occurrences:** 1
- **Context:** `# Create progress placeholder`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `progress_placeholder`
- **Occurrences:** 11
- **Context:** `progress_placeholder = st.empty()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `prompt`
- **Occurrences:** 8
- **Context:** `prompt = PromptTemplate(template="""Based on the following context, please answer the question.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `prompts`
- **Occurrences:** 1
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `prompttemplate`
- **Occurrences:** 4
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `st.warning("Please provide the required API keys and URLs")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `progress_placeholder.warning("Tavily API key not provided - skipping web search")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pydantic`
- **Occurrences:** 1
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pydanticoutputparser`
- **Occurrences:** 1
- **Context:** `from langchain.output_parsers import PydanticOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `pypdfloader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## Q

### `Qdrant`
- **Occurrences:** 6
- **Context:** `from langchain_community.vectorstores import Qdrant`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `QdrantClient`
- **Occurrences:** 3
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Question`
- **Occurrences:** 54
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `qdrant`
- **Occurrences:** 6
- **Context:** `from langchain_community.vectorstores import Qdrant`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `qdrant_api_key`
- **Occurrences:** 5
- **Context:** `st.session_state.qdrant_api_key = ""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `qdrant_client`
- **Occurrences:** 2
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `qdrant_client.models`
- **Occurrences:** 1
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `qdrant_url`
- **Occurrences:** 6
- **Context:** `st.session_state.qdrant_url = "http://localhost:6333"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `qdrantclient`
- **Occurrences:** 3
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `query`
- **Occurrences:** 9
- **Context:** `def execute_tavily_search(tool, query):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `question`
- **Occurrences:** 54
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## R

### `RAG`
- **Occurrences:** 2
- **Context:** `collection_name = "rag-qdrant"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `RecursiveCharacterTextSplitter`
- **Occurrences:** 2
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Required`
- **Occurrences:** 2
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Rules`
- **Occurrences:** 1
- **Context:** `Rules:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `radio`
- **Occurrences:** 1
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `rag`
- **Occurrences:** 2
- **Context:** `collection_name = "rag-qdrant"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `rag_chain`
- **Occurrences:** 2
- **Context:** `rag_chain = (`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `raise`
- **Occurrences:** 1
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `recursivecharactertextsplitter`
- **Occurrences:** 2
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `related`
- **Occurrences:** 1
- **Context:** `- Check for related keywords or semantic meaning`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `relevance`
- **Occurrences:** 2
- **Context:** `print("~-check relevance-~")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `relevant`
- **Occurrences:** 4
- **Context:** `# Extract and format relevant information`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `requests_per_second`
- **Occurrences:** 1
- **Context:** `loader.requests_per_second = 1`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `required`
- **Occurrences:** 2
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `research`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `response`
- **Occurrences:** 5
- **Context:** `"generation": "Sorry, I encountered an error while generating the response."}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `result`
- **Occurrences:** 3
- **Context:** `for result in search_results:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `result_count`
- **Occurrences:** 1
- **Context:** `"result_count": len(web_results)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `results`
- **Occurrences:** 6
- **Context:** `progress_placeholder.warning("No search results found")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `retries`
- **Occurrences:** 1
- **Context:** `progress_placeholder.error(f"Search failed after retries: {str(search_error)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `retrieve`
- **Occurrences:** 6
- **Context:** `def retrieve(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `retrieved`
- **Occurrences:** 2
- **Context:** `"""Determines whether the retrieved documents are relevant."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `retriever`
- **Occurrences:** 4
- **Context:** `retriever = None`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `retry`
- **Occurrences:** 3
- **Context:** `from tenacity import retry, stop_after_attempt, wait_exponential`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `rules`
- **Occurrences:** 1
- **Context:** `Rules:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `run`
- **Occurrences:** 2
- **Context:** `# Create and run chain`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `run_web_search`
- **Occurrences:** 2
- **Context:** `return {"keys": {"documents": filtered_docs, "question": question, "run_web_search": search}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## S

### `Search`
- **Occurrences:** 21
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Setup`
- **Occurrences:** 1
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Sorry`
- **Occurrences:** 1
- **Context:** `"generation": "Sorry, I encountered an error while generating the response."}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Source`
- **Occurrences:** 3
- **Context:** `"source": "tavily_search",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `StateGraph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Step`
- **Occurrences:** 1
- **Context:** `with st.expander(f"Step '{key}':"):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `StrOutputParser`
- **Occurrences:** 4
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Successfully`
- **Occurrences:** 1
- **Context:** `progress_placeholder.success(f"Successfully added {len(web_results)} search results")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `safe`
- **Occurrences:** 1
- **Context:** `# On error, keep the document to be safe`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `schema`
- **Occurrences:** 1
- **Context:** `from langchain.schema import Document`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `score`
- **Occurrences:** 6
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `search`
- **Occurrences:** 21
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `search_depth`
- **Occurrences:** 1
- **Context:** `search_depth="advanced"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `search_error`
- **Occurrences:** 2
- **Context:** `except Exception as search_error:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `search_results`
- **Occurrences:** 3
- **Context:** `search_results = execute_tavily_search(tool, question)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `semantic`
- **Occurrences:** 2
- **Context:** `- Check for related keywords or semantic meaning`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `session`
- **Occurrences:** 2
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `session_state`
- **Occurrences:** 38
- **Context:** `if 'initialized' not in st.session_state:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `set_entry_point`
- **Occurrences:** 1
- **Context:** `workflow.set_entry_point("retrieve")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `setup`
- **Occurrences:** 1
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `setup_sidebar`
- **Occurrences:** 2
- **Context:** `def setup_sidebar():`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `sidebar`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE),`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `skipping`
- **Occurrences:** 1
- **Context:** `progress_placeholder.warning("Tavily API key not provided - skipping web search")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `small`
- **Occurrences:** 1
- **Context:** `model="text-embedding-3-small",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `sonnet`
- **Occurrences:** 3
- **Context:** `llm = ChatAnthropic(model="claude-sonnet-4-5", api_key=st.session_state.anthropic_api_key,`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `sorry`
- **Occurrences:** 1
- **Context:** `"generation": "Sorry, I encountered an error while generating the response."}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `source`
- **Occurrences:** 3
- **Context:** `"source": "tavily_search",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `split_documents`
- **Occurrences:** 1
- **Context:** `all_splits = text_splitter.split_documents(docs)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `splitext`
- **Occurrences:** 2
- **Context:** `file_extension = os.path.splitext(file_or_url)[1].lower()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `state`
- **Occurrences:** 16
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `state_dict`
- **Occurrences:** 16
- **Context:** `state_dict = state["keys"]`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `stategraph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `step`
- **Occurrences:** 1
- **Context:** `with st.expander(f"Step '{key}':"):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `stop`
- **Occurrences:** 2
- **Context:** `st.stop()`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `stop_after_attempt`
- **Occurrences:** 2
- **Context:** `from tenacity import retry, stop_after_attempt, wait_exponential`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `store`
- **Occurrences:** 1
- **Context:** `# Create a temporary file to store the upload`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `str`
- **Occurrences:** 9
- **Context:** `progress_placeholder.error(f"Search failed after retries: {str(search_error)}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `stream`
- **Occurrences:** 1
- **Context:** `for output in app.stream(inputs):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `streamlit`
- **Occurrences:** 1
- **Context:** `import streamlit as st`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `stroutputparser`
- **Occurrences:** 4
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `studies`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `subheader`
- **Occurrences:** 3
- **Context:** `st.subheader("API Configuration")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `progress_placeholder.success(f"Successfully added {len(web_results)} search results")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `successfully`
- **Occurrences:** 1
- **Context:** `progress_placeholder.success(f"Successfully added {len(web_results)} search results")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `suffix`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tm...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## T

### `Tavily`
- **Occurrences:** 5
- **Context:** `st.session_state.tavily_api_key = st.text_input("Tavily API Key", value=st.session_state.tavily_api_...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `TavilySearchResults`
- **Occurrences:** 2
- **Context:** `from langchain_community.tools import TavilySearchResults`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `TextLoader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Title`
- **Occurrences:** 7
- **Context:** `f"Title: {result.get('title', 'No title')}\n"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Transform`
- **Occurrences:** 3
- **Context:** `"""Transform the query to produce a better question."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Try`
- **Occurrences:** 7
- **Context:** `try:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `TypedDict`
- **Occurrences:** 2
- **Context:** `from typing import Dict, TypedDict`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tavily`
- **Occurrences:** 5
- **Context:** `st.session_state.tavily_api_key = st.text_input("Tavily API Key", value=st.session_state.tavily_api_...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tavily_api_key`
- **Occurrences:** 7
- **Context:** `st.session_state.tavily_api_key = ""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tavily_search`
- **Occurrences:** 1
- **Context:** `"source": "tavily_search",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tavilysearchresults`
- **Occurrences:** 2
- **Context:** `from langchain_community.tools import TavilySearchResults`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `temperature`
- **Occurrences:** 3
- **Context:** `temperature=0, max_tokens=1000)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tempfile`
- **Occurrences:** 2
- **Context:** `import tempfile`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `template`
- **Occurrences:** 4
- **Context:** `prompt = PromptTemplate(template="""Based on the following context, please answer the question.`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `temporary`
- **Occurrences:** 2
- **Context:** `# Create a temporary file to store the upload`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tenacity`
- **Occurrences:** 1
- **Context:** `from tenacity import retry, stop_after_attempt, wait_exponential`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `text`
- **Occurrences:** 5
- **Context:** `model="text-embedding-3-small",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `text_input`
- **Occurrences:** 8
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `text_splitter`
- **Occurrences:** 3
- **Context:** `from langchain.text_splitter import RecursiveCharacterTextSplitter`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `textloader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `this`
- **Occurrences:** 3
- **Context:** `- Return exactly like this example: {{"score": "yes"}} or {{"score": "no"}}""",`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `title`
- **Occurrences:** 7
- **Context:** `f"Title: {result.get('title', 'No title')}\n"`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tmp_file`
- **Occurrences:** 4
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tm...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tool`
- **Occurrences:** 6
- **Context:** `def execute_tavily_search(tool, query):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `tools`
- **Occurrences:** 1
- **Context:** `from langchain_community.tools import TavilySearchResults`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `transform`
- **Occurrences:** 3
- **Context:** `"""Transform the query to produce a better question."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `transform_query`
- **Occurrences:** 7
- **Context:** `def transform_query(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `try`
- **Occurrences:** 7
- **Context:** `try:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `txt`
- **Occurrences:** 2
- **Context:** `elif file_extension in ['.txt', '.md']:`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `type`
- **Occurrences:** 6
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `typeddict`
- **Occurrences:** 2
- **Context:** `from typing import Dict, TypedDict`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Dict, TypedDict`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## U

### `URL`
- **Occurrences:** 10
- **Context:** `st.session_state.qdrant_url = st.text_input("Qdrant URL", value=st.session_state.qdrant_url)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `URLs`
- **Occurrences:** 3
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Unknown`
- **Occurrences:** 1
- **Context:** `Source: {doc.metadata.get('source', 'Unknown')}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Unsupported`
- **Occurrences:** 1
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Update`
- **Occurrences:** 2
- **Context:** `# Update embeddings initialization`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Upload`
- **Occurrences:** 3
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `Use`
- **Occurrences:** 3
- **Context:** `# Use session state variables instead of config`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `User`
- **Occurrences:** 2
- **Context:** `prompt = PromptTemplate(template="""You are grading the relevance of a retrieved document to a user ...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `Source: {doc.metadata.get('source', 'Unknown')}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `unlink`
- **Occurrences:** 1
- **Context:** `os.unlink(tmp_file.name)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `unsupported`
- **Occurrences:** 1
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `# Update embeddings initialization`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `upload`
- **Occurrences:** 3
- **Context:** `input_option = st.radio("Choose input method:", ["URL", "File Upload"])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `uploaded_file`
- **Occurrences:** 4
- **Context:** `uploaded_file = st.file_uploader("Upload a document", type=['pdf', 'txt', 'md'])`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `url`
- **Occurrences:** 10
- **Context:** `st.session_state.qdrant_url = st.text_input("Qdrant URL", value=st.session_state.qdrant_url)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `urls`
- **Occurrences:** 3
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `use`
- **Occurrences:** 3
- **Context:** `# Use session state variables instead of config`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `user`
- **Occurrences:** 2
- **Context:** `prompt = PromptTemplate(template="""You are grading the relevance of a retrieved document to a user ...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `user_question`
- **Occurrences:** 3
- **Context:** `user_question = st.text_input("Please enter your question:")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `using`
- **Occurrences:** 2
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## V

### `Validate`
- **Occurrences:** 1
- **Context:** `# Validate Tavily API key`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `ValueError`
- **Occurrences:** 1
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `VectorParams`
- **Occurrences:** 2
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `validate`
- **Occurrences:** 1
- **Context:** `# Validate Tavily API key`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `value`
- **Occurrences:** 13
- **Context:** `st.session_state.anthropic_api_key = st.text_input("Anthropic API Key", value=st.session_state.anthr...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `valueerror`
- **Occurrences:** 1
- **Context:** `raise ValueError(f"Unsupported file type: {file_extension}")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `variables`
- **Occurrences:** 2
- **Context:** `"""Initialize session state variables for API keys and URLs."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `vectorparams`
- **Occurrences:** 2
- **Context:** `from qdrant_client.models import Distance, VectorParams`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `vectors_config`
- **Occurrences:** 1
- **Context:** `vectors_config=VectorParams(size=1536, distance=Distance.COSINE),`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `vectorstore`
- **Occurrences:** 5
- **Context:** `# Create vectorstore`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `vectorstores`
- **Occurrences:** 1
- **Context:** `from langchain_community.vectorstores import Qdrant`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `version`
- **Occurrences:** 1
- **Context:** `template="""Generate a search-optimized version of this question by`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## W

### `Web`
- **Occurrences:** 6
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `WebBaseLoader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `What`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `wait`
- **Occurrences:** 1
- **Context:** `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `wait_exponential`
- **Occurrences:** 2
- **Context:** `from tenacity import retry, stop_after_attempt, wait_exponential`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `warning`
- **Occurrences:** 3
- **Context:** `st.warning("Please provide the required API keys and URLs")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `web`
- **Occurrences:** 6
- **Context:** `"""Web search based on the re-phrased question using Tavily API."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `web_document`
- **Occurrences:** 2
- **Context:** `web_document = Document(`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `web_results`
- **Occurrences:** 5
- **Context:** `web_results = []`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `web_search`
- **Occurrences:** 5
- **Context:** `def web_search(state):`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `webbaseloader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `what`
- **Occurrences:** 1
- **Context:** `st.text("A possible query: What are the experiment results and ablation studies in this research pap...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `whether`
- **Occurrences:** 1
- **Context:** `"""Determines whether the retrieved documents are relevant."""`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `"generation": "Sorry, I encountered an error while generating the response."}}`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `width`
- **Occurrences:** 1
- **Context:** `st.text(pprint.pformat(format_state(value["keys"]), indent=2, width=80))`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `workflow`
- **Occurrences:** 13
- **Context:** `workflow = StateGraph(GraphState)`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `write`
- **Occurrences:** 2
- **Context:** `tmp_file.write(uploaded_file.getvalue())`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)


## Y

### `Yes`
- **Occurrences:** 5
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `You`
- **Occurrences:** 1
- **Context:** `prompt = PromptTemplate(template="""You are grading the relevance of a retrieved document to a user ...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `yaml`
- **Occurrences:** 1
- **Context:** `import yaml`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `yes`
- **Occurrences:** 5
- **Context:** `Return ONLY a JSON object with a "score" field that is either "yes" or "no".`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `you`
- **Occurrences:** 1
- **Context:** `prompt = PromptTemplate(template="""You are grading the relevance of a retrieved document to a user ...`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

### `your`
- **Occurrences:** 1
- **Context:** `user_question = st.text_input("Please enter your question:")`
- **See:** [corrective_rag.py docs](./corrective_rag_docs.md)

