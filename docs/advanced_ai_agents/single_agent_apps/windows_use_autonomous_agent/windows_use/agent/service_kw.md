# service.py - Keywords

**File:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/service.py`

**Total Keywords:** 197


## A

### `AIMessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `Action`
- **Occurrences:** 8
- **Context:** `def action(self):`
- **See:** [service.py docs](./service_docs.md)

### `Additional`
- **Occurrences:** 1
- **Context:** `additional_tools (list[BaseTool], optional): Additional tools for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `Agent`
- **Occurrences:** 15
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `AgentResult`
- **Occurrences:** 4
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `AgentState`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `AgentStep`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `Answer`
- **Occurrences:** 3
- **Context:** `def answer(self):`
- **See:** [service.py docs](./service_docs.md)

### `Args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [service.py docs](./service_docs.md)

### `action`
- **Occurrences:** 8
- **Context:** `def action(self):`
- **See:** [service.py docs](./service_docs.md)

### `action_prompt`
- **Occurrences:** 1
- **Context:** `ai_message = AIMessage(content=Prompt.action_prompt(agent_data=self.agent_state.agent_data))`
- **See:** [service.py docs](./service_docs.md)

### `addhandler`
- **Occurrences:** 1
- **Context:** `logger.addHandler(handler)`
- **See:** [service.py docs](./service_docs.md)

### `additional`
- **Occurrences:** 1
- **Context:** `additional_tools (list[BaseTool], optional): Additional tools for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `additional_tools`
- **Occurrences:** 3
- **Context:** `additional_tools (list[BaseTool], optional): Additional tools for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `agent`
- **Occurrences:** 15
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `agent_data`
- **Occurrences:** 14
- **Context:** `agent_data = extract_agent_data(message=message)`
- **See:** [service.py docs](./service_docs.md)

### `agent_state`
- **Occurrences:** 23
- **Context:** `self.agent_state = AgentState()`
- **See:** [service.py docs](./service_docs.md)

### `agent_step`
- **Occurrences:** 8
- **Context:** `self.agent_step = AgentStep(max_steps=max_steps)`
- **See:** [service.py docs](./service_docs.md)

### `agentresult`
- **Occurrences:** 4
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `agentstate`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `agentstep`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `ai_message`
- **Occurrences:** 4
- **Context:** `ai_message = AIMessage(content=Prompt.action_prompt(agent_data=self.agent_state.agent_data))`
- **See:** [service.py docs](./service_docs.md)

### `aimessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `answer`
- **Occurrences:** 3
- **Context:** `def answer(self):`
- **See:** [service.py docs](./service_docs.md)

