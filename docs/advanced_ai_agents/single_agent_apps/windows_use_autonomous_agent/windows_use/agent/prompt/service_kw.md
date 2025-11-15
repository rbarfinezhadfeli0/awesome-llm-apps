# service.py - Keywords

**File:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/prompt/service.py`

**Total Keywords:** 110


## A

### `AgentData`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.views import AgentStep, AgentData`
- **See:** [service.py docs](./service_docs.md)

### `AgentStep`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentStep, AgentData`
- **See:** [service.py docs](./service_docs.md)

### `action`
- **Occurrences:** 3
- **Context:** `template = PromptTemplate.from_file(files('windows_use.agent.prompt').joinpath('action.md'))`
- **See:** [service.py docs](./service_docs.md)

### `action_input`
- **Occurrences:** 1
- **Context:** `'action_input': agent_data.action.params`
- **See:** [service.py docs](./service_docs.md)

### `action_name`
- **Occurrences:** 1
- **Context:** `'action_name': agent_data.action.name,`
- **See:** [service.py docs](./service_docs.md)

### `action_prompt`
- **Occurrences:** 1
- **Context:** `def action_prompt(agent_data:AgentData) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `active_app`
- **Occurrences:** 1
- **Context:** `'active_app': desktop_state.active_app_to_string(),`
- **See:** [service.py docs](./service_docs.md)

### `active_app_to_string`
- **Occurrences:** 1
- **Context:** `'active_app': desktop_state.active_app_to_string(),`
- **See:** [service.py docs](./service_docs.md)

### `agent`
- **Occurrences:** 6
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `agent_data`
- **Occurrences:** 10
- **Context:** `def action_prompt(agent_data:AgentData) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `agent_step`
- **Occurrences:** 3
- **Context:** `def observation_prompt(agent_step: AgentStep, tool_result:ToolResult,desktop_state: DesktopState) ->...`
- **See:** [service.py docs](./service_docs.md)

### `agentdata`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.views import AgentStep, AgentData`
- **See:** [service.py docs](./service_docs.md)

### `agentstep`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentStep, AgentData`
- **See:** [service.py docs](./service_docs.md)

### `answer`
- **Occurrences:** 1
- **Context:** `template = PromptTemplate.from_file(files('windows_use.agent.prompt').joinpath('answer.md'))`
- **See:** [service.py docs](./service_docs.md)

### `answer_prompt`
- **Occurrences:** 1
- **Context:** `def answer_prompt(agent_data: AgentData, tool_result: ToolResult):`
- **See:** [service.py docs](./service_docs.md)

### `apps`
- **Occurrences:** 1
- **Context:** `'apps': desktop_state.apps_to_string(),`
- **See:** [service.py docs](./service_docs.md)

### `apps_to_string`
- **Occurrences:** 1
- **Context:** `'apps': desktop_state.apps_to_string(),`
- **See:** [service.py docs](./service_docs.md)

### `as_posix`
- **Occurrences:** 1
- **Context:** `'home_dir':Path.home().as_posix(),`
- **See:** [service.py docs](./service_docs.md)


## C

