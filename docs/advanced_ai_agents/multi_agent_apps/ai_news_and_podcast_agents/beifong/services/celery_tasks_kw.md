# celery_tasks.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/celery_tasks.py`

**Total Keywords:** 123


## A

### `Agent`
- **Occurrences:** 3
- **Context:** `from agno.agent import Agent`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `add_history_to_messages`
- **Occurrences:** 1
- **Context:** `add_history_to_messages=True,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `add_state_in_messages`
- **Occurrences:** 1
- **Context:** `add_state_in_messages=True,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `again`
- **Occurrences:** 1
- **Context:** `"response": f"I'm sorry, I encountered an error: {str(e)}. Please try again.",`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agent`
- **Occurrences:** 3
- **Context:** `from agno.agent import Agent`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agent_chat`
- **Occurrences:** 2
- **Context:** `def agent_chat(self, session_id, message):`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agent_config_v2`
- **Occurrences:** 1
- **Context:** `from db.agent_config_v2 import (`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agent_description`
- **Occurrences:** 2
- **Context:** `AGENT_DESCRIPTION,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agent_instructions`
- **Occurrences:** 2
- **Context:** `AGENT_INSTRUCTIONS,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agent_model`
- **Occurrences:** 2
- **Context:** `AGENT_MODEL,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agents`
- **Occurrences:** 5
- **Context:** `from agents.search_agent import search_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agents.audio_generate_agent`
- **Occurrences:** 1
- **Context:** `from agents.audio_generate_agent import audio_generate_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agents.image_generate_agent`
- **Occurrences:** 1
- **Context:** `from agents.image_generate_agent import image_generation_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agents.scrape_agent`
- **Occurrences:** 1
- **Context:** `from agents.scrape_agent import scrape_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agents.script_agent`
- **Occurrences:** 1
- **Context:** `from agents.script_agent import podcast_script_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agents.search_agent`
- **Occurrences:** 1
- **Context:** `from agents.search_agent import search_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agno`
- **Occurrences:** 3
- **Context:** `from agno.agent import Agent`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agno.agent`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agno.models.openai`
- **Occurrences:** 1
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `agno.storage.sqlite`
- **Occurrences:** 1
- **Context:** `from agno.storage.sqlite import SqliteStorage`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `api_key`
- **Occurrences:** 1
- **Context:** `model=OpenAIChat(id=AGENT_MODEL, api_key=os.getenv("OPENAI_API_KEY")),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `app`
- **Occurrences:** 2
- **Context:** `from services.celery_app import app, SessionLockedTask`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `audio_generate_agent`
- **Occurrences:** 1
- **Context:** `from agents.audio_generate_agent import audio_generate_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `audio_generate_agent_run`
- **Occurrences:** 2
- **Context:** `from agents.audio_generate_agent import audio_generate_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## B

### `base`
- **Occurrences:** 1
- **Context:** `@app.task(bind=True, max_retries=0, base=SessionLockedTask)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `bind`
- **Occurrences:** 1
- **Context:** `@app.task(bind=True, max_retries=0, base=SessionLockedTask)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## C

### `celery_app`
- **Occurrences:** 1
- **Context:** `from services.celery_app import app, SessionLockedTask`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from db.config import get_agent_session_db_path`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `"response": response.content,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## D

### `db.agent_config_v2`
- **Occurrences:** 1
- **Context:** `from db.agent_config_v2 import (`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_agent_session_db_path`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `db_file`
- **Occurrences:** 5
- **Context:** `db_file = get_agent_session_db_path()`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `def`
- **Occurrences:** 1
- **Context:** `def agent_chat(self, session_id, message):`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `description=AGENT_DESCRIPTION,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `dirname`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_file), exist_ok=True)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `dumps`
- **Occurrences:** 1
- **Context:** `"session_state": json.dumps(session_state),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## E

### `Error`
- **Occurrences:** 3
- **Context:** `print(f"Error in agent_chat for session {session_id}: {str(e)}")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `Exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `"response": f"I'm sorry, I encountered an error: {str(e)}. Please try again.",`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `error`
- **Occurrences:** 3
- **Context:** `print(f"Error in agent_chat for session {session_id}: {str(e)}")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `exist_ok`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_file), exist_ok=True)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## G

### `generated`
- **Occurrences:** 1
- **Context:** `print(f"Response generated for session {session_id}")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `get`
- **Occurrences:** 3
- **Context:** `session_state = SessionService.get_session(session_id).get("state", INITIAL_SESSION_STATE)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `get_agent_session_db_path`
- **Occurrences:** 3
- **Context:** `from db.config import get_agent_session_db_path`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `get_session`
- **Occurrences:** 2
- **Context:** `session_state = SessionService.get_session(session_id).get("state", INITIAL_SESSION_STATE)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `getenv`
- **Occurrences:** 1
- **Context:** `model=OpenAIChat(id=AGENT_MODEL, api_key=os.getenv("OPENAI_API_KEY")),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## I

### `image_generate_agent`
- **Occurrences:** 1
- **Context:** `from agents.image_generate_agent import image_generation_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `image_generation_agent_run`
- **Occurrences:** 2
- **Context:** `from agents.image_generate_agent import image_generation_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `initial_session_state`
- **Occurrences:** 3
- **Context:** `INITIAL_SESSION_STATE,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `instructions`
- **Occurrences:** 1
- **Context:** `instructions=AGENT_INSTRUCTIONS,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `internal_session_service`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `is_processing`
- **Occurrences:** 2
- **Context:** `"is_processing": False,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## J

### `json`
- **Occurrences:** 2
- **Context:** `import json`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## L

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## M

### `makedirs`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_file), exist_ok=True)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `mark_session_finished`
- **Occurrences:** 2
- **Context:** `from tools.session_state_manager import update_language, update_chat_title, mark_session_finished`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `markdown`
- **Occurrences:** 1
- **Context:** `markdown=True,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `max_retries`
- **Occurrences:** 1
- **Context:** `@app.task(bind=True, max_retries=0, base=SessionLockedTask)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `message`
- **Occurrences:** 4
- **Context:** `def agent_chat(self, session_id, message):`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `model`
- **Occurrences:** 1
- **Context:** `model=OpenAIChat(id=AGENT_MODEL, api_key=os.getenv("OPENAI_API_KEY")),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## N

### `num_history_runs`
- **Occurrences:** 1
- **Context:** `num_history_runs=30,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## O

### `OpenAIChat`
- **Occurrences:** 2
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `openai`
- **Occurrences:** 1
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `openai_api_key`
- **Occurrences:** 1
- **Context:** `model=OpenAIChat(id=AGENT_MODEL, api_key=os.getenv("OPENAI_API_KEY")),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `openaichat`
- **Occurrences:** 2
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## P

### `Please`
- **Occurrences:** 1
- **Context:** `"response": f"I'm sorry, I encountered an error: {str(e)}. Please try again.",`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `Processing`
- **Occurrences:** 1
- **Context:** `print(f"Processing message for session {session_id}: {message[:50]}...")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `path`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(db_file), exist_ok=True)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `please`
- **Occurrences:** 1
- **Context:** `"response": f"I'm sorry, I encountered an error: {str(e)}. Please try again.",`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `podcast_script_agent_run`
- **Occurrences:** 2
- **Context:** `from agents.script_agent import podcast_script_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `podcast_sessions`
- **Occurrences:** 1
- **Context:** `storage=SqliteStorage(table_name="podcast_sessions", db_file=db_file),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `print`
- **Occurrences:** 3
- **Context:** `print(f"Processing message for session {session_id}: {message[:50]}...")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `process_type`
- **Occurrences:** 2
- **Context:** `"process_type": None,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `print(f"Processing message for session {session_id}: {message[:50]}...")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## R

### `Response`
- **Occurrences:** 5
- **Context:** `response = _agent.run(message, session_id=session_id)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `read_chat_history`
- **Occurrences:** 1
- **Context:** `read_chat_history=True,`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `response`
- **Occurrences:** 5
- **Context:** `response = _agent.run(message, session_id=session_id)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `response = _agent.run(message, session_id=session_id)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## S

### `SessionLockedTask`
- **Occurrences:** 2
- **Context:** `from services.celery_app import app, SessionLockedTask`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `SessionService`
- **Occurrences:** 3
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `SqliteStorage`
- **Occurrences:** 2
- **Context:** `from agno.storage.sqlite import SqliteStorage`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `scrape_agent`
- **Occurrences:** 1
- **Context:** `from agents.scrape_agent import scrape_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `scrape_agent_run`
- **Occurrences:** 2
- **Context:** `from agents.scrape_agent import scrape_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `script_agent`
- **Occurrences:** 1
- **Context:** `from agents.script_agent import podcast_script_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `search_agent`
- **Occurrences:** 1
- **Context:** `from agents.search_agent import search_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `search_agent_run`
- **Occurrences:** 2
- **Context:** `from agents.search_agent import search_agent_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `self`
- **Occurrences:** 1
- **Context:** `def agent_chat(self, session_id, message):`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `services`
- **Occurrences:** 2
- **Context:** `from services.celery_app import app, SessionLockedTask`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `services.celery_app`
- **Occurrences:** 1
- **Context:** `from services.celery_app import app, SessionLockedTask`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `services.internal_session_service`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `session`
- **Occurrences:** 3
- **Context:** `print(f"Processing message for session {session_id}: {message[:50]}...")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `session_id`
- **Occurrences:** 16
- **Context:** `def agent_chat(self, session_id, message):`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `session_state`
- **Occurrences:** 8
- **Context:** `session_state = SessionService.get_session(session_id).get("state", INITIAL_SESSION_STATE)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `session_state_manager`
- **Occurrences:** 1
- **Context:** `from tools.session_state_manager import update_language, update_chat_title, mark_session_finished`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `sessionlockedtask`
- **Occurrences:** 2
- **Context:** `from services.celery_app import app, SessionLockedTask`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `sessionservice`
- **Occurrences:** 3
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `sorry`
- **Occurrences:** 1
- **Context:** `"response": f"I'm sorry, I encountered an error: {str(e)}. Please try again.",`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `sqlite`
- **Occurrences:** 1
- **Context:** `from agno.storage.sqlite import SqliteStorage`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `sqlitestorage`
- **Occurrences:** 2
- **Context:** `from agno.storage.sqlite import SqliteStorage`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `stage`
- **Occurrences:** 3
- **Context:** `"stage": _agent.session_state.get("stage", "unknown"),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `state`
- **Occurrences:** 2
- **Context:** `session_state = SessionService.get_session(session_id).get("state", INITIAL_SESSION_STATE)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `storage`
- **Occurrences:** 2
- **Context:** `from agno.storage.sqlite import SqliteStorage`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `str`
- **Occurrences:** 2
- **Context:** `print(f"Error in agent_chat for session {session_id}: {str(e)}")`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## T

### `table_name`
- **Occurrences:** 1
- **Context:** `storage=SqliteStorage(table_name="podcast_sessions", db_file=db_file),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `task`
- **Occurrences:** 1
- **Context:** `@app.task(bind=True, max_retries=0, base=SessionLockedTask)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `tools`
- **Occurrences:** 4
- **Context:** `from tools.ui_manager import ui_manager_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `tools.session_state_manager`
- **Occurrences:** 1
- **Context:** `from tools.session_state_manager import update_language, update_chat_title, mark_session_finished`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `tools.ui_manager`
- **Occurrences:** 1
- **Context:** `from tools.ui_manager import ui_manager_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `tools.user_source_selection`
- **Occurrences:** 1
- **Context:** `from tools.user_source_selection import user_source_selection_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `try`
- **Occurrences:** 2
- **Context:** `try:`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## U

### `ui_manager`
- **Occurrences:** 1
- **Context:** `from tools.ui_manager import ui_manager_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `ui_manager_run`
- **Occurrences:** 2
- **Context:** `from tools.ui_manager import ui_manager_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `"stage": _agent.session_state.get("stage", "unknown"),`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `update_chat_title`
- **Occurrences:** 2
- **Context:** `from tools.session_state_manager import update_language, update_chat_title, mark_session_finished`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `update_language`
- **Occurrences:** 2
- **Context:** `from tools.session_state_manager import update_language, update_chat_title, mark_session_finished`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `user_source_selection`
- **Occurrences:** 1
- **Context:** `from tools.user_source_selection import user_source_selection_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

### `user_source_selection_run`
- **Occurrences:** 2
- **Context:** `from tools.user_source_selection import user_source_selection_run`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## W

### `write_to_storage`
- **Occurrences:** 1
- **Context:** `_agent.write_to_storage(session_id=session_id)`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)


## _

### `_agent`
- **Occurrences:** 4
- **Context:** `_agent = Agent(`
- **See:** [celery_tasks.py docs](./celery_tasks_docs.md)

