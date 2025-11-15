# app.py - Keywords

**File:** `rag_tutorials/ai_blog_search/app.py`

**Total Keywords:** 436


## A

### `AGENT`
- **Occurrences:** 16
- **Context:** `## agent node`
- **See:** [app.py docs](./app_docs.md)

### `API`
- **Occurrences:** 10
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `AgentState`
- **Occurrences:** 2
- **Context:** `class AgentState(TypedDict):`
- **See:** [app.py docs](./app_docs.md)

### `Agentic`
- **Occurrences:** 1
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)

### `Annotated`
- **Occurrences:** 2
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `Args`
- **Occurrences:** 4
- **Context:** `Args:`
- **See:** [app.py docs](./app_docs.md)

### `Assess`
- **Occurrences:** 2
- **Context:** `# Assess agent decision`
- **See:** [app.py docs](./app_docs.md)

### `about`
- **Occurrences:** 4
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)

### `action`
- **Occurrences:** 1
- **Context:** `# Edges taken after the `action` node is called.`
- **See:** [app.py docs](./app_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `st.error("Failed to add documents")`
- **See:** [app.py docs](./app_docs.md)

### `add_conditional_edges`
- **Occurrences:** 2
- **Context:** `workflow.add_conditional_edges(`
- **See:** [app.py docs](./app_docs.md)

### `add_documents`
- **Occurrences:** 1
- **Context:** `db.add_documents(documents=doc_chunks, ids=uuids)`
- **See:** [app.py docs](./app_docs.md)

### `add_documents_to_qdrant`
- **Occurrences:** 2
- **Context:** `def add_documents_to_qdrant(url, db):`
- **See:** [app.py docs](./app_docs.md)

### `add_edge`
- **Occurrences:** 3
- **Context:** `workflow.add_edge(START, "agent")`
- **See:** [app.py docs](./app_docs.md)

### `add_messages`
- **Occurrences:** 2
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `add_node`
- **Occurrences:** 4
- **Context:** `workflow.add_node("agent", partial(agent, tools=tools))`
- **See:** [app.py docs](./app_docs.md)

### `added`
- **Occurrences:** 2
- **Context:** `# We return a list, because this will get added to the existing list`
- **See:** [app.py docs](./app_docs.md)

### `adding`
- **Occurrences:** 1
- **Context:** `st.error(f"Error adding documents: {str(e)}")`
- **See:** [app.py docs](./app_docs.md)

### `adversarial`
- **Occurrences:** 1
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `after`
- **Occurrences:** 2
- **Context:** `)  # Generating a response after we know the documents are relevant`
- **See:** [app.py docs](./app_docs.md)

### `agent`
- **Occurrences:** 16
- **Context:** `## agent node`
- **See:** [app.py docs](./app_docs.md)

### `agentic`
- **Occurrences:** 1
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)

### `agents`
- **Occurrences:** 1
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `agentstate`
- **Occurrences:** 2
- **Context:** `class AgentState(TypedDict):`
- **See:** [app.py docs](./app_docs.md)

### `all`
- **Occurrences:** 4
- **Context:** `st.warning("Please fill all API fields")`
- **See:** [app.py docs](./app_docs.md)

### `annotated`
- **Occurrences:** 2
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `answer`
- **Occurrences:** 1
- **Context:** `Generate answer`
- **See:** [app.py docs](./app_docs.md)

### `api`
- **Occurrences:** 10
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `api_key`
- **Occurrences:** 5
- **Context:** `api_key=st.session_state.qdrant_api_key`
- **See:** [app.py docs](./app_docs.md)

### `appended`
- **Occurrences:** 1
- **Context:** `dict: The updated state with the agent response appended to messages`
- **See:** [app.py docs](./app_docs.md)

### `are`
- **Occurrences:** 5
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `args`
- **Occurrences:** 4
- **Context:** `Args:`
- **See:** [app.py docs](./app_docs.md)

### `as_retriever`
- **Occurrences:** 1
- **Context:** `retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})`
- **See:** [app.py docs](./app_docs.md)

### `assess`
- **Occurrences:** 2
- **Context:** `# Assess agent decision`
- **See:** [app.py docs](./app_docs.md)

### `assessing`
- **Occurrences:** 1
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `attacks`
- **Occurrences:** 1
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)


## B

### `BaseMessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)

### `BaseModel`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [app.py docs](./app_docs.md)

### `Binary`
- **Occurrences:** 2
- **Context:** `"""Binary score for relevance check."""`
- **See:** [app.py docs](./app_docs.md)

### `Blog`
- **Occurrences:** 5
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `Built`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `background`
- **Occurrences:** 2
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `based`
- **Occurrences:** 1
- **Context:** `Invokes the agent model to generate a response based on the current state. Given`
- **See:** [app.py docs](./app_docs.md)

### `basemessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)

### `basemodel`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [app.py docs](./app_docs.md)

### `because`
- **Occurrences:** 1
- **Context:** `# We return a list, because this will get added to the existing list`
- **See:** [app.py docs](./app_docs.md)

### `better`
- **Occurrences:** 1
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `binary`
- **Occurrences:** 2
- **Context:** `"""Binary score for relevance check."""`
- **See:** [app.py docs](./app_docs.md)

### `binary_score`
- **Occurrences:** 2
- **Context:** `binary_score: str = Field(description="Relevance score 'yes' or 'no'")`
- **See:** [app.py docs](./app_docs.md)

### `bind_tools`
- **Occurrences:** 1
- **Context:** `model = model.bind_tools(tools)`
- **See:** [app.py docs](./app_docs.md)

### `blog`
- **Occurrences:** 5
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `blue`
- **Occurrences:** 3
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)

### `built`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `bulb`
- **Occurrences:** 1
- **Context:** `":bulb: Enter your query about the blog post:",`
- **See:** [app.py docs](./app_docs.md)

### `button`
- **Occurrences:** 3
- **Context:** `if st.button("Done"):`
- **See:** [app.py docs](./app_docs.md)


## C

### `CALL`
- **Occurrences:** 2
- **Context:** `print("---CALL AGENT---")`
- **See:** [app.py docs](./app_docs.md)

### `CHECK`
- **Occurrences:** 4
- **Context:** `## Check Relevance`
- **See:** [app.py docs](./app_docs.md)

### `Call`
- **Occurrences:** 2
- **Context:** `print("---CALL AGENT---")`
- **See:** [app.py docs](./app_docs.md)

### `Chain`
- **Occurrences:** 4
- **Context:** `# Chain`
- **See:** [app.py docs](./app_docs.md)

### `Charan`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `Chat`
- **Occurrences:** 2
- **Context:** `# Initialize a Chat Prompt Template`
- **See:** [app.py docs](./app_docs.md)

