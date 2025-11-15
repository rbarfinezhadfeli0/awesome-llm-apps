# contextualai_rag_agent.py - Keywords

**File:** `rag_tutorials/contextualai_rag_agent/contextualai_rag_agent.py`

**Total Keywords:** 366


## A

### `API`
- **Occurrences:** 7
- **Context:** `st.session_state.base_url = "https://api.contextual.ai/v1"`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Agent`
- **Occurrences:** 17
- **Context:** `existing_agent_id = st.text_input("Existing Agent ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Allowed`
- **Occurrences:** 1
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Answer`
- **Occurrences:** 3
- **Context:** `answer, raw = query_agent(client, st.session_state.agent_id, query)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Any`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `App`
- **Occurrences:** 1
- **Context:** `if st.button("Reset App"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Ask`
- **Occurrences:** 2
- **Context:** `query = st.chat_input("Ask a question about your documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Attribution`
- **Occurrences:** 1
- **Context:** `st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Authorization`
- **Occurrences:** 1
- **Context:** `headers = {"Authorization": f"Bearer {api_key}"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `a_id`
- **Occurrences:** 4
- **Context:** `a_id = create_agent(client, agent_name, agent_desc, st.session_state.datastore_id)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `about`
- **Occurrences:** 1
- **Context:** `query = st.chat_input("Ask a question about your documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `accept_multiple_files`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDFs or text files", type=["pdf", "txt", "md"], accept_mul...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `agent`
- **Occurrences:** 17
- **Context:** `existing_agent_id = st.text_input("Existing Agent ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `agent_desc`
- **Occurrences:** 2
- **Context:** `agent_desc = st.text_area("Agent Description", value="RAG agent over uploaded documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `agent_id`
- **Occurrences:** 22
- **Context:** `if "agent_id" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `agent_name`
- **Occurrences:** 2
- **Context:** `agent_name = st.text_input("Agent Name", value="ContextualAI RAG Agent")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `agents`
- **Occurrences:** 5
- **Context:** `_ = client.agents.list()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `allowed`
- **Occurrences:** 1
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `allowed_exts`
- **Occurrences:** 3
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `answer`
- **Occurrences:** 3
- **Context:** `answer, raw = query_agent(client, st.session_state.agent_id, query)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `answers`
- **Occurrences:** 1
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `any`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `api`
- **Occurrences:** 7
- **Context:** `st.session_state.base_url = "https://api.contextual.ai/v1"`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `api_key`
- **Occurrences:** 7
- **Context:** `api_key = st.text_input("Contextual AI API Key", type="password")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `api_key_submitted`
- **Occurrences:** 4
- **Context:** `if "api_key_submitted" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `app`
- **Occurrences:** 1
- **Context:** `if st.button("Reset App"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `append`
- **Occurrences:** 3
- **Context:** `doc_ids.append(getattr(result, "id", ""))`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `are`
- **Occurrences:** 1
- **Context:** `st.info("Documents are ready.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ask`
- **Occurrences:** 2
- **Context:** `query = st.chat_input("Ask a question about your documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `assistant`
- **Occurrences:** 4
- **Context:** `with st.chat_message("assistant"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `attribution`
- **Occurrences:** 1
- **Context:** `st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `authorization`
- **Occurrences:** 1
- **Context:** `headers = {"Authorization": f"Bearer {api_key}"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `st.info("No retrieval info available.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `avoid`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## B

### `Base`
- **Occurrences:** 1
- **Context:** `"Base URL",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Bearer`
- **Occurrences:** 1
- **Context:** `headers = {"Authorization": f"Bearer {api_key}"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `b64decode`
- **Occurrences:** 1
- **Context:** `img_bytes = base64.b64decode(page_img_b64)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `base`
- **Occurrences:** 1
- **Context:** `"Base URL",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `base64`
- **Occurrences:** 2
- **Context:** `import base64`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `base_url`
- **Occurrences:** 13
- **Context:** `if "base_url" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `bearer`
- **Occurrences:** 1
- **Context:** `headers = {"Authorization": f"Bearer {api_key}"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `bool`
- **Occurrences:** 2
- **Context:** `def sidebar_api_form() -> bool:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `button`
- **Occurrences:** 8
- **Context:** `if st.button("Reset Setup"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `bytes`
- **Occurrences:** 1
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## C

### `Chat`
- **Occurrences:** 1
- **Context:** `if st.button("Clear Chat"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Clear`
- **Occurrences:** 3
- **Context:** `st.session_state.clear()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Contextual`
- **Occurrences:** 7
- **Context:** `from contextual import ContextualAI`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ContextualAI`
- **Occurrences:** 4
- **Context:** `from contextual import ContextualAI`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Create`
- **Occurrences:** 11
- **Context:** `ds = client.datastores.create(name=name)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Created`
- **Occurrences:** 2
- **Context:** `st.success(f"Created datastore: {ds_id}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Credential`
- **Occurrences:** 1
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Credentials`
- **Occurrences:** 1
- **Context:** `st.success("Credentials verified!")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Custom`
- **Occurrences:** 1
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `caption`
- **Occurrences:** 2
- **Context:** `st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `chat`
- **Occurrences:** 1
- **Context:** `if st.button("Clear Chat"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `chat_history`
- **Occurrences:** 8
- **Context:** `if "chat_history" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `chat_input`
- **Occurrences:** 1
- **Context:** `query = st.chat_input("Ask a question about your documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `chat_message`
- **Occurrences:** 3
- **Context:** `with st.chat_message(message["role"]):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `checkbox`
- **Occurrences:** 1
- **Context:** `if st.checkbox("Show Retrieval Info", value=False):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `clean`
- **Occurrences:** 1
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `clear`
- **Occurrences:** 3
- **Context:** `st.session_state.clear()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `client`
- **Occurrences:** 25
- **Context:** `client = ContextualAI(api_key=api_key, base_url=base_url)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `code`
- **Occurrences:** 1
- **Context:** `st.code(str(result), language="json")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `col1`
- **Occurrences:** 2
- **Context:** `col1, col2 = st.columns(2)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `col2`
- **Occurrences:** 2
- **Context:** `col1, col2 = st.columns(2)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `columns`
- **Occurrences:** 1
- **Context:** `col1, col2 = st.columns(2)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `content`
- **Occurrences:** 13
- **Context:** `for content, fname in zip(files, filenames):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `content_id`
- **Occurrences:** 2
- **Context:** `first_content_id = getattr(retrieval_contents[0], "content_id", None)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `content_ids`
- **Occurrences:** 1
- **Context:** `ret_result = client.agents.query.retrieval_info(message_id=message_id, agent_id=agent_id, content_id...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `content_metadatas`
- **Occurrences:** 1
- **Context:** `metadatas = getattr(ret_result, "content_metadatas", [])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `contents`
- **Occurrences:** 2
- **Context:** `contents = [f.getvalue() for f in uploaded_files]`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `contextual`
- **Occurrences:** 7
- **Context:** `from contextual import ContextualAI`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `contextual_api_form`
- **Occurrences:** 1
- **Context:** `with st.form("contextual_api_form"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `contextual_api_key`
- **Occurrences:** 6
- **Context:** `if "contextual_api_key" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `contextualai`
- **Occurrences:** 4
- **Context:** `from contextual import ContextualAI`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `contextualai_rag_datastore`
- **Occurrences:** 1
- **Context:** `default_name = "contextualai_rag_datastore"`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `continue`
- **Occurrences:** 2
- **Context:** `continue`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `create`
- **Occurrences:** 11
- **Context:** `ds = client.datastores.create(name=name)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `create_agent`
- **Occurrences:** 2
- **Context:** `def create_agent(client, name: str, description: str, datastore_id: str) -> Optional[str]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `create_datastore`
- **Occurrences:** 2
- **Context:** `def create_datastore(client, name: str) -> Optional[str]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `created`
- **Occurrences:** 2
- **Context:** `st.success(f"Created datastore: {ds_id}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `credential`
- **Occurrences:** 1
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `credentials`
- **Occurrences:** 1
- **Context:** `st.success("Credentials verified!")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `custom`
- **Occurrences:** 1
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `custom_metadata`
- **Occurrences:** 1
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## D

### `Datastore`
- **Occurrences:** 7
- **Context:** `existing_datastore_id = st.text_input("Existing Datastore ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Debug`
- **Occurrences:** 1
- **Context:** `with st.expander("Debug & Evaluation", expanded=False):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Description`
- **Occurrences:** 4
- **Context:** `def create_agent(client, name: str, description: str, datastore_id: str) -> Optional[str]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Documents`
- **Occurrences:** 9
- **Context:** `result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Does`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `datastore`
- **Occurrences:** 7
- **Context:** `existing_datastore_id = st.text_input("Existing Datastore ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `datastore_id`
- **Occurrences:** 18
- **Context:** `if "datastore_id" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `datastore_ids`
- **Occurrences:** 1
- **Context:** `agent = client.agents.create(name=name, description=description, datastore_ids=[datastore_id])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `datastores`
- **Occurrences:** 4
- **Context:** `ds = client.datastores.create(name=name)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `debug`
- **Occurrences:** 1
- **Context:** `with st.expander("Debug & Evaluation", expanded=False):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `def init_session_state() -> None:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `default_name`
- **Occurrences:** 2
- **Context:** `default_name = "contextualai_rag_datastore"`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `description`
- **Occurrences:** 4
- **Context:** `def create_agent(client, name: str, description: str, datastore_id: str) -> Optional[str]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `divider`
- **Occurrences:** 2
- **Context:** `st.divider()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `doc`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `doc_ids`
- **Occurrences:** 3
- **Context:** `doc_ids: List[str] = []`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `docs`
- **Occurrences:** 2
- **Context:** `docs = resp.json().get("documents", [])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `document`
- **Occurrences:** 1
- **Context:** `st.success(f"Uploaded {len(ids)} document(s)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `documents`
- **Occurrences:** 9
- **Context:** `result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `docx`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `does`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ds_id`
- **Occurrences:** 4
- **Context:** `ds_id = create_datastore(client, ds_name)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ds_name`
- **Occurrences:** 2
- **Context:** `ds_name = st.text_input("Datastore Name", value=default_name)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## E

### `Error`
- **Occurrences:** 11
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Evaluate`
- **Occurrences:** 3
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Evaluation`
- **Occurrences:** 4
- **Context:** `st.subheader("Evaluation Result")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Exception`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Existing`
- **Occurrences:** 2
- **Context:** `existing_agent_id = st.text_input("Existing Agent ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif st.session_state.agent_id:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ensure_client`
- **Occurrences:** 2
- **Context:** `def ensure_client():`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `enter`
- **Occurrences:** 1
- **Context:** `st.info("Please enter your Contextual AI API key in the sidebar to continue.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `error`
- **Occurrences:** 11
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `evaluate`
- **Occurrences:** 3
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `evaluate_with_lmunit`
- **Occurrences:** 2
- **Context:** `def evaluate_with_lmunit(client, query: str, response_text: str, unit_test: str):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `evaluation`
- **Occurrences:** 4
- **Context:** `st.subheader("Evaluation Result")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `except`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `exception`
- **Occurrences:** 11
- **Context:** `except Exception as e:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `existing`
- **Occurrences:** 2
- **Context:** `existing_agent_id = st.text_input("Existing Agent ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `existing_agent_id`
- **Occurrences:** 2
- **Context:** `existing_agent_id = st.text_input("Existing Agent ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `existing_datastore_id`
- **Occurrences:** 2
- **Context:** `existing_datastore_id = st.text_input("Existing Datastore ID (optional)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `expanded`
- **Occurrences:** 4
- **Context:** `with st.expander("1) Create or Select Datastore", expanded=True):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `expander`
- **Occurrences:** 5
- **Context:** `with st.expander("1) Create or Select Datastore", expanded=True):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ext`
- **Occurrences:** 3
- **Context:** `ext = os.path.splitext(fname)[1].lower()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `extension`
- **Occurrences:** 1
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## F

### `Failed`
- **Occurrences:** 7
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `failed`
- **Occurrences:** 7
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `field1`
- **Occurrences:** 1
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `file`
- **Occurrences:** 3
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `file_uploader`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDFs or text files", type=["pdf", "txt", "md"], accept_mul...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `filenames`
- **Occurrences:** 2
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `files`
- **Occurrences:** 3
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `first`
- **Occurrences:** 2
- **Context:** `st.error("Please create or select an agent first.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `first_content_id`
- **Occurrences:** 3
- **Context:** `first_content_id = getattr(retrieval_contents[0], "content_id", None)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `float`
- **Occurrences:** 1
- **Context:** `def wait_until_documents_ready(api_key: str, datastore_id: str, base_url: str, max_checks: int = 30,...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `fname`
- **Occurrences:** 4
- **Context:** `for content, fname in zip(files, filenames):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `form`
- **Occurrences:** 1
- **Context:** `with st.form("contextual_api_form"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `form_submit_button`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Save & Verify"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `st.info("No content metadatas found.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## G

### `get`
- **Occurrences:** 4
- **Context:** `if not st.session_state.get("contextual_api_key"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `getattr`
- **Occurrences:** 9
- **Context:** `return getattr(ds, "id", None)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `getvalue`
- **Occurrences:** 1
- **Context:** `contents = [f.getvalue() for f in uploaded_files]`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## H

### `hasattr`
- **Occurrences:** 4
- **Context:** `if hasattr(resp, "content"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `header`
- **Occurrences:** 1
- **Context:** `st.header("API & Resource Setup")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `headers`
- **Occurrences:** 3
- **Context:** `headers = {"Authorization": f"Bearer {api_key}"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `height`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `help`
- **Occurrences:** 1
- **Context:** `help="Include /v1 (e.g., https://api.contextual.ai/v1)",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `htm`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `html`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `https`
- **Occurrences:** 2
- **Context:** `st.session_state.base_url = "https://api.contextual.ai/v1"`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## I

### `Include`
- **Occurrences:** 1
- **Context:** `help="Include /v1 (e.g., https://api.contextual.ai/v1)",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Info`
- **Occurrences:** 12
- **Context:** `st.info("No retrieval info available.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Ingest`
- **Occurrences:** 3
- **Context:** `result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Invalid`
- **Occurrences:** 1
- **Context:** `st.error(f"Invalid metadata JSON: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ids`
- **Occurrences:** 3
- **Context:** `ids = upload_documents(client, st.session_state.datastore_id, contents, names, parsed_metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `image`
- **Occurrences:** 2
- **Context:** `st.info("No page image provided in metadata.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `img_bytes`
- **Occurrences:** 2
- **Context:** `img_bytes = base64.b64decode(page_img_b64)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `help="Include /v1 (e.g., https://api.contextual.ai/v1)",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `info`
- **Occurrences:** 12
- **Context:** `st.info("No retrieval info available.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `information`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ingest`
- **Occurrences:** 3
- **Context:** `result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `init_session_state`
- **Occurrences:** 2
- **Context:** `def init_session_state() -> None:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `inspect`
- **Occurrences:** 1
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `int`
- **Occurrences:** 1
- **Context:** `def wait_until_documents_ready(api_key: str, datastore_id: str, base_url: str, max_checks: int = 30,...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `interval_sec`
- **Occurrences:** 3
- **Context:** `def wait_until_documents_ready(api_key: str, datastore_id: str, base_url: str, max_checks: int = 30,...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `invalid`
- **Occurrences:** 1
- **Context:** `st.error(f"Invalid metadata JSON: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## J

### `JSON`
- **Occurrences:** 6
- **Context:** `import json`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `json`
- **Occurrences:** 6
- **Context:** `import json`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## K

### `Key`
- **Occurrences:** 3
- **Context:** `api_key = st.text_input("Contextual AI API Key", type="password")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `keep`
- **Occurrences:** 1
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `key`
- **Occurrences:** 3
- **Context:** `api_key = st.text_input("Contextual AI API Key", type="password")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## L

### `LMUnit`
- **Occurrences:** 4
- **Context:** `result = client.lmunit.create(query=query, response=response_text, unit_test=unit_test)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Last`
- **Occurrences:** 1
- **Context:** `if st.button("Evaluate Last Answer with LMUnit"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `List`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `language`
- **Occurrences:** 1
- **Context:** `st.code(str(result), language="json")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `last`
- **Occurrences:** 1
- **Context:** `if st.button("Evaluate Last Answer with LMUnit"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `last_assistant_msgs`
- **Occurrences:** 3
- **Context:** `last_assistant_msgs = [m for m in st.session_state.chat_history if m["role"] == "assistant"]`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `last_msg`
- **Occurrences:** 3
- **Context:** `last_msg = resp.messages[-1]`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `last_raw_response`
- **Occurrences:** 5
- **Context:** `if "last_raw_response" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `last_user_query`
- **Occurrences:** 6
- **Context:** `if "last_user_query" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `st.success(f"Uploaded {len(ids)} document(s)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `list`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `lmunit`
- **Occurrences:** 4
- **Context:** `result = client.lmunit.create(query=query, response=response_text, unit_test=unit_test)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `st.error(f"Failed to load retrieval info: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `loads`
- **Occurrences:** 1
- **Context:** `parsed_metadata = json.loads(metadata_json)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `ext = os.path.splitext(fname)[1].lower()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## M

### `Metadata`
- **Occurrences:** 9
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Missing`
- **Occurrences:** 1
- **Context:** `st.info("Missing content_id in retrieval metadata.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `markdown`
- **Occurrences:** 4
- **Context:** `st.markdown(message["content"])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `max_checks`
- **Occurrences:** 2
- **Context:** `def wait_until_documents_ready(api_key: str, datastore_id: str, base_url: str, max_checks: int = 30,...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `message`
- **Occurrences:** 6
- **Context:** `if hasattr(resp, "message") and hasattr(resp.message, "content"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `message_id`
- **Occurrences:** 5
- **Context:** `message_id = getattr(raw_response, "message_id", None)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `messages`
- **Occurrences:** 4
- **Context:** `resp = client.agents.query.create(agent_id=agent_id, messages=[{"role": "user", "content": query}])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `metadata`
- **Occurrences:** 9
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `metadata_json`
- **Occurrences:** 3
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `metadatas`
- **Occurrences:** 4
- **Context:** `metadatas = getattr(ret_result, "content_metadatas", [])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `mhtml`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `missing`
- **Occurrences:** 1
- **Context:** `st.info("Missing content_id in retrieval metadata.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## N

### `Name`
- **Occurrences:** 10
- **Context:** `def create_datastore(client, name: str) -> Optional[str]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `NamedTemporaryFile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `name`
- **Occurrences:** 10
- **Context:** `def create_datastore(client, name: str) -> Optional[str]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `namedtemporaryfile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `names`
- **Occurrences:** 2
- **Context:** `names = [f.name for f in uploaded_files]`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `new`
- **Occurrences:** 1
- **Context:** `system_prompt_val = st.text_area("System Prompt", value="", placeholder="Paste a new system prompt t...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `not`
- **Occurrences:** 22
- **Context:** `if "api_key_submitted" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## O

### `Optional`
- **Occurrences:** 7
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `object`
- **Occurrences:** 1
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `open`
- **Occurrences:** 1
- **Context:** `with open(tmp_path, "rb") as f:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `optional`
- **Occurrences:** 7
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `over`
- **Occurrences:** 1
- **Context:** `agent_desc = st.text_area("Agent Description", value="RAG agent over uploaded documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## P

### `PDFs`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDFs or text files", type=["pdf", "txt", "md"], accept_mul...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Page`
- **Occurrences:** 2
- **Context:** `st.info("No page image provided in metadata.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Paste`
- **Occurrences:** 1
- **Context:** `system_prompt_val = st.text_area("System Prompt", value="", placeholder="Paste a new system prompt t...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Please`
- **Occurrences:** 2
- **Context:** `st.info("Please enter your Contextual AI API key in the sidebar to continue.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Prompt`
- **Occurrences:** 5
- **Context:** `st.error(f"Failed to update system prompt: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `page`
- **Occurrences:** 2
- **Context:** `st.info("No page image provided in metadata.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `page_img`
- **Occurrences:** 1
- **Context:** `page_img_b64 = getattr(metadatas[0], "page_img", None)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `page_img_b64`
- **Occurrences:** 3
- **Context:** `page_img_b64 = getattr(metadatas[0], "page_img", None)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `parsed_metadata`
- **Occurrences:** 4
- **Context:** `parsed_metadata = None`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `password`
- **Occurrences:** 1
- **Context:** `api_key = st.text_input("Contextual AI API Key", type="password")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `paste`
- **Occurrences:** 1
- **Context:** `system_prompt_val = st.text_area("System Prompt", value="", placeholder="Paste a new system prompt t...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `path`
- **Occurrences:** 1
- **Context:** `ext = os.path.splitext(fname)[1].lower()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `pdf`
- **Occurrences:** 2
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `pdfs`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDFs or text files", type=["pdf", "txt", "md"], accept_mul...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `pending`
- **Occurrences:** 1
- **Context:** `if not any(d.get("status") in ("processing", "pending") for d in docs):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `placeholder`
- **Occurrences:** 2
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `please`
- **Occurrences:** 2
- **Context:** `st.info("Please enter your Contextual AI API key in the sidebar to continue.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `post_process_answer`
- **Occurrences:** 2
- **Context:** `def post_process_answer(text: str) -> str:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ppt`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `pptx`
- **Occurrences:** 1
- **Context:** `ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `processed`
- **Occurrences:** 3
- **Context:** `processed = post_process_answer(answer)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `processed_file`
- **Occurrences:** 2
- **Context:** `if "processed_file" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `if not any(d.get("status") in ("processing", "pending") for d in docs):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `prompt`
- **Occurrences:** 5
- **Context:** `st.error(f"Failed to update system prompt: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `provided`
- **Occurrences:** 2
- **Context:** `raise ValueError("Contextual AI API key not provided")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## Q

### `query`
- **Occurrences:** 13
- **Context:** `def query_agent(client, agent_id: str, query: str) -> Tuple[str, Any]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `query_agent`
- **Occurrences:** 2
- **Context:** `def query_agent(client, agent_id: str, query: str) -> Tuple[str, Any]:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `querying`
- **Occurrences:** 1
- **Context:** `return f"Error querying agent: {e}", None`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `question`
- **Occurrences:** 2
- **Context:** `query = st.chat_input("Ask a question about your documents")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## R

### `RAG`
- **Occurrences:** 3
- **Context:** `st.title("Contextual AI RAG Agent")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Removed`
- **Occurrences:** 1
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Reset`
- **Occurrences:** 2
- **Context:** `if st.button("Reset Setup"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Resource`
- **Occurrences:** 1
- **Context:** `st.header("API & Resource Setup")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Result`
- **Occurrences:** 6
- **Context:** `result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Retrieval`
- **Occurrences:** 5
- **Context:** `st.info("No retrieval info available.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `rag`
- **Occurrences:** 3
- **Context:** `st.title("Contextual AI RAG Agent")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `raise`
- **Occurrences:** 1
- **Context:** `raise ValueError("Contextual AI API key not provided")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `range`
- **Occurrences:** 1
- **Context:** `for _ in range(max_checks):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `raw`
- **Occurrences:** 3
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `raw_response`
- **Occurrences:** 4
- **Context:** `def show_retrieval_info(client, raw_response, agent_id: str) -> None:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ready`
- **Occurrences:** 1
- **Context:** `st.info("Documents are ready.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `removed`
- **Occurrences:** 1
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `rendering`
- **Occurrences:** 1
- **Context:** `# Removed raw object rendering to keep UI clean`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `text = text.replace("• ", "\n- ")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `requests`
- **Occurrences:** 2
- **Context:** `import requests`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `rerun`
- **Occurrences:** 4
- **Context:** `st.rerun()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `reset`
- **Occurrences:** 2
- **Context:** `if st.button("Reset Setup"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `resource`
- **Occurrences:** 1
- **Context:** `st.header("API & Resource Setup")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `resp`
- **Occurrences:** 17
- **Context:** `resp = requests.get(url, headers=headers, timeout=30)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `response`
- **Occurrences:** 3
- **Context:** `result = client.lmunit.create(query=query, response=response_text, unit_test=unit_test)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `response_text`
- **Occurrences:** 2
- **Context:** `def evaluate_with_lmunit(client, query: str, response_text: str, unit_test: str):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `result`
- **Occurrences:** 6
- **Context:** `result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `ret_result`
- **Occurrences:** 2
- **Context:** `ret_result = client.agents.query.retrieval_info(message_id=message_id, agent_id=agent_id, content_id...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `retrieval`
- **Occurrences:** 5
- **Context:** `st.info("No retrieval info available.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `retrieval_contents`
- **Occurrences:** 4
- **Context:** `retrieval_contents = getattr(raw_response, "retrieval_contents", [])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `retrieval_info`
- **Occurrences:** 1
- **Context:** `ret_result = client.agents.query.retrieval_info(message_id=message_id, agent_id=agent_id, content_id...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `retrievals`
- **Occurrences:** 1
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `returned`
- **Occurrences:** 1
- **Context:** `st.info("No retrieval metadata returned.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `role`
- **Occurrences:** 5
- **Context:** `resp = client.agents.query.create(agent_id=agent_id, messages=[{"role": "user", "content": query}])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `rstrip`
- **Occurrences:** 1
- **Context:** `url = f"{base_url.rstrip('/')}/datastores/{datastore_id}/documents"`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `rubric`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `st.info("Ask a question first to run an evaluation.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## S

### `Save`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Save & Verify"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Select`
- **Occurrences:** 3
- **Context:** `with st.expander("1) Create or Select Datastore", expanded=True):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Settings`
- **Occurrences:** 1
- **Context:** `with st.expander("4) Agent Settings (Optional)"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Setup`
- **Occurrences:** 2
- **Context:** `st.header("API & Resource Setup")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Show`
- **Occurrences:** 1
- **Context:** `if st.checkbox("Show Retrieval Info", value=False):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `System`
- **Occurrences:** 5
- **Context:** `st.error(f"Failed to update system prompt: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `save`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Save & Verify"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `select`
- **Occurrences:** 3
- **Context:** `with st.expander("1) Create or Select Datastore", expanded=True):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `session_state`
- **Occurrences:** 63
- **Context:** `if "api_key_submitted" not in st.session_state:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `settings`
- **Occurrences:** 1
- **Context:** `with st.expander("4) Agent Settings (Optional)"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `setup`
- **Occurrences:** 2
- **Context:** `st.header("API & Resource Setup")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `show`
- **Occurrences:** 1
- **Context:** `if st.checkbox("Show Retrieval Info", value=False):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `show_retrieval_info`
- **Occurrences:** 2
- **Context:** `def show_retrieval_info(client, raw_response, agent_id: str) -> None:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `sidebar`
- **Occurrences:** 3
- **Context:** `with st.sidebar:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `sidebar_api_form`
- **Occurrences:** 2
- **Context:** `def sidebar_api_form() -> bool:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `sleep`
- **Occurrences:** 2
- **Context:** `time.sleep(interval_sec)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `sorted`
- **Occurrences:** 1
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `splitext`
- **Occurrences:** 1
- **Context:** `ext = os.path.splitext(fname)[1].lower()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `status`
- **Occurrences:** 1
- **Context:** `if not any(d.get("status") in ("processing", "pending") for d in docs):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `status_code`
- **Occurrences:** 1
- **Context:** `if resp.status_code == 200:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `stop`
- **Occurrences:** 1
- **Context:** `st.stop()`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `str`
- **Occurrences:** 28
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `streamlit`
- **Occurrences:** 1
- **Context:** `import streamlit as st`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `strip`
- **Occurrences:** 3
- **Context:** `if metadata_json.strip():`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `sub`
- **Occurrences:** 1
- **Context:** `text = re.sub(r"\(\s*\)", "", text)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `subheader`
- **Occurrences:** 1
- **Context:** `st.subheader("Evaluation Result")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `success`
- **Occurrences:** 8
- **Context:** `st.success("API verified")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `suffix`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `system`
- **Occurrences:** 5
- **Context:** `st.error(f"Failed to update system prompt: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `system_prompt`
- **Occurrences:** 3
- **Context:** `def update_agent_prompt(client, agent_id: str, system_prompt: str) -> bool:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `system_prompt_val`
- **Occurrences:** 3
- **Context:** `system_prompt_val = st.text_area("System Prompt", value="", placeholder="Paste a new system prompt t...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## T

### `Tools`
- **Occurrences:** 1
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Top`
- **Occurrences:** 1
- **Context:** `st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Tuple`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `tempfile`
- **Occurrences:** 2
- **Context:** `import tempfile`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `test`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `text`
- **Occurrences:** 7
- **Context:** `def post_process_answer(text: str) -> str:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `text_area`
- **Occurrences:** 4
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `text_input`
- **Occurrences:** 6
- **Context:** `api_key = st.text_input("Contextual AI API Key", type="password")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `time`
- **Occurrences:** 3
- **Context:** `import time`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `timeout`
- **Occurrences:** 1
- **Context:** `resp = requests.get(url, headers=headers, timeout=30)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `title`
- **Occurrences:** 1
- **Context:** `st.title("Contextual AI RAG Agent")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `tmp`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `tmp_path`
- **Occurrences:** 3
- **Context:** `tmp_path = tmp.name`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `tools`
- **Occurrences:** 1
- **Context:** `st.caption("Tools to inspect retrievals and evaluate answers")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `top`
- **Occurrences:** 1
- **Context:** `st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `try`
- **Occurrences:** 11
- **Context:** `try:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `tuple`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `txt`
- **Occurrences:** 1
- **Context:** `uploaded_files = st.file_uploader("Upload PDFs or text files", type=["pdf", "txt", "md"], accept_mul...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `type`
- **Occurrences:** 2
- **Context:** `api_key = st.text_input("Contextual AI API Key", type="password")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Tuple, Any`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## U

### `URL`
- **Occurrences:** 3
- **Context:** `"Base URL",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Unsupported`
- **Occurrences:** 1
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Update`
- **Occurrences:** 4
- **Context:** `client.agents.update(agent_id=agent_id, system_prompt=system_prompt)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Upload`
- **Occurrences:** 3
- **Context:** `st.error(f"Failed to upload {fname}: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Uploaded`
- **Occurrences:** 2
- **Context:** `st.success(f"Uploaded {len(ids)} document(s)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Using`
- **Occurrences:** 2
- **Context:** `st.success(f"Using Datastore: {st.session_state.datastore_id}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `unit`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `unit_test`
- **Occurrences:** 5
- **Context:** `def evaluate_with_lmunit(client, query: str, response_text: str, unit_test: str):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `unlink`
- **Occurrences:** 1
- **Context:** `os.unlink(tmp_path)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `unnecessary`
- **Occurrences:** 1
- **Context:** `unit_test = st.text_area("LMUnit rubric / unit test", value="Does the response avoid unnecessary inf...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `unsupported`
- **Occurrences:** 1
- **Context:** `st.error(f"Unsupported file extension for {fname}. Allowed: {sorted(ALLOWED_EXTS)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `update`
- **Occurrences:** 4
- **Context:** `client.agents.update(agent_id=agent_id, system_prompt=system_prompt)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `update_agent_prompt`
- **Occurrences:** 2
- **Context:** `def update_agent_prompt(client, agent_id: str, system_prompt: str) -> bool:`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `updated`
- **Occurrences:** 1
- **Context:** `st.success("System prompt updated.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `upload`
- **Occurrences:** 3
- **Context:** `st.error(f"Failed to upload {fname}: {e}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `upload_documents`
- **Occurrences:** 2
- **Context:** `def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: ...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `uploaded`
- **Occurrences:** 2
- **Context:** `st.success(f"Uploaded {len(ids)} document(s)")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `uploaded_files`
- **Occurrences:** 4
- **Context:** `uploaded_files = st.file_uploader("Upload PDFs or text files", type=["pdf", "txt", "md"], accept_mul...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `"Base URL",`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `use_container_width`
- **Occurrences:** 1
- **Context:** `st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `user`
- **Occurrences:** 3
- **Context:** `resp = client.agents.query.create(agent_id=agent_id, messages=[{"role": "user", "content": query}])`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `using`
- **Occurrences:** 2
- **Context:** `st.success(f"Using Datastore: {st.session_state.datastore_id}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## V

### `ValueError`
- **Occurrences:** 1
- **Context:** `raise ValueError("Contextual AI API key not provided")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `Verify`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Save & Verify"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `value`
- **Occurrences:** 8
- **Context:** `value=st.session_state.base_url,`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `value1`
- **Occurrences:** 1
- **Context:** `metadata_json = st.text_area("Custom Metadata (JSON)", value="", placeholder='{"custom_metadata": {"...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `valueerror`
- **Occurrences:** 1
- **Context:** `raise ValueError("Contextual AI API key not provided")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `verification`
- **Occurrences:** 1
- **Context:** `st.error(f"Credential verification failed: {str(e)}")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `verified`
- **Occurrences:** 2
- **Context:** `st.success("API verified")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `verify`
- **Occurrences:** 1
- **Context:** `if st.form_submit_button("Save & Verify"):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## W

### `wait_until_documents_ready`
- **Occurrences:** 2
- **Context:** `def wait_until_documents_ready(api_key: str, datastore_id: str, base_url: str, max_checks: int = 30,...`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `write`
- **Occurrences:** 1
- **Context:** `tmp.write(content)`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## Y

### `yet`
- **Occurrences:** 1
- **Context:** `st.info("No assistant response to evaluate yet.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

### `your`
- **Occurrences:** 3
- **Context:** `st.info("Please enter your Contextual AI API key in the sidebar to continue.")`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)


## Z

### `zip`
- **Occurrences:** 1
- **Context:** `for content, fname in zip(files, filenames):`
- **See:** [contextualai_rag_agent.py docs](./contextualai_rag_agent_docs.md)