### `class`
- **Occurrences:** 1
- **Context:** `class Prompt:`
- **See:** [service.py docs](./service_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `'observation': tool_result.content if tool_result.is_success else tool_result.error,`
- **See:** [service.py docs](./service_docs.md)

### `current_datetime`
- **Occurrences:** 1
- **Context:** `'current_datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),`
- **See:** [service.py docs](./service_docs.md)

### `cursor_location`
- **Occurrences:** 1
- **Context:** `'cursor_location': f'{cursor_position.x},{cursor_position.y}',`
- **See:** [service.py docs](./service_docs.md)

### `cursor_position`
- **Occurrences:** 3
- **Context:** `cursor_position = pg.position()`
- **See:** [service.py docs](./service_docs.md)


## D

### `DesktopState`
- **Occurrences:** 2
- **Context:** `from windows_use.desktop.views import DesktopState`
- **See:** [service.py docs](./service_docs.md)

### `datetime`
- **Occurrences:** 3
- **Context:** `from datetime import datetime`
- **See:** [service.py docs](./service_docs.md)

### `dedent`
- **Occurrences:** 2
- **Context:** `from textwrap import dedent`
- **See:** [service.py docs](./service_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `desktop`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop.views import DesktopState`
- **See:** [service.py docs](./service_docs.md)

### `desktop_state`
- **Occurrences:** 4
- **Context:** `def observation_prompt(agent_step: AgentStep, tool_result:ToolResult,desktop_state: DesktopState) ->...`
- **See:** [service.py docs](./service_docs.md)

### `desktopstate`
- **Occurrences:** 2
- **Context:** `from windows_use.desktop.views import DesktopState`
- **See:** [service.py docs](./service_docs.md)


## E

### `elements`
- **Occurrences:** 3
- **Context:** `'interactive_elements': tree_state.interactive_elements_to_string() or 'No interactive elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `'observation': tool_result.content if tool_result.is_success else tool_result.error,`
- **See:** [service.py docs](./service_docs.md)

### `evaluate`
- **Occurrences:** 4
- **Context:** `'evaluate': agent_data.evaluate,`
- **See:** [service.py docs](./service_docs.md)


## F

### `files`
- **Occurrences:** 5
- **Context:** `from importlib.resources import files`
- **See:** [service.py docs](./service_docs.md)

### `final_answer`
- **Occurrences:** 1
- **Context:** `'final_answer': tool_result.content`
- **See:** [service.py docs](./service_docs.md)

### `format`
- **Occurrences:** 5
- **Context:** `return template.format(**{`
- **See:** [service.py docs](./service_docs.md)

### `found`
- **Occurrences:** 3
- **Context:** `'interactive_elements': tree_state.interactive_elements_to_string() or 'No interactive elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `from_file`
- **Occurrences:** 4
- **Context:** `template =PromptTemplate.from_file(files('windows_use.agent.prompt').joinpath('system.md'))`
- **See:** [service.py docs](./service_docs.md)

### `from_template`
- **Occurrences:** 1
- **Context:** `template=PromptTemplate.from_template(dedent('''`
- **See:** [service.py docs](./service_docs.md)


## G

### `getpass`
- **Occurrences:** 1
- **Context:** `from getpass import getuser`
- **See:** [service.py docs](./service_docs.md)

### `getuser`
- **Occurrences:** 2
- **Context:** `from getpass import getuser`
- **See:** [service.py docs](./service_docs.md)


## H

### `height`
- **Occurrences:** 2
- **Context:** `width, height = pg.size()`
- **See:** [service.py docs](./service_docs.md)

### `home`
- **Occurrences:** 1
- **Context:** `'home_dir':Path.home().as_posix(),`
- **See:** [service.py docs](./service_docs.md)

### `home_dir`
- **Occurrences:** 1
- **Context:** `'home_dir':Path.home().as_posix(),`
- **See:** [service.py docs](./service_docs.md)


## I

### `importlib`
- **Occurrences:** 1
- **Context:** `from importlib.resources import files`
- **See:** [service.py docs](./service_docs.md)

### `importlib.resources`
- **Occurrences:** 1
- **Context:** `from importlib.resources import files`
- **See:** [service.py docs](./service_docs.md)

### `informative`
- **Occurrences:** 1
- **Context:** `'informative_elements': tree_state.informative_elements_to_string() or 'No informative elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `informative_elements`
- **Occurrences:** 1
- **Context:** `'informative_elements': tree_state.informative_elements_to_string() or 'No informative elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `informative_elements_to_string`
- **Occurrences:** 1
- **Context:** `'informative_elements': tree_state.informative_elements_to_string() or 'No informative elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `instructions`
- **Occurrences:** 3
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `int`
- **Occurrences:** 1
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `interactive`
- **Occurrences:** 1
- **Context:** `'interactive_elements': tree_state.interactive_elements_to_string() or 'No interactive elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `interactive_elements`
- **Occurrences:** 1
- **Context:** `'interactive_elements': tree_state.interactive_elements_to_string() or 'No interactive elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `interactive_elements_to_string`
- **Occurrences:** 1
- **Context:** `'interactive_elements': tree_state.interactive_elements_to_string() or 'No interactive elements foun...`
- **See:** [service.py docs](./service_docs.md)

### `is_success`
- **Occurrences:** 1
- **Context:** `'observation': tool_result.content if tool_result.is_success else tool_result.error,`
- **See:** [service.py docs](./service_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `'instructions': '\n'.join(instructions),`
- **See:** [service.py docs](./service_docs.md)

### `joinpath`
- **Occurrences:** 4
- **Context:** `template =PromptTemplate.from_file(files('windows_use.agent.prompt').joinpath('system.md'))`
- **See:** [service.py docs](./service_docs.md)


## L

### `langchain`
- **Occurrences:** 1
- **Context:** `from langchain.prompts import PromptTemplate`
- **See:** [service.py docs](./service_docs.md)

### `langchain.prompts`
- **Occurrences:** 1
- **Context:** `from langchain.prompts import PromptTemplate`
- **See:** [service.py docs](./service_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)


## M

### `max_steps`
- **Occurrences:** 5
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `memory`
- **Occurrences:** 4
- **Context:** `'memory':  agent_data.memory,`
- **See:** [service.py docs](./service_docs.md)


## N

### `name`
- **Occurrences:** 1
- **Context:** `'action_name': agent_data.action.name,`
- **See:** [service.py docs](./service_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `'current_datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),`
- **See:** [service.py docs](./service_docs.md)


## O

### `Observation`
- **Occurrences:** 8
- **Context:** `def previous_observation_prompt(observation: str)-> str:`
- **See:** [service.py docs](./service_docs.md)

### `observation`
- **Occurrences:** 8
- **Context:** `def previous_observation_prompt(observation: str)-> str:`
- **See:** [service.py docs](./service_docs.md)

### `observation_prompt`
- **Occurrences:** 1
- **Context:** `def observation_prompt(agent_step: AgentStep, tool_result:ToolResult,desktop_state: DesktopState) ->...`
- **See:** [service.py docs](./service_docs.md)


## P

### `Path`
- **Occurrences:** 2
- **Context:** `from pathlib import Path`
- **See:** [service.py docs](./service_docs.md)

### `Prompt`
- **Occurrences:** 5
- **Context:** `class Prompt:`
- **See:** [service.py docs](./service_docs.md)

### `PromptTemplate`
- **Occurrences:** 6
- **Context:** `from langchain.prompts import PromptTemplate`
- **See:** [service.py docs](./service_docs.md)

### `params`
- **Occurrences:** 1
- **Context:** `'action_input': agent_data.action.params`
- **See:** [service.py docs](./service_docs.md)

### `path`
- **Occurrences:** 2
- **Context:** `from pathlib import Path`
- **See:** [service.py docs](./service_docs.md)

### `pathlib`
- **Occurrences:** 1
- **Context:** `from pathlib import Path`
- **See:** [service.py docs](./service_docs.md)

### `platform`
- **Occurrences:** 2
- **Context:** `import platform`
- **See:** [service.py docs](./service_docs.md)

### `position`
- **Occurrences:** 1
- **Context:** `cursor_position = pg.position()`
- **See:** [service.py docs](./service_docs.md)

### `previous_observation_prompt`
- **Occurrences:** 1
- **Context:** `def previous_observation_prompt(observation: str)-> str:`
- **See:** [service.py docs](./service_docs.md)

### `prompt`
- **Occurrences:** 5
- **Context:** `class Prompt:`
- **See:** [service.py docs](./service_docs.md)

### `prompts`
- **Occurrences:** 1
- **Context:** `from langchain.prompts import PromptTemplate`
- **See:** [service.py docs](./service_docs.md)

### `prompttemplate`
- **Occurrences:** 6
- **Context:** `from langchain.prompts import PromptTemplate`
- **See:** [service.py docs](./service_docs.md)

### `pyautogui`
- **Occurrences:** 1
- **Context:** `import pyautogui as pg`
- **See:** [service.py docs](./service_docs.md)


## R

### `registry`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `resolution`
- **Occurrences:** 1
- **Context:** `'resolution':f'{width}x{height}',`
- **See:** [service.py docs](./service_docs.md)

### `resources`
- **Occurrences:** 1
- **Context:** `from importlib.resources import files`
- **See:** [service.py docs](./service_docs.md)


## S

### `scrollable`
- **Occurrences:** 1
- **Context:** `'scrollable_elements': tree_state.scrollable_elements_to_string() or 'No scrollable elements found',`
- **See:** [service.py docs](./service_docs.md)

### `scrollable_elements`
- **Occurrences:** 1
- **Context:** `'scrollable_elements': tree_state.scrollable_elements_to_string() or 'No scrollable elements found',`
- **See:** [service.py docs](./service_docs.md)

### `scrollable_elements_to_string`
- **Occurrences:** 1
- **Context:** `'scrollable_elements': tree_state.scrollable_elements_to_string() or 'No scrollable elements found',`
- **See:** [service.py docs](./service_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `width, height = pg.size()`
- **See:** [service.py docs](./service_docs.md)

### `staticmethod`
- **Occurrences:** 5
- **Context:** `@staticmethod`
- **See:** [service.py docs](./service_docs.md)

### `step_number`
- **Occurrences:** 1
- **Context:** `'steps': agent_step.step_number,`
- **See:** [service.py docs](./service_docs.md)

### `steps`
- **Occurrences:** 1
- **Context:** `'steps': agent_step.step_number,`
- **See:** [service.py docs](./service_docs.md)

### `str`
- **Occurrences:** 7
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `strftime`
- **Occurrences:** 1
- **Context:** `'current_datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),`
- **See:** [service.py docs](./service_docs.md)

### `system`
- **Occurrences:** 2
- **Context:** `template =PromptTemplate.from_file(files('windows_use.agent.prompt').joinpath('system.md'))`
- **See:** [service.py docs](./service_docs.md)

### `system_prompt`
- **Occurrences:** 1
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)


## T

### `ToolResult`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `template`
- **Occurrences:** 10
- **Context:** `template =PromptTemplate.from_file(files('windows_use.agent.prompt').joinpath('system.md'))`
- **See:** [service.py docs](./service_docs.md)

### `textwrap`
- **Occurrences:** 1
- **Context:** `from textwrap import dedent`
- **See:** [service.py docs](./service_docs.md)

### `thought`
- **Occurrences:** 4
- **Context:** `'thought': agent_data.thought,`
- **See:** [service.py docs](./service_docs.md)

### `tool_result`
- **Occurrences:** 6
- **Context:** `def observation_prompt(agent_step: AgentStep, tool_result:ToolResult,desktop_state: DesktopState) ->...`
- **See:** [service.py docs](./service_docs.md)

### `toolresult`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `tools_prompt`
- **Occurrences:** 3
- **Context:** `def system_prompt(tools_prompt:str,max_steps:int,instructions: list[str]=[]) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `tree_state`
- **Occurrences:** 5
- **Context:** `tree_state = desktop_state.tree_state`
- **See:** [service.py docs](./service_docs.md)


## U

### `user`
- **Occurrences:** 1
- **Context:** `'user':getuser(),`
- **See:** [service.py docs](./service_docs.md)


## V

### `views`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)


## W

### `width`
- **Occurrences:** 2
- **Context:** `width, height = pg.size()`
- **See:** [service.py docs](./service_docs.md)

### `windows_use`
- **Occurrences:** 7
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.registry.views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.views import AgentStep, AgentData`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.desktop.views`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop.views import DesktopState`
- **See:** [service.py docs](./service_docs.md)


## X

### `xml`
- **Occurrences:** 1
- **Context:** ````xml`
- **See:** [service.py docs](./service_docs.md)