### `ChatGoogleGenerativeAI`
- **Occurrences:** 5
- **Context:** `from langchain_google_genai import ChatGoogleGenerativeAI`
- **See:** [app.py docs](./app_docs.md)

### `Check`
- **Occurrences:** 4
- **Context:** `## Check Relevance`
- **See:** [app.py docs](./app_docs.md)

### `Compile`
- **Occurrences:** 2
- **Context:** `# Compile`
- **See:** [app.py docs](./app_docs.md)

### `Configuration`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `tools = [retriever_tool]  # Create tools list here`
- **See:** [app.py docs](./app_docs.md)

### `call`
- **Occurrences:** 2
- **Context:** `print("---CALL AGENT---")`
- **See:** [app.py docs](./app_docs.md)

### `called`
- **Occurrences:** 1
- **Context:** `# Edges taken after the `action` node is called.`
- **See:** [app.py docs](./app_docs.md)

### `chain`
- **Occurrences:** 4
- **Context:** `# Chain`
- **See:** [app.py docs](./app_docs.md)

### `charan`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `chat`
- **Occurrences:** 2
- **Context:** `# Initialize a Chat Prompt Template`
- **See:** [app.py docs](./app_docs.md)

### `chat_model`
- **Occurrences:** 2
- **Context:** `chat_model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, model="gemini-2.0-flash...`
- **See:** [app.py docs](./app_docs.md)

### `chatgooglegenerativeai`
- **Occurrences:** 5
- **Context:** `from langchain_google_genai import ChatGoogleGenerativeAI`
- **See:** [app.py docs](./app_docs.md)

### `check`
- **Occurrences:** 4
- **Context:** `## Check Relevance`
- **See:** [app.py docs](./app_docs.md)

### `chunk_overlap`
- **Occurrences:** 1
- **Context:** `chunk_size=100, chunk_overlap=50`
- **See:** [app.py docs](./app_docs.md)

### `chunk_size`
- **Occurrences:** 1
- **Context:** `chunk_size=100, chunk_overlap=50`
- **See:** [app.py docs](./app_docs.md)

### `class`
- **Occurrences:** 2
- **Context:** `class AgentState(TypedDict):`
- **See:** [app.py docs](./app_docs.md)

### `client`
- **Occurrences:** 7
- **Context:** `# Initialize Qdrant client`
- **See:** [app.py docs](./app_docs.md)

### `codewithcharan`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `collection_name`
- **Occurrences:** 1
- **Context:** `collection_name="qdrant_db",`
- **See:** [app.py docs](./app_docs.md)

### `com`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `compile`
- **Occurrences:** 2
- **Context:** `# Compile`
- **See:** [app.py docs](./app_docs.md)

### `components`
- **Occurrences:** 2
- **Context:** `"""Initialize components that require API keys"""`
- **See:** [app.py docs](./app_docs.md)

### `condition`
- **Occurrences:** 1
- **Context:** `# Translate the condition outputs to nodes in our graph`
- **See:** [app.py docs](./app_docs.md)

### `configuration`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `configure`
- **Occurrences:** 1
- **Context:** `st.warning("Please configure your API keys in the sidebar first")`
- **See:** [app.py docs](./app_docs.md)

### `contains`
- **Occurrences:** 1
- **Context:** `If the document contains keyword(s) or semantic meaning related to the user question, grade it as re...`
- **See:** [app.py docs](./app_docs.md)

### `content`
- **Occurrences:** 7
- **Context:** `question = messages[0].content`
- **See:** [app.py docs](./app_docs.md)

