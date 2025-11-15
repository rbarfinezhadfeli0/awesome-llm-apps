# agent.py - Keywords

**File:** `ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_3_tool_execution_callbacks/agent.py`

**Total Keywords:** 212


## A

### `Add`
- **Occurrences:** 4
- **Context:** `if operation == "add":`
- **See:** [agent.py docs](./agent_docs.md)

### `Agent`
- **Occurrences:** 6
- **Context:** `print(f"📋 Agent: {agent_name}")`
- **See:** [agent.py docs](./agent_docs.md)

### `Any`
- **Occurrences:** 6
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `add`
- **Occurrences:** 4
- **Context:** `if operation == "add":`
- **See:** [agent.py docs](./agent_docs.md)

### `adk`
- **Occurrences:** 4
- **Context:** `from google.adk.agents import LlmAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `after`
- **Occurrences:** 2
- **Context:** `# Store start time in tool_context state for after callback`
- **See:** [agent.py docs](./agent_docs.md)

### `after_tool_callback`
- **Occurrences:** 3
- **Context:** `def after_tool_callback(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext, tool_respon...`
- **See:** [agent.py docs](./agent_docs.md)

### `agent`
- **Occurrences:** 6
- **Context:** `print(f"📋 Agent: {agent_name}")`
- **See:** [agent.py docs](./agent_docs.md)

### `agent_name`
- **Occurrences:** 5
- **Context:** `agent_name = tool_context.agent_name`
- **See:** [agent.py docs](./agent_docs.md)

### `agents`
- **Occurrences:** 1
- **Context:** `from google.adk.agents import LlmAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `allow`
- **Occurrences:** 1
- **Context:** `# Return None to allow normal execution`
- **See:** [agent.py docs](./agent_docs.md)

### `any`
- **Occurrences:** 6
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `app_name`
- **Occurrences:** 3
- **Context:** `runner = InMemoryRunner(agent=llm_agent_with_tool_callbacks, app_name="tool_execution_callback_demo"...`
- **See:** [agent.py docs](./agent_docs.md)

### `appropriate`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `are`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `args`
- **Occurrences:** 3
- **Context:** `def before_tool_callback(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext) -> Optiona...`
- **See:** [agent.py docs](./agent_docs.md)