### `answer_prompt`
- **Occurrences:** 1
- **Context:** `ai_message = AIMessage(content=Prompt.answer_prompt(agent_data=self.agent_state.agent_data, tool_res...`
- **See:** [service.py docs](./service_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [service.py docs](./service_docs.md)

### `attrs`
- **Occurrences:** 4
- **Context:** `logger.info(colored(f"💭: Thought: {agent_data.thought}",color='light_magenta',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `avoid`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages.pop() # Remove the last message to avoid duplication`
- **See:** [service.py docs](./service_docs.md)


## B

### `BaseChatModel`
- **Occurrences:** 3
- **Context:** `from langchain_core.language_models.chat_models import BaseChatModel`
- **See:** [service.py docs](./service_docs.md)

### `BaseTool`
- **Occurrences:** 3
- **Context:** `from langchain_core.tools import BaseTool`
- **See:** [service.py docs](./service_docs.md)

### `basechatmodel`
- **Occurrences:** 3
- **Context:** `from langchain_core.language_models.chat_models import BaseChatModel`
- **See:** [service.py docs](./service_docs.md)

### `basetool`
- **Occurrences:** 3
- **Context:** `from langchain_core.tools import BaseTool`
- **See:** [service.py docs](./service_docs.md)

### `blue`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"🔧: Action: {name}({', '.join(f'{k}={v}' for k, v in params.items())})",color='...`
- **See:** [service.py docs](./service_docs.md)

### `bold`
- **Occurrences:** 4
- **Context:** `logger.info(colored(f"💭: Thought: {agent_data.thought}",color='light_magenta',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `bool`
- **Occurrences:** 2
- **Context:** `use_vision (bool, optional): Whether to use vision for the agent. Defaults to False.`
- **See:** [service.py docs](./service_docs.md)


## C

### `Consecutive`
- **Occurrences:** 2
- **Context:** `logger.warning("Consecutive failures exceeded limit, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `can`
- **Occurrences:** 2
- **Context:** `An agent that can interact with GUI elements on Windows`
- **See:** [service.py docs](./service_docs.md)

### `chat_models`
- **Occurrences:** 1
- **Context:** `from langchain_core.language_models.chat_models import BaseChatModel`
- **See:** [service.py docs](./service_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class Agent:`
- **See:** [service.py docs](./service_docs.md)

### `click_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `clipboard_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `color`
- **Occurrences:** 4
- **Context:** `logger.info(colored(f"💭: Thought: {agent_data.thought}",color='light_magenta',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `colored`
- **Occurrences:** 5
- **Context:** `from termcolor import colored`
- **See:** [service.py docs](./service_docs.md)

### `consecutive`
- **Occurrences:** 2
- **Context:** `logger.warning("Consecutive failures exceeded limit, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `consecutive_failures`
- **Occurrences:** 1
- **Context:** `if self.agent_state.consecutive_failures >= 3:`
- **See:** [service.py docs](./service_docs.md)

### `content`
- **Occurrences:** 15
- **Context:** `self.agent_state.messages[-1]=HumanMessage(content=Prompt.previous_observation_prompt(self.agent_sta...`
- **See:** [service.py docs](./service_docs.md)

### `cyan`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"📜: Final Answer: {tool_result.content}",color='cyan',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)


## D

### `Defaults`
- **Occurrences:** 5
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `Desktop`
- **Occurrences:** 9
- **Context:** `from windows_use.desktop import Desktop`
- **See:** [service.py docs](./service_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `def __init__(self,instructions:list[str]=[],additional_tools:list[BaseTool]=[], llm: BaseChatModel=N...`
- **See:** [service.py docs](./service_docs.md)

### `defaults`
- **Occurrences:** 5
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `self.description='An agent that can interact with GUI elements on Windows'`
- **See:** [service.py docs](./service_docs.md)

### `desktop`
- **Occurrences:** 9
- **Context:** `from windows_use.desktop import Desktop`
- **See:** [service.py docs](./service_docs.md)

### `desktop_state`
- **Occurrences:** 10
- **Context:** `desktop_state = self.desktop.get_state(use_vision=self.use_vision)`
- **See:** [service.py docs](./service_docs.md)

### `done_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `drag_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `duplication`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages.pop() # Remove the last message to avoid duplication`
- **See:** [service.py docs](./service_docs.md)


## E

### `elements`
- **Occurrences:** 2
- **Context:** `An agent that can interact with GUI elements on Windows`
- **See:** [service.py docs](./service_docs.md)

### `error`
- **Occurrences:** 4
- **Context:** `observation=tool_result.content if tool_result.is_success else tool_result.error`
- **See:** [service.py docs](./service_docs.md)

### `exceeded`
- **Occurrences:** 2
- **Context:** `logger.warning("Consecutive failures exceeded limit, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `execute`
- **Occurrences:** 2
- **Context:** `tool_result = self.registry.execute(tool_name=name, desktop=self.desktop, **params)`
- **See:** [service.py docs](./service_docs.md)

### `execution`
- **Occurrences:** 2
- **Context:** `logger.info("Reached maximum number of steps, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `extract_agent_data`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.utils import extract_agent_data, image_message`
- **See:** [service.py docs](./service_docs.md)


## F

### `Final`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"📜: Final Answer: {tool_result.content}",color='cyan',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `Formatter`
- **Occurrences:** 3
- **Context:** `formatter = logging.Formatter('%(message)s')`
- **See:** [service.py docs](./service_docs.md)

### `failures`
- **Occurrences:** 2
- **Context:** `logger.warning("Consecutive failures exceeded limit, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `final`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"📜: Final Answer: {tool_result.content}",color='cyan',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `formatter`
- **Occurrences:** 3
- **Context:** `formatter = logging.Formatter('%(message)s')`
- **See:** [service.py docs](./service_docs.md)


## G

### `GUI`
- **Occurrences:** 2
- **Context:** `An agent that can interact with GUI elements on Windows`
- **See:** [service.py docs](./service_docs.md)

### `get_state`
- **Occurrences:** 2
- **Context:** `desktop_state = self.desktop.get_state(use_vision=self.use_vision)`
- **See:** [service.py docs](./service_docs.md)

### `get_tools_prompt`
- **Occurrences:** 1
- **Context:** `tools_prompt = self.registry.get_tools_prompt()`
- **See:** [service.py docs](./service_docs.md)

### `getlogger`
- **Occurrences:** 1
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [service.py docs](./service_docs.md)

### `green`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"🔭: Observation: {observation}",color='green',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `gui`
- **Occurrences:** 2
- **Context:** `An agent that can interact with GUI elements on Windows`
- **See:** [service.py docs](./service_docs.md)


## H

### `HumanMessage`
- **Occurrences:** 8
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `handler`
- **Occurrences:** 3
- **Context:** `handler = logging.StreamHandler()`
- **See:** [service.py docs](./service_docs.md)

### `human_message`
- **Occurrences:** 4
- **Context:** `human_message=image_message(prompt=prompt,image=desktop_state.screenshot) if self.use_vision and des...`
- **See:** [service.py docs](./service_docs.md)

### `humanmessage`
- **Occurrences:** 8
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)


## I

### `INFO`
- **Occurrences:** 6
- **Context:** `logger.setLevel(logging.INFO)`
- **See:** [service.py docs](./service_docs.md)

### `Instructions`
- **Occurrences:** 7
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `image`
- **Occurrences:** 2
- **Context:** `human_message=image_message(prompt=prompt,image=desktop_state.screenshot) if self.use_vision and des...`
- **See:** [service.py docs](./service_docs.md)

### `image_message`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.utils import extract_agent_data, image_message`
- **See:** [service.py docs](./service_docs.md)

### `increment_step`
- **Occurrences:** 1
- **Context:** `self.agent_step.increment_step()`
- **See:** [service.py docs](./service_docs.md)

### `info`
- **Occurrences:** 6
- **Context:** `logger.setLevel(logging.INFO)`
- **See:** [service.py docs](./service_docs.md)

### `initialize_state`
- **Occurrences:** 1
- **Context:** `self.agent_state.initialize_state(messages=messages)`
- **See:** [service.py docs](./service_docs.md)

### `instructions`
- **Occurrences:** 7
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `int`
- **Occurrences:** 2
- **Context:** `max_steps (int, optional): Maximum number of steps for the agent. Defaults to 100.`
- **See:** [service.py docs](./service_docs.md)

### `interact`
- **Occurrences:** 2
- **Context:** `An agent that can interact with GUI elements on Windows`
- **See:** [service.py docs](./service_docs.md)

### `invoke`
- **Occurrences:** 2
- **Context:** `message=self.llm.invoke(self.agent_state.messages)`
- **See:** [service.py docs](./service_docs.md)

### `is_done`
- **Occurrences:** 4
- **Context:** `return AgentResult(is_done=False, content=None, error="Maximum steps reached.")`
- **See:** [service.py docs](./service_docs.md)

### `is_last_step`
- **Occurrences:** 1
- **Context:** `if self.agent_step.is_last_step():`
- **See:** [service.py docs](./service_docs.md)

### `is_success`
- **Occurrences:** 2
- **Context:** `observation=tool_result.content if tool_result.is_success else tool_result.error`
- **See:** [service.py docs](./service_docs.md)

### `isinstance`
- **Occurrences:** 2
- **Context:** `if isinstance(last_message, HumanMessage):`
- **See:** [service.py docs](./service_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"🔧: Action: {name}({', '.join(f'{k}={v}' for k, v in params.items())})",color='...`
- **See:** [service.py docs](./service_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"🔧: Action: {name}({', '.join(f'{k}={v}' for k, v in params.items())})",color='...`
- **See:** [service.py docs](./service_docs.md)


## K

### `key_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)


## L

### `Language`
- **Occurrences:** 1
- **Context:** `llm (BaseChatModel): Language model for the agent. Defaults to None.`
- **See:** [service.py docs](./service_docs.md)

### `langchain_core`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `langchain_core.language_models.chat_models`
- **Occurrences:** 1
- **Context:** `from langchain_core.language_models.chat_models import BaseChatModel`
- **See:** [service.py docs](./service_docs.md)

### `langchain_core.messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `langchain_core.tools`
- **Occurrences:** 1
- **Context:** `from langchain_core.tools import BaseTool`
- **See:** [service.py docs](./service_docs.md)

### `language`
- **Occurrences:** 1
- **Context:** `llm (BaseChatModel): Language model for the agent. Defaults to None.`
- **See:** [service.py docs](./service_docs.md)

### `language_models`
- **Occurrences:** 1
- **Context:** `from langchain_core.language_models.chat_models import BaseChatModel`
- **See:** [service.py docs](./service_docs.md)

### `last`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages.pop() # Remove the last message to avoid duplication`
- **See:** [service.py docs](./service_docs.md)

### `last_message`
- **Occurrences:** 4
- **Context:** `last_message = self.agent_state.messages[-1]`
- **See:** [service.py docs](./service_docs.md)

### `launch_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `light_magenta`
- **Occurrences:** 1
- **Context:** `logger.info(colored(f"💭: Thought: {agent_data.thought}",color='light_magenta',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `limit`
- **Occurrences:** 2
- **Context:** `logger.warning("Consecutive failures exceeded limit, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `list`
- **Occurrences:** 4
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `llm`
- **Occurrences:** 5
- **Context:** `llm (BaseChatModel): Language model for the agent. Defaults to None.`
- **See:** [service.py docs](./service_docs.md)

### `logger`
- **Occurrences:** 9
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [service.py docs](./service_docs.md)

### `logging`
- **Occurrences:** 5
- **Context:** `import logging`
- **See:** [service.py docs](./service_docs.md)


## M

### `Maximum`
- **Occurrences:** 3
- **Context:** `max_steps (int, optional): Maximum number of steps for the agent. Defaults to 100.`
- **See:** [service.py docs](./service_docs.md)

### `max_steps`
- **Occurrences:** 8
- **Context:** `max_steps (int, optional): Maximum number of steps for the agent. Defaults to 100.`
- **See:** [service.py docs](./service_docs.md)

### `maximum`
- **Occurrences:** 3
- **Context:** `max_steps (int, optional): Maximum number of steps for the agent. Defaults to 100.`
- **See:** [service.py docs](./service_docs.md)

### `message`
- **Occurrences:** 7
- **Context:** `formatter = logging.Formatter('%(message)s')`
- **See:** [service.py docs](./service_docs.md)

### `messages`
- **Occurrences:** 14
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `model`
- **Occurrences:** 1
- **Context:** `llm (BaseChatModel): Language model for the agent. Defaults to None.`
- **See:** [service.py docs](./service_docs.md)

### `move_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)


## N

### `name`
- **Occurrences:** 8
- **Context:** `self.name='Windows Use'`
- **See:** [service.py docs](./service_docs.md)

### `number`
- **Occurrences:** 2
- **Context:** `max_steps (int, optional): Maximum number of steps for the agent. Defaults to 100.`
- **See:** [service.py docs](./service_docs.md)


## O

### `Observation`
- **Occurrences:** 6
- **Context:** `observation=tool_result.content if tool_result.is_success else tool_result.error`
- **See:** [service.py docs](./service_docs.md)

### `observation`
- **Occurrences:** 6
- **Context:** `observation=tool_result.content if tool_result.is_success else tool_result.error`
- **See:** [service.py docs](./service_docs.md)

### `observation_prompt`
- **Occurrences:** 2
- **Context:** `prompt=Prompt.observation_prompt(agent_step=self.agent_step, tool_result=tool_result, desktop_state=...`
- **See:** [service.py docs](./service_docs.md)

### `optional`
- **Occurrences:** 4
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)


## P

### `Prompt`
- **Occurrences:** 17
- **Context:** `from windows_use.agent.prompt.service import Prompt`
- **See:** [service.py docs](./service_docs.md)

### `params`
- **Occurrences:** 7
- **Context:** `params = self.agent_state.agent_data.action.params`
- **See:** [service.py docs](./service_docs.md)

### `pop`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages.pop() # Remove the last message to avoid duplication`
- **See:** [service.py docs](./service_docs.md)

### `previous_observation`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages[-1]=HumanMessage(content=Prompt.previous_observation_prompt(self.agent_sta...`
- **See:** [service.py docs](./service_docs.md)

### `previous_observation_prompt`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages[-1]=HumanMessage(content=Prompt.previous_observation_prompt(self.agent_sta...`
- **See:** [service.py docs](./service_docs.md)

### `prompt`
- **Occurrences:** 17
- **Context:** `from windows_use.agent.prompt.service import Prompt`
- **See:** [service.py docs](./service_docs.md)


## Q

### `query`
- **Occurrences:** 2
- **Context:** `def invoke(self,query: str):`
- **See:** [service.py docs](./service_docs.md)


## R

### `Reached`
- **Occurrences:** 2
- **Context:** `logger.info("Reached maximum number of steps, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `Registry`
- **Occurrences:** 8
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `Remove`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages.pop() # Remove the last message to avoid duplication`
- **See:** [service.py docs](./service_docs.md)

### `Returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [service.py docs](./service_docs.md)

### `reached`
- **Occurrences:** 2
- **Context:** `logger.info("Reached maximum number of steps, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `reason`
- **Occurrences:** 2
- **Context:** `def reason(self):`
- **See:** [service.py docs](./service_docs.md)

### `registry`
- **Occurrences:** 8
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `remove`
- **Occurrences:** 2
- **Context:** `self.agent_state.messages.pop() # Remove the last message to avoid duplication`
- **See:** [service.py docs](./service_docs.md)

### `result`
- **Occurrences:** 2
- **Context:** `self.agent_state.update_state(agent_data=None,observation=None,result=tool_result.content,messages=[...`
- **See:** [service.py docs](./service_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [service.py docs](./service_docs.md)


## S

### `StreamHandler`
- **Occurrences:** 1
- **Context:** `handler = logging.StreamHandler()`
- **See:** [service.py docs](./service_docs.md)

### `SystemMessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)

### `scrape_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `screenshot`
- **Occurrences:** 4
- **Context:** `human_message=image_message(prompt=prompt,image=desktop_state.screenshot) if self.use_vision and des...`
- **See:** [service.py docs](./service_docs.md)

### `scroll_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `self`
- **Occurrences:** 56
- **Context:** `def __init__(self,instructions:list[str]=[],additional_tools:list[BaseTool]=[], llm: BaseChatModel=N...`
- **See:** [service.py docs](./service_docs.md)

### `service`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `setformatter`
- **Occurrences:** 1
- **Context:** `handler.setFormatter(formatter)`
- **See:** [service.py docs](./service_docs.md)

### `setlevel`
- **Occurrences:** 1
- **Context:** `logger.setLevel(logging.INFO)`
- **See:** [service.py docs](./service_docs.md)

### `shell_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `shortcut_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `steps`
- **Occurrences:** 3
- **Context:** `max_steps (int, optional): Maximum number of steps for the agent. Defaults to 100.`
- **See:** [service.py docs](./service_docs.md)

### `stopping`
- **Occurrences:** 2
- **Context:** `logger.info("Reached maximum number of steps, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `str`
- **Occurrences:** 3
- **Context:** `instructions (list[str], optional): Instructions for the agent. Defaults to [].`
- **See:** [service.py docs](./service_docs.md)

### `streamhandler`
- **Occurrences:** 1
- **Context:** `handler = logging.StreamHandler()`
- **See:** [service.py docs](./service_docs.md)

### `system_message`
- **Occurrences:** 2
- **Context:** `system_message=SystemMessage(content=Prompt.system_prompt(instructions=self.instructions,tools_promp...`
- **See:** [service.py docs](./service_docs.md)

### `system_prompt`
- **Occurrences:** 1
- **Context:** `system_message=SystemMessage(content=Prompt.system_prompt(instructions=self.instructions,tools_promp...`
- **See:** [service.py docs](./service_docs.md)

### `systemmessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import SystemMessage, HumanMessage, AIMessage`
- **See:** [service.py docs](./service_docs.md)


## T

### `Task`
- **Occurrences:** 1
- **Context:** `messages=[system_message,HumanMessage(content=f'Task: {query}'),human_message]`
- **See:** [service.py docs](./service_docs.md)

### `Thought`
- **Occurrences:** 2
- **Context:** `logger.info(colored(f"💭: Thought: {agent_data.thought}",color='light_magenta',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `ToolResult`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `task`
- **Occurrences:** 1
- **Context:** `messages=[system_message,HumanMessage(content=f'Task: {query}'),human_message]`
- **See:** [service.py docs](./service_docs.md)

### `termcolor`
- **Occurrences:** 1
- **Context:** `from termcolor import colored`
- **See:** [service.py docs](./service_docs.md)

### `that`
- **Occurrences:** 2
- **Context:** `An agent that can interact with GUI elements on Windows`
- **See:** [service.py docs](./service_docs.md)

### `thought`
- **Occurrences:** 2
- **Context:** `logger.info(colored(f"💭: Thought: {agent_data.thought}",color='light_magenta',attrs=['bold']))`
- **See:** [service.py docs](./service_docs.md)

### `tool_name`
- **Occurrences:** 2
- **Context:** `tool_result = self.registry.execute(tool_name=name, desktop=self.desktop, **params)`
- **See:** [service.py docs](./service_docs.md)

### `tool_result`
- **Occurrences:** 12
- **Context:** `tool_result = self.registry.execute(tool_name=name, desktop=self.desktop, **params)`
- **See:** [service.py docs](./service_docs.md)

### `toolresult`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `tools`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `tools_prompt`
- **Occurrences:** 3
- **Context:** `tools_prompt = self.registry.get_tools_prompt()`
- **See:** [service.py docs](./service_docs.md)

### `type_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)


## U

### `Use`
- **Occurrences:** 3
- **Context:** `Windows Use`
- **See:** [service.py docs](./service_docs.md)

### `update_state`
- **Occurrences:** 3
- **Context:** `self.agent_state.update_state(agent_data=agent_data, messages=[message])`
- **See:** [service.py docs](./service_docs.md)

### `use`
- **Occurrences:** 3
- **Context:** `Windows Use`
- **See:** [service.py docs](./service_docs.md)

### `use_vision`
- **Occurrences:** 10
- **Context:** `use_vision (bool, optional): Whether to use vision for the agent. Defaults to False.`
- **See:** [service.py docs](./service_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.utils import extract_agent_data, image_message`
- **See:** [service.py docs](./service_docs.md)


## V

### `views`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `vision`
- **Occurrences:** 1
- **Context:** `use_vision (bool, optional): Whether to use vision for the agent. Defaults to False.`
- **See:** [service.py docs](./service_docs.md)


## W

### `Whether`
- **Occurrences:** 1
- **Context:** `use_vision (bool, optional): Whether to use vision for the agent. Defaults to False.`
- **See:** [service.py docs](./service_docs.md)

### `Windows`
- **Occurrences:** 4
- **Context:** `Windows Use`
- **See:** [service.py docs](./service_docs.md)

### `wait_tool`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `warning`
- **Occurrences:** 1
- **Context:** `logger.warning("Consecutive failures exceeded limit, stopping execution.")`
- **See:** [service.py docs](./service_docs.md)

### `whether`
- **Occurrences:** 1
- **Context:** `use_vision (bool, optional): Whether to use vision for the agent. Defaults to False.`
- **See:** [service.py docs](./service_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `while True:`
- **See:** [service.py docs](./service_docs.md)

### `windows`
- **Occurrences:** 4
- **Context:** `Windows Use`
- **See:** [service.py docs](./service_docs.md)

### `windows_use`
- **Occurrences:** 7
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.prompt.service`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.prompt.service import Prompt`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.registry.service`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.registry.service import Registry`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.registry.views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.registry.views import ToolResult`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.tools.service`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.tools.service import click_tool, type_tool, launch_tool, shell_tool, clipboar...`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.utils`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.utils import extract_agent_data, image_message`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.views import AgentState, AgentStep, AgentResult`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.desktop`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop import Desktop`
- **See:** [service.py docs](./service_docs.md)


## _

### `__init__`
- **Occurrences:** 1
- **Context:** `def __init__(self,instructions:list[str]=[],additional_tools:list[BaseTool]=[], llm: BaseChatModel=N...`
- **See:** [service.py docs](./service_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [service.py docs](./service_docs.md)