### `context`
- **Occurrences:** 4
- **Context:** `Here is the retrieved document: \n\n {context} \n\n`
- **See:** [app.py docs](./app_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `tools = [retriever_tool]  # Create tools list here`
- **See:** [app.py docs](./app_docs.md)

### `create_retriever_tool`
- **Occurrences:** 2
- **Context:** `from langchain.tools.retriever import create_retriever_tool`
- **See:** [app.py docs](./app_docs.md)

### `current`
- **Occurrences:** 5
- **Context:** `state (messages): The current state`
- **See:** [app.py docs](./app_docs.md)


## D

### `DECISION`
- **Occurrences:** 5
- **Context:** `str: A decision for whether the documents are relevant or not`
- **See:** [app.py docs](./app_docs.md)

### `DOCS`
- **Occurrences:** 8
- **Context:** `docs = last_message.content`
- **See:** [app.py docs](./app_docs.md)

### `Data`
- **Occurrences:** 1
- **Context:** `# Data model`
- **See:** [app.py docs](./app_docs.md)

### `Decide`
- **Occurrences:** 3
- **Context:** `the question, it will decide to retrieve using the retriever tool, or simply end.`
- **See:** [app.py docs](./app_docs.md)

### `Define`
- **Occurrences:** 1
- **Context:** `# Define a new graph`
- **See:** [app.py docs](./app_docs.md)

### `Determines`
- **Occurrences:** 1
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `Documents`
- **Occurrences:** 8
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `Done`
- **Occurrences:** 1
- **Context:** `if st.button("Done"):`
- **See:** [app.py docs](./app_docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `# Data model`
- **See:** [app.py docs](./app_docs.md)

### `decide`
- **Occurrences:** 3
- **Context:** `the question, it will decide to retrieve using the retriever tool, or simply end.`
- **See:** [app.py docs](./app_docs.md)

### `decision`
- **Occurrences:** 5
- **Context:** `str: A decision for whether the documents are relevant or not`
- **See:** [app.py docs](./app_docs.md)

### `def`
- **Occurrences:** 10
- **Context:** `def set_sidebar():`
- **See:** [app.py docs](./app_docs.md)

### `define`
- **Occurrences:** 1
- **Context:** `# Define a new graph`
- **See:** [app.py docs](./app_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `binary_score: str = Field(description="Relevance score 'yes' or 'no'")`
- **See:** [app.py docs](./app_docs.md)

### `determines`
- **Occurrences:** 1
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `dict`
- **Occurrences:** 4
- **Context:** `dict: The updated state with the agent response appended to messages`
- **See:** [app.py docs](./app_docs.md)

### `doc_chunks`
- **Occurrences:** 3
- **Context:** `doc_chunks = text_splitter.split_documents(docs)`
- **See:** [app.py docs](./app_docs.md)

### `docs`
- **Occurrences:** 8
- **Context:** `docs = last_message.content`
- **See:** [app.py docs](./app_docs.md)

### `document`
- **Occurrences:** 4
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `document_loaders`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import WebBaseLoader`
- **See:** [app.py docs](./app_docs.md)

### `documents`
- **Occurrences:** 8
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `does`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `don`
- **Occurrences:** 1
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `done`
- **Occurrences:** 1
- **Context:** `if st.button("Done"):`
- **See:** [app.py docs](./app_docs.md)


## E

### `END`
- **Occurrences:** 5
- **Context:** `from langgraph.graph import END, StateGraph, START`
- **See:** [app.py docs](./app_docs.md)

### `Edges`
- **Occurrences:** 2
- **Context:** `# Edges`
- **See:** [app.py docs](./app_docs.md)

### `Enter`
- **Occurrences:** 7
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `Error`
- **Occurrences:** 7
- **Context:** `st.error(f"Initialization error: {str(e)}")`
- **See:** [app.py docs](./app_docs.md)

### `Exception`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [app.py docs](./app_docs.md)

### `edges`
- **Occurrences:** 2
- **Context:** `# Edges`
- **See:** [app.py docs](./app_docs.md)

### `embedding`
- **Occurrences:** 3
- **Context:** `# Initialize embedding model with API key`
- **See:** [app.py docs](./app_docs.md)

### `embedding_model`
- **Occurrences:** 5
- **Context:** `embedding_model = GoogleGenerativeAIEmbeddings(`
- **See:** [app.py docs](./app_docs.md)

### `end`
- **Occurrences:** 5
- **Context:** `from langgraph.graph import END, StateGraph, START`
- **See:** [app.py docs](./app_docs.md)

### `engineering`
- **Occurrences:** 1
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `enter`
- **Occurrences:** 7
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `error`
- **Occurrences:** 7
- **Context:** `st.error(f"Initialization error: {str(e)}")`
- **See:** [app.py docs](./app_docs.md)

### `except`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [app.py docs](./app_docs.md)

### `exception`
- **Occurrences:** 3
- **Context:** `except Exception as e:`
- **See:** [app.py docs](./app_docs.md)

### `exist`
- **Occurrences:** 1
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `existing`
- **Occurrences:** 1
- **Context:** `# We return a list, because this will get added to the existing list`
- **See:** [app.py docs](./app_docs.md)


## F

### `Failed`
- **Occurrences:** 1
- **Context:** `st.error("Failed to add documents")`
- **See:** [app.py docs](./app_docs.md)

### `Field`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [app.py docs](./app_docs.md)

### `Formulate`
- **Occurrences:** 1
- **Context:** `Formulate an improved question: """,`
- **See:** [app.py docs](./app_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `st.error("Failed to add documents")`
- **See:** [app.py docs](./app_docs.md)

### `field`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [app.py docs](./app_docs.md)

### `fields`
- **Occurrences:** 1
- **Context:** `st.warning("Please fill all API fields")`
- **See:** [app.py docs](./app_docs.md)

### `fill`
- **Occurrences:** 1
- **Context:** `st.warning("Please fill all API fields")`
- **See:** [app.py docs](./app_docs.md)

### `first`
- **Occurrences:** 1
- **Context:** `st.warning("Please configure your API keys in the sidebar first")`
- **See:** [app.py docs](./app_docs.md)

### `flash`
- **Occurrences:** 4
- **Context:** `model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, temperature=0, model="gemini...`
- **See:** [app.py docs](./app_docs.md)

### `formulate`
- **Occurrences:** 1
- **Context:** `Formulate an improved question: """,`
- **See:** [app.py docs](./app_docs.md)

### `from_tiktoken_encoder`
- **Occurrences:** 1
- **Context:** `text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(`
- **See:** [app.py docs](./app_docs.md)

### `function`
- **Occurrences:** 2
- **Context:** `# graph function`
- **See:** [app.py docs](./app_docs.md)

### `functools`
- **Occurrences:** 1
- **Context:** `from functools import partial`
- **See:** [app.py docs](./app_docs.md)


## G

### `GENERATE`
- **Occurrences:** 11
- **Context:** `def grade_documents(state) -> Literal["generate", "rewrite"]:`
- **See:** [app.py docs](./app_docs.md)

### `Gemini`
- **Occurrences:** 5
- **Context:** `gemini_api_key = st.text_input("Enter your Gemini API key:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `Generate`
- **Occurrences:** 11
- **Context:** `def grade_documents(state) -> Literal["generate", "rewrite"]:`
- **See:** [app.py docs](./app_docs.md)

### `Generating`
- **Occurrences:** 3
- **Context:** `)  # Generating a response after we know the documents are relevant`
- **See:** [app.py docs](./app_docs.md)

### `Generator`
- **Occurrences:** 1
- **Context:** `# Initialize a Generator (i.e. Chat Model)`
- **See:** [app.py docs](./app_docs.md)

### `Give`
- **Occurrences:** 1
- **Context:** `Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question...`
- **See:** [app.py docs](./app_docs.md)

### `Given`
- **Occurrences:** 1
- **Context:** `Invokes the agent model to generate a response based on the current state. Given`
- **See:** [app.py docs](./app_docs.md)

### `GoogleGenerativeAIEmbeddings`
- **Occurrences:** 2
- **Context:** `from langchain_google_genai import GoogleGenerativeAIEmbeddings`
- **See:** [app.py docs](./app_docs.md)

### `Grader`
- **Occurrences:** 2
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `gemini`
- **Occurrences:** 5
- **Context:** `gemini_api_key = st.text_input("Enter your Gemini API key:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `gemini_api_key`
- **Occurrences:** 13
- **Context:** `if 'gemini_api_key' not in st.session_state:`
- **See:** [app.py docs](./app_docs.md)

### `generate`
- **Occurrences:** 11
- **Context:** `def grade_documents(state) -> Literal["generate", "rewrite"]:`
- **See:** [app.py docs](./app_docs.md)

### `generate_message`
- **Occurrences:** 2
- **Context:** `def generate_message(graph, inputs):`
- **See:** [app.py docs](./app_docs.md)

### `generated_message`
- **Occurrences:** 3
- **Context:** `generated_message = ""`
- **See:** [app.py docs](./app_docs.md)

### `generating`
- **Occurrences:** 3
- **Context:** `)  # Generating a response after we know the documents are relevant`
- **See:** [app.py docs](./app_docs.md)

### `generator`
- **Occurrences:** 1
- **Context:** `# Initialize a Generator (i.e. Chat Model)`
- **See:** [app.py docs](./app_docs.md)

### `get`
- **Occurrences:** 2
- **Context:** `# We return a list, because this will get added to the existing list`
- **See:** [app.py docs](./app_docs.md)

### `get_graph`
- **Occurrences:** 2
- **Context:** `def get_graph(retriever_tool):`
- **See:** [app.py docs](./app_docs.md)

### `github`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., https://lilianweng.github.io/posts/2023-06-23-agent/"`
- **See:** [app.py docs](./app_docs.md)

### `give`
- **Occurrences:** 1
- **Context:** `Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question...`
- **See:** [app.py docs](./app_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `Invokes the agent model to generate a response based on the current state. Given`
- **See:** [app.py docs](./app_docs.md)

### `google_api_key`
- **Occurrences:** 1
- **Context:** `google_api_key=st.session_state.gemini_api_key`
- **See:** [app.py docs](./app_docs.md)

### `googlegenerativeaiembeddings`
- **Occurrences:** 2
- **Context:** `from langchain_google_genai import GoogleGenerativeAIEmbeddings`
- **See:** [app.py docs](./app_docs.md)

### `grade`
- **Occurrences:** 3
- **Context:** `class grade(BaseModel):`
- **See:** [app.py docs](./app_docs.md)

### `grade_documents`
- **Occurrences:** 2
- **Context:** `def grade_documents(state) -> Literal["generate", "rewrite"]:`
- **See:** [app.py docs](./app_docs.md)

### `grader`
- **Occurrences:** 2
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `graph`
- **Occurrences:** 12
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `green`
- **Occurrences:** 1
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)


## H

### `Here`
- **Occurrences:** 4
- **Context:** `Here is the retrieved document: \n\n {context} \n\n`
- **See:** [app.py docs](./app_docs.md)

### `Host`
- **Occurrences:** 1
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `HumanMessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)

### `header`
- **Occurrences:** 1
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)

### `here`
- **Occurrences:** 4
- **Context:** `Here is the retrieved document: \n\n {context} \n\n`
- **See:** [app.py docs](./app_docs.md)

### `host`
- **Occurrences:** 1
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `https`
- **Occurrences:** 2
- **Context:** `placeholder="e.g., https://lilianweng.github.io/posts/2023-06-23-agent/"`
- **See:** [app.py docs](./app_docs.md)

### `hub`
- **Occurrences:** 2
- **Context:** `from langchain import hub`
- **See:** [app.py docs](./app_docs.md)

### `humanmessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)


## I

### `Initialization`
- **Occurrences:** 1
- **Context:** `st.error(f"Initialization error: {str(e)}")`
- **See:** [app.py docs](./app_docs.md)

### `Initialize`
- **Occurrences:** 10
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `Invokes`
- **Occurrences:** 1
- **Context:** `Invokes the agent model to generate a response based on the current state. Given`
- **See:** [app.py docs](./app_docs.md)

### `ids`
- **Occurrences:** 1
- **Context:** `db.add_documents(documents=doc_chunks, ids=uuids)`
- **See:** [app.py docs](./app_docs.md)

### `improved`
- **Occurrences:** 1
- **Context:** `Formulate an improved question: """,`
- **See:** [app.py docs](./app_docs.md)

### `indicate`
- **Occurrences:** 1
- **Context:** `Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question...`
- **See:** [app.py docs](./app_docs.md)

### `information`
- **Occurrences:** 1
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `initial`
- **Occurrences:** 1
- **Context:** `Here is the initial question:`
- **See:** [app.py docs](./app_docs.md)

### `initialization`
- **Occurrences:** 1
- **Context:** `st.error(f"Initialization error: {str(e)}")`
- **See:** [app.py docs](./app_docs.md)

### `initialize`
- **Occurrences:** 10
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `initialize_components`
- **Occurrences:** 2
- **Context:** `def initialize_components():`
- **See:** [app.py docs](./app_docs.md)

### `input`
- **Occurrences:** 2
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)