### `ask`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `assistant`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `async`
- **Occurrences:** 3
- **Context:** `async def run_agent(message: str) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `asyncio`
- **Occurrences:** 2
- **Context:** `import asyncio`
- **See:** [agent.py docs](./agent_docs.md)

### `await`
- **Occurrences:** 3
- **Context:** `session = await session_service.get_session(`
- **See:** [agent.py docs](./agent_docs.md)


## B

### `BaseTool`
- **Occurrences:** 3
- **Context:** `from google.adk.tools import BaseTool, FunctionTool`
- **See:** [agent.py docs](./agent_docs.md)

### `basetool`
- **Occurrences:** 3
- **Context:** `from google.adk.tools import BaseTool, FunctionTool`
- **See:** [agent.py docs](./agent_docs.md)

### `basic`
- **Occurrences:** 1
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `before`
- **Occurrences:** 1
- **Context:** `"""Callback before tool execution starts"""`
- **See:** [agent.py docs](./agent_docs.md)

### `before_tool_callback`
- **Occurrences:** 3
- **Context:** `def before_tool_callback(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext) -> Optiona...`
- **See:** [agent.py docs](./agent_docs.md)

### `break`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `bundled`
- **Occurrences:** 1
- **Context:** `# Get the bundled session service`
- **See:** [agent.py docs](./agent_docs.md)


## C

### `Calculate`
- **Occurrences:** 2
- **Context:** `# Get start time from state and calculate duration`
- **See:** [agent.py docs](./agent_docs.md)

### `Callback`
- **Occurrences:** 3
- **Context:** `"""Callback before tool execution starts"""`
- **See:** [agent.py docs](./agent_docs.md)

### `Callbacks`
- **Occurrences:** 4
- **Context:** `# --- 2. Setup Agent with Tool Callbacks ---`
- **See:** [agent.py docs](./agent_docs.md)

### `Content`
- **Occurrences:** 4
- **Context:** `# Create user content`
- **See:** [agent.py docs](./agent_docs.md)

### `Create`
- **Occurrences:** 3
- **Context:** `# Create FunctionTool from the calculator function`
- **See:** [agent.py docs](./agent_docs.md)

### `calculate`
- **Occurrences:** 2
- **Context:** `# Get start time from state and calculate duration`
- **See:** [agent.py docs](./agent_docs.md)

### `calculations`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `calculator`
- **Occurrences:** 3
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `calculator_function_tool`
- **Occurrences:** 2
- **Context:** `calculator_function_tool = FunctionTool(func=calculator_tool)`
- **See:** [agent.py docs](./agent_docs.md)

### `calculator_tool`
- **Occurrences:** 3
- **Context:** `def calculator_tool(operation: str, a: float, b: float) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `callback`
- **Occurrences:** 3
- **Context:** `"""Callback before tool execution starts"""`
- **See:** [agent.py docs](./agent_docs.md)

### `callbacks`
- **Occurrences:** 4
- **Context:** `# --- 2. Setup Agent with Tool Callbacks ---`
- **See:** [agent.py docs](./agent_docs.md)

### `clear`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `complete`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `completed`
- **Occurrences:** 2
- **Context:** `print(f"✅ Tool {tool_name} completed")`
- **See:** [agent.py docs](./agent_docs.md)

### `completes`
- **Occurrences:** 1
- **Context:** `"""Callback after tool execution completes"""`
- **See:** [agent.py docs](./agent_docs.md)

### `content`
- **Occurrences:** 4
- **Context:** `# Create user content`
- **See:** [agent.py docs](./agent_docs.md)

### `conversation_history`
- **Occurrences:** 1
- **Context:** `state={"conversation_history": []}`
- **See:** [agent.py docs](./agent_docs.md)

### `create`
- **Occurrences:** 3
- **Context:** `# Create FunctionTool from the calculator function`
- **See:** [agent.py docs](./agent_docs.md)

### `create_session`
- **Occurrences:** 1
- **Context:** `session = await session_service.create_session(`
- **See:** [agent.py docs](./agent_docs.md)

### `current_state`
- **Occurrences:** 5
- **Context:** `current_state = tool_context.state.to_dict()`
- **See:** [agent.py docs](./agent_docs.md)


## D

### `Demo`
- **Occurrences:** 1
- **Context:** `print("\n" + "="*50 + " Tool Execution Callbacks Demo " + "="*50)`
- **See:** [agent.py docs](./agent_docs.md)

### `Dict`
- **Occurrences:** 4
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `Division`
- **Occurrences:** 1
- **Context:** `return "Error: Division by zero"`
- **See:** [agent.py docs](./agent_docs.md)

### `Don`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `Duration`
- **Occurrences:** 2
- **Context:** `# Get start time from state and calculate duration`
- **See:** [agent.py docs](./agent_docs.md)

### `datetime`
- **Occurrences:** 2
- **Context:** `from datetime import datetime`
- **See:** [agent.py docs](./agent_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `def calculator_tool(operation: str, a: float, b: float) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `demo`
- **Occurrences:** 1
- **Context:** `print("\n" + "="*50 + " Tool Execution Callbacks Demo " + "="*50)`
- **See:** [agent.py docs](./agent_docs.md)

### `demo_session`
- **Occurrences:** 1
- **Context:** `session_id = "demo_session"`
- **See:** [agent.py docs](./agent_docs.md)

### `demo_user`
- **Occurrences:** 1
- **Context:** `user_id = "demo_user"`
- **See:** [agent.py docs](./agent_docs.md)

### `demonstrating`
- **Occurrences:** 1
- **Context:** `description="An LLM agent demonstrating tool execution callbacks for monitoring",`
- **See:** [agent.py docs](./agent_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `description="An LLM agent demonstrating tool execution callbacks for monitoring",`
- **See:** [agent.py docs](./agent_docs.md)

### `dict`
- **Occurrences:** 4
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `divide`
- **Occurrences:** 1
- **Context:** `elif operation == "divide":`
- **See:** [agent.py docs](./agent_docs.md)

### `divided`
- **Occurrences:** 1
- **Context:** `"What is 100 divided by 4?",`
- **See:** [agent.py docs](./agent_docs.md)

### `division`
- **Occurrences:** 1
- **Context:** `return "Error: Division by zero"`
- **See:** [agent.py docs](./agent_docs.md)

### `don`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [agent.py docs](./agent_docs.md)

### `duration`
- **Occurrences:** 2
- **Context:** `# Get start time from state and calculate duration`
- **See:** [agent.py docs](./agent_docs.md)

### `duration_seconds`
- **Occurrences:** 2
- **Context:** `duration_seconds = end_time - start_time`
- **See:** [agent.py docs](./agent_docs.md)


## E

### `Error`
- **Occurrences:** 1
- **Context:** `return "Error: Division by zero"`
- **See:** [agent.py docs](./agent_docs.md)

### `Execute`
- **Occurrences:** 1
- **Context:** `# --- 4. Execute ---`
- **See:** [agent.py docs](./agent_docs.md)

### `Execution`
- **Occurrences:** 5
- **Context:** `"""Callback before tool execution starts"""`
- **See:** [agent.py docs](./agent_docs.md)

### `elif`
- **Occurrences:** 3
- **Context:** `elif operation == "subtract":`
- **See:** [agent.py docs](./agent_docs.md)

### `end_time`
- **Occurrences:** 2
- **Context:** `end_time = time.time()`
- **See:** [agent.py docs](./agent_docs.md)

### `ensure`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `enumerate`
- **Occurrences:** 1
- **Context:** `for i, message in enumerate(test_messages, 1):`
- **See:** [agent.py docs](./agent_docs.md)

### `environment`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `return "Error: Division by zero"`
- **See:** [agent.py docs](./agent_docs.md)

### `event`
- **Occurrences:** 4
- **Context:** `async for event in runner.run_async(`
- **See:** [agent.py docs](./agent_docs.md)

### `execute`
- **Occurrences:** 1
- **Context:** `# --- 4. Execute ---`
- **See:** [agent.py docs](./agent_docs.md)

### `execution`
- **Occurrences:** 5
- **Context:** `"""Callback before tool execution starts"""`
- **See:** [agent.py docs](./agent_docs.md)

### `explanations`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)


## F

### `FunctionTool`
- **Occurrences:** 3
- **Context:** `from google.adk.tools import BaseTool, FunctionTool`
- **See:** [agent.py docs](./agent_docs.md)

### `flash`
- **Occurrences:** 1
- **Context:** `model="gemini-2.5-flash",`
- **See:** [agent.py docs](./agent_docs.md)

### `float`
- **Occurrences:** 2
- **Context:** `def calculator_tool(operation: str, a: float, b: float) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `func`
- **Occurrences:** 1
- **Context:** `calculator_function_tool = FunctionTool(func=calculator_tool)`
- **See:** [agent.py docs](./agent_docs.md)

### `function`
- **Occurrences:** 1
- **Context:** `# Create FunctionTool from the calculator function`
- **See:** [agent.py docs](./agent_docs.md)

### `functiontool`
- **Occurrences:** 3
- **Context:** `from google.adk.tools import BaseTool, FunctionTool`
- **See:** [agent.py docs](./agent_docs.md)


## G

### `Get`
- **Occurrences:** 5
- **Context:** `# Get start time from state and calculate duration`
- **See:** [agent.py docs](./agent_docs.md)

### `gemini`
- **Occurrences:** 1
- **Context:** `model="gemini-2.5-flash",`
- **See:** [agent.py docs](./agent_docs.md)

### `genai`
- **Occurrences:** 1
- **Context:** `from google.genai import types`
- **See:** [agent.py docs](./agent_docs.md)

### `get`
- **Occurrences:** 5
- **Context:** `# Get start time from state and calculate duration`
- **See:** [agent.py docs](./agent_docs.md)

### `get_session`
- **Occurrences:** 1
- **Context:** `session = await session_service.get_session(`
- **See:** [agent.py docs](./agent_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `"""Run the agent with the given message"""`
- **See:** [agent.py docs](./agent_docs.md)

### `google`
- **Occurrences:** 5
- **Context:** `from google.adk.agents import LlmAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.agents`
- **Occurrences:** 1
- **Context:** `from google.adk.agents import LlmAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.runners`
- **Occurrences:** 1
- **Context:** `from google.adk.runners import InMemoryRunner`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.tools`
- **Occurrences:** 2
- **Context:** `from google.adk.tools import BaseTool, FunctionTool`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.tools.tool_context`
- **Occurrences:** 1
- **Context:** `from google.adk.tools.tool_context import ToolContext`
- **See:** [agent.py docs](./agent_docs.md)

### `google.genai`
- **Occurrences:** 1
- **Context:** `from google.genai import types`
- **See:** [agent.py docs](./agent_docs.md)


## H

### `helpful`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)


## I

### `InMemoryRunner`
- **Occurrences:** 2
- **Context:** `from google.adk.runners import InMemoryRunner`
- **See:** [agent.py docs](./agent_docs.md)

### `inmemoryrunner`
- **Occurrences:** 2
- **Context:** `from google.adk.runners import InMemoryRunner`
- **See:** [agent.py docs](./agent_docs.md)

### `instruction`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `is_final_response`
- **Occurrences:** 1
- **Context:** `if event.is_final_response() and event.content:`
- **See:** [agent.py docs](./agent_docs.md)


## L

### `LLM`
- **Occurrences:** 1
- **Context:** `description="An LLM agent demonstrating tool execution callbacks for monitoring",`
- **See:** [agent.py docs](./agent_docs.md)

### `LlmAgent`
- **Occurrences:** 2
- **Context:** `from google.adk.agents import LlmAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `Load`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)

### `let`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `llm`
- **Occurrences:** 1
- **Context:** `description="An LLM agent demonstrating tool execution callbacks for monitoring",`
- **See:** [agent.py docs](./agent_docs.md)

### `llm_agent_with_tool_callbacks`
- **Occurrences:** 2
- **Context:** `llm_agent_with_tool_callbacks = LlmAgent(`
- **See:** [agent.py docs](./agent_docs.md)

### `llmagent`
- **Occurrences:** 2
- **Context:** `from google.adk.agents import LlmAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [agent.py docs](./agent_docs.md)

### `loop`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)


## M

### `Multiply`
- **Occurrences:** 2
- **Context:** `elif operation == "multiply":`
- **See:** [agent.py docs](./agent_docs.md)

### `message`
- **Occurrences:** 6
- **Context:** `async def run_agent(message: str) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `messages`
- **Occurrences:** 1
- **Context:** `# Test messages`
- **See:** [agent.py docs](./agent_docs.md)

### `minus`
- **Occurrences:** 1
- **Context:** `"What is 50 minus 23?"`
- **See:** [agent.py docs](./agent_docs.md)

### `model`
- **Occurrences:** 1
- **Context:** `model="gemini-2.5-flash",`
- **See:** [agent.py docs](./agent_docs.md)

### `monitoring`
- **Occurrences:** 1
- **Context:** `description="An LLM agent demonstrating tool execution callbacks for monitoring",`
- **See:** [agent.py docs](./agent_docs.md)

### `multiply`
- **Occurrences:** 2
- **Context:** `elif operation == "multiply":`
- **See:** [agent.py docs](./agent_docs.md)


## N

### `name`
- **Occurrences:** 3
- **Context:** `tool_name = tool.name`
- **See:** [agent.py docs](./agent_docs.md)

### `naturally`
- **Occurrences:** 1
- **Context:** `# Don't break - let the loop complete naturally to ensure callbacks run`
- **See:** [agent.py docs](./agent_docs.md)

### `new_message`
- **Occurrences:** 1
- **Context:** `new_message=user_content`
- **See:** [agent.py docs](./agent_docs.md)

### `normal`
- **Occurrences:** 1
- **Context:** `# Return None to allow normal execution`
- **See:** [agent.py docs](./agent_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `if not session:`
- **See:** [agent.py docs](./agent_docs.md)


## O

### `Optional`
- **Occurrences:** 3
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `operation`
- **Occurrences:** 7
- **Context:** `def calculator_tool(operation: str, a: float, b: float) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `operations`
- **Occurrences:** 1
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `optional`
- **Occurrences:** 3
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `original`
- **Occurrences:** 1
- **Context:** `# Return None to use the original tool response`
- **See:** [agent.py docs](./agent_docs.md)


## P

### `Parameters`
- **Occurrences:** 2
- **Context:** `print(f"📝 Parameters: {args}")`
- **See:** [agent.py docs](./agent_docs.md)

### `Part`
- **Occurrences:** 1
- **Context:** `parts=[types.Part(text=message)]`
- **See:** [agent.py docs](./agent_docs.md)

### `parameters`
- **Occurrences:** 2
- **Context:** `print(f"📝 Parameters: {args}")`
- **See:** [agent.py docs](./agent_docs.md)

### `part`
- **Occurrences:** 1
- **Context:** `parts=[types.Part(text=message)]`
- **See:** [agent.py docs](./agent_docs.md)

### `parts`
- **Occurrences:** 2
- **Context:** `parts=[types.Part(text=message)]`
- **See:** [agent.py docs](./agent_docs.md)

### `print`
- **Occurrences:** 14
- **Context:** `print(f"🔧 Tool {tool_name} started")`
- **See:** [agent.py docs](./agent_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)


## R

### `Response`
- **Occurrences:** 5
- **Context:** `# Return None to use the original tool response`
- **See:** [agent.py docs](./agent_docs.md)

### `Result`
- **Occurrences:** 2
- **Context:** `print(f"📄 Result: {tool_response}")`
- **See:** [agent.py docs](./agent_docs.md)

### `Run`
- **Occurrences:** 4
- **Context:** `"""Run the agent with the given message"""`
- **See:** [agent.py docs](./agent_docs.md)

### `Runner`
- **Occurrences:** 4
- **Context:** `# --- 3. Setup Runner and Sessions ---`
- **See:** [agent.py docs](./agent_docs.md)

### `response`
- **Occurrences:** 5
- **Context:** `# Return None to use the original tool response`
- **See:** [agent.py docs](./agent_docs.md)

### `response_text`
- **Occurrences:** 3
- **Context:** `response_text = ""`
- **See:** [agent.py docs](./agent_docs.md)

### `result`
- **Occurrences:** 2
- **Context:** `print(f"📄 Result: {tool_response}")`
- **See:** [agent.py docs](./agent_docs.md)

### `results`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `role`
- **Occurrences:** 1
- **Context:** `role='user',`
- **See:** [agent.py docs](./agent_docs.md)

### `run`
- **Occurrences:** 4
- **Context:** `"""Run the agent with the given message"""`
- **See:** [agent.py docs](./agent_docs.md)

### `run_agent`
- **Occurrences:** 2
- **Context:** `async def run_agent(message: str) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `run_async`
- **Occurrences:** 1
- **Context:** `async for event in runner.run_async(`
- **See:** [agent.py docs](./agent_docs.md)

### `runner`
- **Occurrences:** 4
- **Context:** `# --- 3. Setup Runner and Sessions ---`
- **See:** [agent.py docs](./agent_docs.md)

### `runners`
- **Occurrences:** 1
- **Context:** `from google.adk.runners import InMemoryRunner`
- **See:** [agent.py docs](./agent_docs.md)


## S

### `Sessions`
- **Occurrences:** 1
- **Context:** `# --- 3. Setup Runner and Sessions ---`
- **See:** [agent.py docs](./agent_docs.md)

### `Setup`
- **Occurrences:** 2
- **Context:** `# --- 2. Setup Agent with Tool Callbacks ---`
- **See:** [agent.py docs](./agent_docs.md)

### `Simple`
- **Occurrences:** 1
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `Store`
- **Occurrences:** 1
- **Context:** `# Store start time in tool_context state for after callback`
- **See:** [agent.py docs](./agent_docs.md)

### `service`
- **Occurrences:** 1
- **Context:** `# Get the bundled session service`
- **See:** [agent.py docs](./agent_docs.md)

### `session`
- **Occurrences:** 5
- **Context:** `# Get the bundled session service`
- **See:** [agent.py docs](./agent_docs.md)

### `session_id`
- **Occurrences:** 7
- **Context:** `session_id = "demo_session"`
- **See:** [agent.py docs](./agent_docs.md)

### `session_service`
- **Occurrences:** 4
- **Context:** `session_service = runner.session_service`
- **See:** [agent.py docs](./agent_docs.md)

### `sessions`
- **Occurrences:** 1
- **Context:** `# --- 3. Setup Runner and Sessions ---`
- **See:** [agent.py docs](./agent_docs.md)

### `setup`
- **Occurrences:** 2
- **Context:** `# --- 2. Setup Agent with Tool Callbacks ---`
- **See:** [agent.py docs](./agent_docs.md)

### `simple`
- **Occurrences:** 1
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `spacing`
- **Occurrences:** 3
- **Context:** `print()  # Add spacing`
- **See:** [agent.py docs](./agent_docs.md)

### `start`
- **Occurrences:** 2
- **Context:** `# Store start time in tool_context state for after callback`
- **See:** [agent.py docs](./agent_docs.md)

### `start_time`
- **Occurrences:** 5
- **Context:** `start_time = time.time()`
- **See:** [agent.py docs](./agent_docs.md)

### `started`
- **Occurrences:** 1
- **Context:** `print(f"🔧 Tool {tool_name} started")`
- **See:** [agent.py docs](./agent_docs.md)

### `starts`
- **Occurrences:** 1
- **Context:** `"""Callback before tool execution starts"""`
- **See:** [agent.py docs](./agent_docs.md)

### `state`
- **Occurrences:** 6
- **Context:** `# Store start time in tool_context state for after callback`
- **See:** [agent.py docs](./agent_docs.md)

### `store`
- **Occurrences:** 1
- **Context:** `# Store start time in tool_context state for after callback`
- **See:** [agent.py docs](./agent_docs.md)

### `str`
- **Occurrences:** 7
- **Context:** `def calculator_tool(operation: str, a: float, b: float) -> str:`
- **See:** [agent.py docs](./agent_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `response_text = event.content.parts[0].text.strip()`
- **See:** [agent.py docs](./agent_docs.md)

### `subtract`
- **Occurrences:** 1
- **Context:** `elif operation == "subtract":`
- **See:** [agent.py docs](./agent_docs.md)


## T

### `Test`
- **Occurrences:** 2
- **Context:** `# Test messages`
- **See:** [agent.py docs](./agent_docs.md)

### `Tool`
- **Occurrences:** 14
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `ToolContext`
- **Occurrences:** 3
- **Context:** `from google.adk.tools.tool_context import ToolContext`
- **See:** [agent.py docs](./agent_docs.md)

### `test`
- **Occurrences:** 2
- **Context:** `# Test messages`
- **See:** [agent.py docs](./agent_docs.md)

### `test_agent`
- **Occurrences:** 2
- **Context:** `async def test_agent():`
- **See:** [agent.py docs](./agent_docs.md)

### `test_messages`
- **Occurrences:** 2
- **Context:** `test_messages = [`
- **See:** [agent.py docs](./agent_docs.md)

### `text`
- **Occurrences:** 2
- **Context:** `parts=[types.Part(text=message)]`
- **See:** [agent.py docs](./agent_docs.md)

### `time`
- **Occurrences:** 7
- **Context:** `import time`
- **See:** [agent.py docs](./agent_docs.md)

### `to_dict`
- **Occurrences:** 2
- **Context:** `current_state = tool_context.state.to_dict()`
- **See:** [agent.py docs](./agent_docs.md)

### `tool`
- **Occurrences:** 14
- **Context:** `"""Simple calculator tool with basic operations"""`
- **See:** [agent.py docs](./agent_docs.md)

### `tool_context`
- **Occurrences:** 9
- **Context:** `from google.adk.tools.tool_context import ToolContext`
- **See:** [agent.py docs](./agent_docs.md)

### `tool_execution_callback_demo`
- **Occurrences:** 3
- **Context:** `runner = InMemoryRunner(agent=llm_agent_with_tool_callbacks, app_name="tool_execution_callback_demo"...`
- **See:** [agent.py docs](./agent_docs.md)

### `tool_execution_demo_agent`
- **Occurrences:** 1
- **Context:** `name="tool_execution_demo_agent",`
- **See:** [agent.py docs](./agent_docs.md)

### `tool_name`
- **Occurrences:** 5
- **Context:** `tool_name = tool.name`
- **See:** [agent.py docs](./agent_docs.md)

### `tool_response`
- **Occurrences:** 3
- **Context:** `def after_tool_callback(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext, tool_respon...`
- **See:** [agent.py docs](./agent_docs.md)

### `tool_start_time`
- **Occurrences:** 2
- **Context:** `current_state["tool_start_time"] = start_time`
- **See:** [agent.py docs](./agent_docs.md)

### `toolcontext`
- **Occurrences:** 3
- **Context:** `from google.adk.tools.tool_context import ToolContext`
- **See:** [agent.py docs](./agent_docs.md)

### `tools`
- **Occurrences:** 4
- **Context:** `from google.adk.tools import BaseTool, FunctionTool`
- **See:** [agent.py docs](./agent_docs.md)

### `types`
- **Occurrences:** 3
- **Context:** `from google.genai import types`
- **See:** [agent.py docs](./agent_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Optional, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)


## U

### `Unknown`
- **Occurrences:** 1
- **Context:** `return f"Unknown operation: {operation}"`
- **See:** [agent.py docs](./agent_docs.md)

### `unknown`
- **Occurrences:** 1
- **Context:** `return f"Unknown operation: {operation}"`
- **See:** [agent.py docs](./agent_docs.md)

### `update`
- **Occurrences:** 1
- **Context:** `tool_context.state.update(current_state)`
- **See:** [agent.py docs](./agent_docs.md)

### `use`
- **Occurrences:** 2
- **Context:** `# Return None to use the original tool response`
- **See:** [agent.py docs](./agent_docs.md)

### `user`
- **Occurrences:** 2
- **Context:** `# Create user content`
- **See:** [agent.py docs](./agent_docs.md)

### `user_content`
- **Occurrences:** 2
- **Context:** `user_content = types.Content(`
- **See:** [agent.py docs](./agent_docs.md)

### `user_id`
- **Occurrences:** 7
- **Context:** `user_id = "demo_user"`
- **See:** [agent.py docs](./agent_docs.md)

### `users`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)


## V

### `variables`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)


## W

### `What`
- **Occurrences:** 2
- **Context:** `"What is 100 divided by 4?",`
- **See:** [agent.py docs](./agent_docs.md)

### `When`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `what`
- **Occurrences:** 2
- **Context:** `"What is 100 divided by 4?",`
- **See:** [agent.py docs](./agent_docs.md)

### `when`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)


## Y

### `You`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)

### `you`
- **Occurrences:** 1
- **Context:** `instruction="You are a helpful assistant with calculator tools. When users ask for calculations, use...`
- **See:** [agent.py docs](./agent_docs.md)


## Z

### `zero`
- **Occurrences:** 1
- **Context:** `return "Error: Division by zero"`
- **See:** [agent.py docs](./agent_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [agent.py docs](./agent_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [agent.py docs](./agent_docs.md)