### `input_variables`
- **Occurrences:** 1
- **Context:** `input_variables=["context", "question"],`
- **See:** [app.py docs](./app_docs.md)

### `inputs`
- **Occurrences:** 4
- **Context:** `def generate_message(graph, inputs):`
- **See:** [app.py docs](./app_docs.md)

### `intent`
- **Occurrences:** 1
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)

### `invoke`
- **Occurrences:** 4
- **Context:** `scored_result = chain.invoke({"question": question, "context": docs})`
- **See:** [app.py docs](./app_docs.md)

### `invokes`
- **Occurrences:** 1
- **Context:** `Invokes the agent model to generate a response based on the current state. Given`
- **See:** [app.py docs](./app_docs.md)

### `isinstance`
- **Occurrences:** 1
- **Context:** `if key == "generate" and isinstance(value, dict):`
- **See:** [app.py docs](./app_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `for key, value in output.items():`
- **See:** [app.py docs](./app_docs.md)


## K

### `key`
- **Occurrences:** 5
- **Context:** `qdrant_api_key = st.text_input("Enter your Qdrant API key:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `keys`
- **Occurrences:** 5
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `keyword`
- **Occurrences:** 1
- **Context:** `If the document contains keyword(s) or semantic meaning related to the user question, grade it as re...`
- **See:** [app.py docs](./app_docs.md)

### `know`
- **Occurrences:** 1
- **Context:** `)  # Generating a response after we know the documents are relevant`
- **See:** [app.py docs](./app_docs.md)


## L

### `LLM`
- **Occurrences:** 3
- **Context:** `# LLM`
- **See:** [app.py docs](./app_docs.md)

### `LLMs`
- **Occurrences:** 2
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `LangChain`
- **Occurrences:** 3
- **Context:** `from langchain.tools.retriever import create_retriever_tool`
- **See:** [app.py docs](./app_docs.md)

### `LangGraph`
- **Occurrences:** 5
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `Lilian`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `Literal`
- **Occurrences:** 2
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `Look`
- **Occurrences:** 1
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)

### `langchain`
- **Occurrences:** 3
- **Context:** `from langchain.tools.retriever import create_retriever_tool`
- **See:** [app.py docs](./app_docs.md)

### `langchain.tools.retriever`
- **Occurrences:** 1
- **Context:** `from langchain.tools.retriever import create_retriever_tool`
- **See:** [app.py docs](./app_docs.md)

### `langchain_community`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import WebBaseLoader`
- **See:** [app.py docs](./app_docs.md)

### `langchain_community.document_loaders`
- **Occurrences:** 1
- **Context:** `from langchain_community.document_loaders import WebBaseLoader`
- **See:** [app.py docs](./app_docs.md)

### `langchain_core`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)

### `langchain_core.messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)

### `langchain_core.output_parsers`
- **Occurrences:** 1
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [app.py docs](./app_docs.md)

### `langchain_core.prompts`
- **Occurrences:** 1
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [app.py docs](./app_docs.md)

### `langchain_google_genai`
- **Occurrences:** 2
- **Context:** `from langchain_google_genai import GoogleGenerativeAIEmbeddings`
- **See:** [app.py docs](./app_docs.md)

### `langchain_qdrant`
- **Occurrences:** 1
- **Context:** `from langchain_qdrant import QdrantVectorStore`
- **See:** [app.py docs](./app_docs.md)

### `langchain_text_splitters`
- **Occurrences:** 1
- **Context:** `from langchain_text_splitters import RecursiveCharacterTextSplitter`
- **See:** [app.py docs](./app_docs.md)

### `langgraph`
- **Occurrences:** 5
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `langgraph.graph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `langgraph.graph.message`
- **Occurrences:** 1
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `langgraph.prebuilt`
- **Occurrences:** 1
- **Context:** `from langgraph.prebuilt import ToolNode, tools_condition`
- **See:** [app.py docs](./app_docs.md)

### `last_message`
- **Occurrences:** 4
- **Context:** `last_message = messages[-1]`
- **See:** [app.py docs](./app_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `uuids = [str(uuid4()) for _ in range(len(doc_chunks))]`
- **See:** [app.py docs](./app_docs.md)

### `lilian`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `lilianweng`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., https://lilianweng.github.io/posts/2023-06-23-agent/"`
- **See:** [app.py docs](./app_docs.md)

### `link`
- **Occurrences:** 2
- **Context:** `":link: Paste the blog link:",`
- **See:** [app.py docs](./app_docs.md)

### `linkedin`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)

### `list`
- **Occurrences:** 3
- **Context:** `# We return a list, because this will get added to the existing list`
- **See:** [app.py docs](./app_docs.md)

### `literal`
- **Occurrences:** 2
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `llm`
- **Occurrences:** 3
- **Context:** `# LLM`
- **See:** [app.py docs](./app_docs.md)

### `llm_with_tool`
- **Occurrences:** 2
- **Context:** `llm_with_tool = model.with_structured_output(grade)`
- **See:** [app.py docs](./app_docs.md)

### `llms`
- **Occurrences:** 2
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `docs = WebBaseLoader(url).load()`
- **See:** [app.py docs](./app_docs.md)

### `look`
- **Occurrences:** 1
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)


## M

### `Model`
- **Occurrences:** 17
- **Context:** `# Initialize embedding model with API key`
- **See:** [app.py docs](./app_docs.md)

### `mag_right`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `main`
- **Occurrences:** 2
- **Context:** `def main():`
- **See:** [app.py docs](./app_docs.md)

### `markdown`
- **Occurrences:** 1
- **Context:** `st.markdown("---")`
- **See:** [app.py docs](./app_docs.md)

### `meaning`
- **Occurrences:** 2
- **Context:** `If the document contains keyword(s) or semantic meaning related to the user question, grade it as re...`
- **See:** [app.py docs](./app_docs.md)

### `memory`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `message`
- **Occurrences:** 1
- **Context:** `from langgraph.graph.message import add_messages`
- **See:** [app.py docs](./app_docs.md)

### `messages`
- **Occurrences:** 26
- **Context:** `from langchain_core.messages import BaseMessage, HumanMessage`
- **See:** [app.py docs](./app_docs.md)

### `model`
- **Occurrences:** 17
- **Context:** `# Initialize embedding model with API key`
- **See:** [app.py docs](./app_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `model="models/embedding-001",`
- **See:** [app.py docs](./app_docs.md)

### `msg`
- **Occurrences:** 2
- **Context:** `msg = [`
- **See:** [app.py docs](./app_docs.md)


## N

### `NOT`
- **Occurrences:** 10
- **Context:** `if 'qdrant_host' not in st.session_state:`
- **See:** [app.py docs](./app_docs.md)

### `Nodes`
- **Occurrences:** 2
- **Context:** `# Nodes`
- **See:** [app.py docs](./app_docs.md)

### `new`
- **Occurrences:** 1
- **Context:** `# Define a new graph`
- **See:** [app.py docs](./app_docs.md)

### `node`
- **Occurrences:** 5
- **Context:** `## agent node`
- **See:** [app.py docs](./app_docs.md)

### `nodes`
- **Occurrences:** 2
- **Context:** `# Nodes`
- **See:** [app.py docs](./app_docs.md)

### `not`
- **Occurrences:** 10
- **Context:** `if 'qdrant_host' not in st.session_state:`
- **See:** [app.py docs](./app_docs.md)


## O

### `Output`
- **Occurrences:** 3
- **Context:** `# Initialize a Output Parser`
- **See:** [app.py docs](./app_docs.md)

### `our`
- **Occurrences:** 1
- **Context:** `# Translate the condition outputs to nodes in our graph`
- **See:** [app.py docs](./app_docs.md)

### `output`
- **Occurrences:** 3
- **Context:** `# Initialize a Output Parser`
- **See:** [app.py docs](./app_docs.md)

### `output_parser`
- **Occurrences:** 2
- **Context:** `output_parser = StrOutputParser()`
- **See:** [app.py docs](./app_docs.md)

### `output_parsers`
- **Occurrences:** 1
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [app.py docs](./app_docs.md)

### `outputs`
- **Occurrences:** 1
- **Context:** `# Translate the condition outputs to nodes in our graph`
- **See:** [app.py docs](./app_docs.md)


## P

### `Parser`
- **Occurrences:** 1
- **Context:** `# Initialize a Output Parser`
- **See:** [app.py docs](./app_docs.md)

### `Paste`
- **Occurrences:** 1
- **Context:** `":link: Paste the blog link:",`
- **See:** [app.py docs](./app_docs.md)

### `Please`
- **Occurrences:** 4
- **Context:** `st.warning("Please fill all API fields")`
- **See:** [app.py docs](./app_docs.md)

### `Processing`
- **Occurrences:** 1
- **Context:** `with st.spinner("Processing documents..."):`
- **See:** [app.py docs](./app_docs.md)

### `Prompt`
- **Occurrences:** 6
- **Context:** `# Prompt`
- **See:** [app.py docs](./app_docs.md)

### `PromptTemplate`
- **Occurrences:** 2
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [app.py docs](./app_docs.md)

### `page_icon`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `page_title`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `parser`
- **Occurrences:** 1
- **Context:** `# Initialize a Output Parser`
- **See:** [app.py docs](./app_docs.md)

### `partial`
- **Occurrences:** 3
- **Context:** `from functools import partial`
- **See:** [app.py docs](./app_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `# Use partial to pass tools to the agent function`
- **See:** [app.py docs](./app_docs.md)

### `password`
- **Occurrences:** 3
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `paste`
- **Occurrences:** 1
- **Context:** `":link: Paste the blog link:",`
- **See:** [app.py docs](./app_docs.md)

### `phrased`
- **Occurrences:** 2
- **Context:** `dict: The updated state with re-phrased question`
- **See:** [app.py docs](./app_docs.md)

### `placeholder`
- **Occurrences:** 2
- **Context:** `placeholder="e.g., https://lilianweng.github.io/posts/2023-06-23-agent/"`
- **See:** [app.py docs](./app_docs.md)

### `please`
- **Occurrences:** 4
- **Context:** `st.warning("Please fill all API fields")`
- **See:** [app.py docs](./app_docs.md)

### `post`
- **Occurrences:** 1
- **Context:** `":bulb: Enter your query about the blog post:",`
- **See:** [app.py docs](./app_docs.md)

### `posts`
- **Occurrences:** 2
- **Context:** `"Search and return information about blog posts on LLMs, LLM agents, prompt engineering, and adversa...`
- **See:** [app.py docs](./app_docs.md)

### `prebuilt`
- **Occurrences:** 1
- **Context:** `from langgraph.prebuilt import ToolNode, tools_condition`
- **See:** [app.py docs](./app_docs.md)

### `print`
- **Occurrences:** 7
- **Context:** `print("---CHECK RELEVANCE---")`
- **See:** [app.py docs](./app_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `with st.spinner("Processing documents..."):`
- **See:** [app.py docs](./app_docs.md)

### `produce`
- **Occurrences:** 1
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `prompt`
- **Occurrences:** 6
- **Context:** `# Prompt`
- **See:** [app.py docs](./app_docs.md)

### `prompt_template`
- **Occurrences:** 2
- **Context:** `prompt_template = hub.pull("rlm/rag-prompt")`
- **See:** [app.py docs](./app_docs.md)

### `prompts`
- **Occurrences:** 1
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [app.py docs](./app_docs.md)

### `prompttemplate`
- **Occurrences:** 2
- **Context:** `from langchain_core.prompts import PromptTemplate`
- **See:** [app.py docs](./app_docs.md)

### `pull`
- **Occurrences:** 1
- **Context:** `prompt_template = hub.pull("rlm/rag-prompt")`
- **See:** [app.py docs](./app_docs.md)

### `pydantic`
- **Occurrences:** 1
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [app.py docs](./app_docs.md)


## Q

### `QUERY`
- **Occurrences:** 9
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `Qdrant`
- **Occurrences:** 3
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `QdrantClient`
- **Occurrences:** 2
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [app.py docs](./app_docs.md)

### `QdrantVectorStore`
- **Occurrences:** 2
- **Context:** `from langchain_qdrant import QdrantVectorStore`
- **See:** [app.py docs](./app_docs.md)

### `Query`
- **Occurrences:** 9
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `qdrant`
- **Occurrences:** 3
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `qdrant_api_key`
- **Occurrences:** 9
- **Context:** `if 'qdrant_api_key' not in st.session_state:`
- **See:** [app.py docs](./app_docs.md)

### `qdrant_client`
- **Occurrences:** 1
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [app.py docs](./app_docs.md)

### `qdrant_db`
- **Occurrences:** 1
- **Context:** `collection_name="qdrant_db",`
- **See:** [app.py docs](./app_docs.md)

### `qdrant_host`
- **Occurrences:** 9
- **Context:** `if 'qdrant_host' not in st.session_state:`
- **See:** [app.py docs](./app_docs.md)

### `qdrantclient`
- **Occurrences:** 2
- **Context:** `from qdrant_client import QdrantClient`
- **See:** [app.py docs](./app_docs.md)

### `qdrantvectorstore`
- **Occurrences:** 2
- **Context:** `from langchain_qdrant import QdrantVectorStore`
- **See:** [app.py docs](./app_docs.md)

### `query`
- **Occurrences:** 9
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `question`
- **Occurrences:** 22
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)


## R

### `RAG`
- **Occurrences:** 3
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)

### `RELEVANCE`
- **Occurrences:** 5
- **Context:** `## Check Relevance`
- **See:** [app.py docs](./app_docs.md)

### `RELEVANT`
- **Occurrences:** 7
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `RecursiveCharacterTextSplitter`
- **Occurrences:** 2
- **Context:** `from langchain_text_splitters import RecursiveCharacterTextSplitter`
- **See:** [app.py docs](./app_docs.md)

### `Relevance`
- **Occurrences:** 5
- **Context:** `## Check Relevance`
- **See:** [app.py docs](./app_docs.md)

### `Rest`
- **Occurrences:** 1
- **Context:** `# Rest of the graph setup remains the same`
- **See:** [app.py docs](./app_docs.md)

### `Returns`
- **Occurrences:** 4
- **Context:** `Returns:`
- **See:** [app.py docs](./app_docs.md)

### `rag`
- **Occurrences:** 3
- **Context:** `st.header(":blue[Agentic RAG with LangGraph:] :green[AI Blog Search]")`
- **See:** [app.py docs](./app_docs.md)

### `rag_chain`
- **Occurrences:** 2
- **Context:** `rag_chain = prompt_template | chat_model | output_parser`
- **See:** [app.py docs](./app_docs.md)

### `range`
- **Occurrences:** 1
- **Context:** `uuids = [str(uuid4()) for _ in range(len(doc_chunks))]`
- **See:** [app.py docs](./app_docs.md)

### `reason`
- **Occurrences:** 1
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)

### `recursivecharactertextsplitter`
- **Occurrences:** 2
- **Context:** `from langchain_text_splitters import RecursiveCharacterTextSplitter`
- **See:** [app.py docs](./app_docs.md)

### `related`
- **Occurrences:** 1
- **Context:** `If the document contains keyword(s) or semantic meaning related to the user question, grade it as re...`
- **See:** [app.py docs](./app_docs.md)

### `relevance`
- **Occurrences:** 5
- **Context:** `## Check Relevance`
- **See:** [app.py docs](./app_docs.md)

### `relevant`
- **Occurrences:** 7
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `remains`
- **Occurrences:** 1
- **Context:** `# Rest of the graph setup remains the same`
- **See:** [app.py docs](./app_docs.md)

### `require`
- **Occurrences:** 1
- **Context:** `"""Initialize components that require API keys"""`
- **See:** [app.py docs](./app_docs.md)

### `response`
- **Occurrences:** 13
- **Context:** `Invokes the agent model to generate a response based on the current state. Given`
- **See:** [app.py docs](./app_docs.md)

### `rest`
- **Occurrences:** 1
- **Context:** `# Rest of the graph setup remains the same`
- **See:** [app.py docs](./app_docs.md)

### `retrieve`
- **Occurrences:** 8
- **Context:** `the question, it will decide to retrieve using the retriever tool, or simply end.`
- **See:** [app.py docs](./app_docs.md)

### `retrieve_blog_posts`
- **Occurrences:** 1
- **Context:** `"retrieve_blog_posts",`
- **See:** [app.py docs](./app_docs.md)

### `retrieved`
- **Occurrences:** 3
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `retriever`
- **Occurrences:** 5
- **Context:** `from langchain.tools.retriever import create_retriever_tool`
- **See:** [app.py docs](./app_docs.md)

### `retriever_tool`
- **Occurrences:** 5
- **Context:** `def get_graph(retriever_tool):`
- **See:** [app.py docs](./app_docs.md)

### `returns`
- **Occurrences:** 4
- **Context:** `Returns:`
- **See:** [app.py docs](./app_docs.md)

### `rewrite`
- **Occurrences:** 7
- **Context:** `def grade_documents(state) -> Literal["generate", "rewrite"]:`
- **See:** [app.py docs](./app_docs.md)

### `rlm`
- **Occurrences:** 1
- **Context:** `prompt_template = hub.pull("rlm/rag-prompt")`
- **See:** [app.py docs](./app_docs.md)


## S

### `START`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph, START`
- **See:** [app.py docs](./app_docs.md)

### `Search`
- **Occurrences:** 3
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `Sequence`
- **Occurrences:** 2
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `Setup`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `StateGraph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph, START`
- **See:** [app.py docs](./app_docs.md)

### `StrOutputParser`
- **Occurrences:** 2
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [app.py docs](./app_docs.md)

### `Submit`
- **Occurrences:** 1
- **Context:** `if st.button("Submit Query"):`
- **See:** [app.py docs](./app_docs.md)

### `same`
- **Occurrences:** 1
- **Context:** `# Rest of the graph setup remains the same`
- **See:** [app.py docs](./app_docs.md)

### `saved`
- **Occurrences:** 1
- **Context:** `st.success("API keys saved!")`
- **See:** [app.py docs](./app_docs.md)

### `say`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `score`
- **Occurrences:** 7
- **Context:** `"""Binary score for relevance check."""`
- **See:** [app.py docs](./app_docs.md)

### `scored_result`
- **Occurrences:** 2
- **Context:** `scored_result = chain.invoke({"question": question, "context": docs})`
- **See:** [app.py docs](./app_docs.md)

### `search`
- **Occurrences:** 3
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `search_kwargs`
- **Occurrences:** 1
- **Context:** `retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})`
- **See:** [app.py docs](./app_docs.md)

### `search_type`
- **Occurrences:** 1
- **Context:** `retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})`
- **See:** [app.py docs](./app_docs.md)

### `section`
- **Occurrences:** 2
- **Context:** `# URL input section`
- **See:** [app.py docs](./app_docs.md)

### `semantic`
- **Occurrences:** 2
- **Context:** `If the document contains keyword(s) or semantic meaning related to the user question, grade it as re...`
- **See:** [app.py docs](./app_docs.md)

### `sequence`
- **Occurrences:** 2
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `session`
- **Occurrences:** 1
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `session_state`
- **Occurrences:** 22
- **Context:** `if 'qdrant_host' not in st.session_state:`
- **See:** [app.py docs](./app_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `# Check if API keys are set`
- **See:** [app.py docs](./app_docs.md)

### `set_page_config`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="AI Blog Search", page_icon=":mag_right:")`
- **See:** [app.py docs](./app_docs.md)

### `set_sidebar`
- **Occurrences:** 2
- **Context:** `def set_sidebar():`
- **See:** [app.py docs](./app_docs.md)

### `setup`
- **Occurrences:** 2
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `sidebar`
- **Occurrences:** 3
- **Context:** `"""Setup sidebar for API keys and configuration."""`
- **See:** [app.py docs](./app_docs.md)

### `similarity`
- **Occurrences:** 1
- **Context:** `retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})`
- **See:** [app.py docs](./app_docs.md)

### `simply`
- **Occurrences:** 1
- **Context:** `the question, it will decide to retrieve using the retriever tool, or simply end.`
- **See:** [app.py docs](./app_docs.md)

### `spinner`
- **Occurrences:** 2
- **Context:** `with st.spinner("Processing documents..."):`
- **See:** [app.py docs](./app_docs.md)

### `split_documents`
- **Occurrences:** 1
- **Context:** `doc_chunks = text_splitter.split_documents(docs)`
- **See:** [app.py docs](./app_docs.md)

### `start`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph, START`
- **See:** [app.py docs](./app_docs.md)

### `state`
- **Occurrences:** 21
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `stategraph`
- **Occurrences:** 2
- **Context:** `from langgraph.graph import END, StateGraph, START`
- **See:** [app.py docs](./app_docs.md)

### `store`
- **Occurrences:** 1
- **Context:** `# Initialize vector store`
- **See:** [app.py docs](./app_docs.md)

### `str`
- **Occurrences:** 6
- **Context:** `st.error(f"Initialization error: {str(e)}")`
- **See:** [app.py docs](./app_docs.md)

### `stream`
- **Occurrences:** 1
- **Context:** `for output in graph.stream(inputs):`
- **See:** [app.py docs](./app_docs.md)

### `streaming`
- **Occurrences:** 4
- **Context:** `model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, temperature=0, model="gemini...`
- **See:** [app.py docs](./app_docs.md)

### `streamlit`
- **Occurrences:** 1
- **Context:** `import streamlit as st`
- **See:** [app.py docs](./app_docs.md)

### `stroutputparser`
- **Occurrences:** 2
- **Context:** `from langchain_core.output_parsers import StrOutputParser`
- **See:** [app.py docs](./app_docs.md)

### `subheader`
- **Occurrences:** 1
- **Context:** `st.subheader("API Configuration")`
- **See:** [app.py docs](./app_docs.md)

### `submit`
- **Occurrences:** 1
- **Context:** `if st.button("Submit Query"):`
- **See:** [app.py docs](./app_docs.md)

### `success`
- **Occurrences:** 2
- **Context:** `st.success("API keys saved!")`
- **See:** [app.py docs](./app_docs.md)

### `successfully`
- **Occurrences:** 1
- **Context:** `st.success("Documents added successfully!")`
- **See:** [app.py docs](./app_docs.md)


## T

### `TRANSFORM`
- **Occurrences:** 2
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `Template`
- **Occurrences:** 2
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `ToolNode`
- **Occurrences:** 2
- **Context:** `from langgraph.prebuilt import ToolNode, tools_condition`
- **See:** [app.py docs](./app_docs.md)

### `Transform`
- **Occurrences:** 2
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `Translate`
- **Occurrences:** 1
- **Context:** `# Translate the condition outputs to nodes in our graph`
- **See:** [app.py docs](./app_docs.md)

### `TypedDict`
- **Occurrences:** 2
- **Context:** `from typing_extensions import TypedDict`
- **See:** [app.py docs](./app_docs.md)

### `taken`
- **Occurrences:** 1
- **Context:** `# Edges taken after the `action` node is called.`
- **See:** [app.py docs](./app_docs.md)

### `temperature`
- **Occurrences:** 4
- **Context:** `model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, temperature=0, model="gemini...`
- **See:** [app.py docs](./app_docs.md)

### `template`
- **Occurrences:** 2
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `text_area`
- **Occurrences:** 1
- **Context:** `query = st.text_area(`
- **See:** [app.py docs](./app_docs.md)

### `text_input`
- **Occurrences:** 4
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `text_splitter`
- **Occurrences:** 2
- **Context:** `text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(`
- **See:** [app.py docs](./app_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `"""Initialize components that require API keys"""`
- **See:** [app.py docs](./app_docs.md)

### `they`
- **Occurrences:** 1
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `# We return a list, because this will get added to the existing list`
- **See:** [app.py docs](./app_docs.md)

### `tool`
- **Occurrences:** 2
- **Context:** `# LLM with tool and validation`
- **See:** [app.py docs](./app_docs.md)

### `toolnode`
- **Occurrences:** 2
- **Context:** `from langgraph.prebuilt import ToolNode, tools_condition`
- **See:** [app.py docs](./app_docs.md)

### `tools`
- **Occurrences:** 12
- **Context:** `from langchain.tools.retriever import create_retriever_tool`
- **See:** [app.py docs](./app_docs.md)

### `tools_condition`
- **Occurrences:** 2
- **Context:** `from langgraph.prebuilt import ToolNode, tools_condition`
- **See:** [app.py docs](./app_docs.md)

### `transform`
- **Occurrences:** 2
- **Context:** `Transform the query to produce a better question.`
- **See:** [app.py docs](./app_docs.md)

### `translate`
- **Occurrences:** 1
- **Context:** `# Translate the condition outputs to nodes in our graph`
- **See:** [app.py docs](./app_docs.md)

### `try`
- **Occurrences:** 4
- **Context:** `try:`
- **See:** [app.py docs](./app_docs.md)

### `type`
- **Occurrences:** 3
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `typeddict`
- **Occurrences:** 2
- **Context:** `from typing_extensions import TypedDict`
- **See:** [app.py docs](./app_docs.md)

### `types`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Annotated, Literal, Sequence`
- **See:** [app.py docs](./app_docs.md)

### `typing_extensions`
- **Occurrences:** 1
- **Context:** `from typing_extensions import TypedDict`
- **See:** [app.py docs](./app_docs.md)


## U

### `URL`
- **Occurrences:** 9
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `Use`
- **Occurrences:** 1
- **Context:** `# Use partial to pass tools to the agent function`
- **See:** [app.py docs](./app_docs.md)

### `underlying`
- **Occurrences:** 1
- **Context:** `Look at the input and try to reason about the underlying semantic intent / meaning. \n`
- **See:** [app.py docs](./app_docs.md)

### `updated`
- **Occurrences:** 3
- **Context:** `dict: The updated state with the agent response appended to messages`
- **See:** [app.py docs](./app_docs.md)

### `url`
- **Occurrences:** 9
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)

### `use`
- **Occurrences:** 1
- **Context:** `# Use partial to pass tools to the agent function`
- **See:** [app.py docs](./app_docs.md)

### `user`
- **Occurrences:** 3
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `the question, it will decide to retrieve using the retriever tool, or simply end.`
- **See:** [app.py docs](./app_docs.md)

### `uuid`
- **Occurrences:** 1
- **Context:** `from uuid import uuid4`
- **See:** [app.py docs](./app_docs.md)

### `uuid4`
- **Occurrences:** 2
- **Context:** `from uuid import uuid4`
- **See:** [app.py docs](./app_docs.md)

### `uuids`
- **Occurrences:** 2
- **Context:** `uuids = [str(uuid4()) for _ in range(len(doc_chunks))]`
- **See:** [app.py docs](./app_docs.md)


## V

### `validation`
- **Occurrences:** 1
- **Context:** `# LLM with tool and validation`
- **See:** [app.py docs](./app_docs.md)

### `value`
- **Occurrences:** 3
- **Context:** `for key, value in output.items():`
- **See:** [app.py docs](./app_docs.md)

### `variables`
- **Occurrences:** 1
- **Context:** `# Initialize session state variables if they don't exist`
- **See:** [app.py docs](./app_docs.md)

### `vector`
- **Occurrences:** 1
- **Context:** `# Initialize vector store`
- **See:** [app.py docs](./app_docs.md)


## W

### `WebBaseLoader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import WebBaseLoader`
- **See:** [app.py docs](./app_docs.md)

### `Weng`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `What`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `warning`
- **Occurrences:** 4
- **Context:** `st.warning("Please fill all API fields")`
- **See:** [app.py docs](./app_docs.md)

### `webbaseloader`
- **Occurrences:** 2
- **Context:** `from langchain_community.document_loaders import WebBaseLoader`
- **See:** [app.py docs](./app_docs.md)

### `weng`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `what`
- **Occurrences:** 1
- **Context:** `placeholder="e.g., What does Lilian Weng say about the types of agent memory?"`
- **See:** [app.py docs](./app_docs.md)

### `whether`
- **Occurrences:** 4
- **Context:** `Determines whether the retrieved documents are relevant to the question.`
- **See:** [app.py docs](./app_docs.md)

### `will`
- **Occurrences:** 2
- **Context:** `the question, it will decide to retrieve using the retriever tool, or simply end.`
- **See:** [app.py docs](./app_docs.md)

### `with_structured_output`
- **Occurrences:** 1
- **Context:** `llm_with_tool = model.with_structured_output(grade)`
- **See:** [app.py docs](./app_docs.md)

### `workflow`
- **Occurrences:** 11
- **Context:** `workflow = StateGraph(AgentState)`
- **See:** [app.py docs](./app_docs.md)

### `write`
- **Occurrences:** 2
- **Context:** `st.write(response)`
- **See:** [app.py docs](./app_docs.md)

### `writing`
- **Occurrences:** 1
- **Context:** `workflow.add_node("rewrite", rewrite)  # Re-writing the question`
- **See:** [app.py docs](./app_docs.md)

### `www`
- **Occurrences:** 1
- **Context:** `st.write("Built with :blue-background[LangChain] | :blue-background[LangGraph] by [Charan](https://w...`
- **See:** [app.py docs](./app_docs.md)


## Y

### `You`
- **Occurrences:** 1
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `yes`
- **Occurrences:** 3
- **Context:** `binary_score: str = Field(description="Relevance score 'yes' or 'no'")`
- **See:** [app.py docs](./app_docs.md)

### `you`
- **Occurrences:** 1
- **Context:** `template="""You are a grader assessing relevance of a retrieved document to a user question. \n`
- **See:** [app.py docs](./app_docs.md)

### `your`
- **Occurrences:** 5
- **Context:** `qdrant_host = st.text_input("Enter your Qdrant Host URL:", type="password")`
- **See:** [app.py docs](./app_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [app.py docs](./app_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [app.py docs](./app_docs.md)

