# agent.py - Keywords

**File:** `ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_2_loop_agent/agent.py`

**Total Keywords:** 262


## A

### `API`
- **Occurrences:** 1
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `Assume`
- **Occurrences:** 1
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `AsyncGenerator`
- **Occurrences:** 3
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `accepted`
- **Occurrences:** 10
- **Context:** `# - Stops if iteration >= target_iterations OR session flag 'accepted' is True`
- **See:** [agent.py docs](./agent_docs.md)

### `across`
- **Occurrences:** 1
- **Context:** `# - Context & State: Same InvocationContext across iterations`
- **See:** [agent.py docs](./agent_docs.md)

### `actions`
- **Occurrences:** 1
- **Context:** `actions=EventActions(escalate=should_stop),`
- **See:** [agent.py docs](./agent_docs.md)

### `adk`
- **Occurrences:** 6
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `advanced`
- **Occurrences:** 1
- **Context:** `text=f"Iteration advanced to {current_iteration}"`
- **See:** [agent.py docs](./agent_docs.md)

### `again`
- **Occurrences:** 1
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `agent`
- **Occurrences:** 4
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `agents`
- **Occurrences:** 4
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `api`
- **Occurrences:** 1
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)

### `app_name`
- **Occurrences:** 3
- **Context:** `app_name="loop_refinement_app",`
- **See:** [agent.py docs](./agent_docs.md)

### `are`
- **Occurrences:** 2
- **Context:** `"You are an iterative planner. On each turn:\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `assume`
- **Occurrences:** 1
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `async`
- **Occurrences:** 7
- **Context:** `async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:`
- **See:** [agent.py docs](./agent_docs.md)

### `asyncgenerator`
- **Occurrences:** 3
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `asyncio`
- **Occurrences:** 1
- **Context:** `import asyncio`
- **See:** [agent.py docs](./agent_docs.md)

### `author`
- **Occurrences:** 5
- **Context:** `author=self.name,`
- **See:** [agent.py docs](./agent_docs.md)

### `avoid`
- **Occurrences:** 1
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `await`
- **Occurrences:** 3
- **Context:** `return await value if inspect.isawaitable(value) else value`
- **See:** [agent.py docs](./agent_docs.md)


## B

### `BaseAgent`
- **Occurrences:** 3
- **Context:** `from google.adk.agents.base_agent import BaseAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `Bullet`
- **Occurrences:** 3
- **Context:** `"- Bullet 1\n- Bullet 2\n- Bullet 3 ..."`
- **See:** [agent.py docs](./agent_docs.md)

### `base_agent`
- **Occurrences:** 1
- **Context:** `from google.adk.agents.base_agent import BaseAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `baseagent`
- **Occurrences:** 3
- **Context:** `from google.adk.agents.base_agent import BaseAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `bool`
- **Occurrences:** 2
- **Context:** `accepted = bool(ctx.session.state.get("accepted", False))`
- **See:** [agent.py docs](./agent_docs.md)

### `both`
- **Occurrences:** 2
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)

### `brief`
- **Occurrences:** 1
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `bullet`
- **Occurrences:** 3
- **Context:** `"- Bullet 1\n- Bullet 2\n- Bullet 3 ..."`
- **See:** [agent.py docs](./agent_docs.md)

### `bullets`
- **Occurrences:** 1
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)


## C

### `CheckCompletion`
- **Occurrences:** 3
- **Context:** `class CheckCompletion(BaseAgent):`
- **See:** [agent.py docs](./agent_docs.md)

### `Completion`
- **Occurrences:** 1
- **Context:** `# Sub-agent 3: Completion check with optional early stop`
- **See:** [agent.py docs](./agent_docs.md)

### `Content`
- **Occurrences:** 14
- **Context:** `content=types.Content(`
- **See:** [agent.py docs](./agent_docs.md)

### `Context`
- **Occurrences:** 2
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `Continuing`
- **Occurrences:** 1
- **Context:** `else "Continuing loop"`
- **See:** [agent.py docs](./agent_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `# Sub-agent 3: Completion check with optional early stop`
- **See:** [agent.py docs](./agent_docs.md)

### `check_completion`
- **Occurrences:** 3
- **Context:** `check_completion = CheckCompletion(name="check_completion")`
- **See:** [agent.py docs](./agent_docs.md)

### `checkcompletion`
- **Occurrences:** 3
- **Context:** `class CheckCompletion(BaseAgent):`
- **See:** [agent.py docs](./agent_docs.md)

### `clarity`
- **Occurrences:** 1
- **Context:** `"- Incorporate clarity, feasibility, and crisp sequencing\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `class`
- **Occurrences:** 2
- **Context:** `class IncrementIteration(BaseAgent):`
- **See:** [agent.py docs](./agent_docs.md)

### `completion`
- **Occurrences:** 1
- **Context:** `# Sub-agent 3: Completion check with optional early stop`
- **See:** [agent.py docs](./agent_docs.md)

### `concise`
- **Occurrences:** 2
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `content`
- **Occurrences:** 14
- **Context:** `content=types.Content(`
- **See:** [agent.py docs](./agent_docs.md)

### `context`
- **Occurrences:** 2
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `continuing`
- **Occurrences:** 1
- **Context:** `else "Continuing loop"`
- **See:** [agent.py docs](./agent_docs.md)

### `could`
- **Occurrences:** 1
- **Context:** `# Optionally, an external process or UI could set this to True to stop early`
- **See:** [agent.py docs](./agent_docs.md)

### `counter`
- **Occurrences:** 1
- **Context:** `# Sub-agent 2: Progress tracker increments iteration counter`
- **See:** [agent.py docs](./agent_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)

### `create_session`
- **Occurrences:** 1
- **Context:** `session = await _maybe_await(session_service.create_session(`
- **See:** [agent.py docs](./agent_docs.md)

### `crisp`
- **Occurrences:** 1
- **Context:** `"- Incorporate clarity, feasibility, and crisp sequencing\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `criteria`
- **Occurrences:** 1
- **Context:** `"Stopping criteria met"`
- **See:** [agent.py docs](./agent_docs.md)

### `ctx`
- **Occurrences:** 7
- **Context:** `async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:`
- **See:** [agent.py docs](./agent_docs.md)

### `current`
- **Occurrences:** 1
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `current_iteration`
- **Occurrences:** 8
- **Context:** `current_iteration = int(ctx.session.state.get("iteration", 0)) + 1`
- **See:** [agent.py docs](./agent_docs.md)


## D

### `Dict`
- **Occurrences:** 3
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `def`
- **Occurrences:** 4
- **Context:** `async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:`
- **See:** [agent.py docs](./agent_docs.md)

### `description`
- **Occurrences:** 2
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `dict`
- **Occurrences:** 3
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)

### `dictionary`
- **Occurrences:** 1
- **Context:** `Returns a dictionary with final plan text and iteration metadata.`
- **See:** [agent.py docs](./agent_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [agent.py docs](./agent_docs.md)


## E

### `Event`
- **Occurrences:** 21
- **Context:** `from google.adk.events import Event, EventActions`
- **See:** [agent.py docs](./agent_docs.md)

### `EventActions`
- **Occurrences:** 2
- **Context:** `from google.adk.events import Event, EventActions`
- **See:** [agent.py docs](./agent_docs.md)

### `Executes`
- **Occurrences:** 1
- **Context:** `# LoopAgent: Executes sub-agents sequentially in a loop`
- **See:** [agent.py docs](./agent_docs.md)

### `each`
- **Occurrences:** 2
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `early`
- **Occurrences:** 2
- **Context:** `# Sub-agent 3: Completion check with optional early stop`
- **See:** [agent.py docs](./agent_docs.md)

### `environment`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)

### `escalate`
- **Occurrences:** 1
- **Context:** `actions=EventActions(escalate=should_stop),`
- **See:** [agent.py docs](./agent_docs.md)

### `escalates`
- **Occurrences:** 1
- **Context:** `# - Termination: max_iterations, or CheckCompletion escalates`
- **See:** [agent.py docs](./agent_docs.md)

### `event`
- **Occurrences:** 21
- **Context:** `from google.adk.events import Event, EventActions`
- **See:** [agent.py docs](./agent_docs.md)

### `eventactions`
- **Occurrences:** 2
- **Context:** `from google.adk.events import Event, EventActions`
- **See:** [agent.py docs](./agent_docs.md)

### `events`
- **Occurrences:** 2
- **Context:** `from google.adk.events import Event, EventActions`
- **See:** [agent.py docs](./agent_docs.md)

### `executes`
- **Occurrences:** 1
- **Context:** `# LoopAgent: Executes sub-agents sequentially in a loop`
- **See:** [agent.py docs](./agent_docs.md)

### `external`
- **Occurrences:** 1
- **Context:** `# Optionally, an external process or UI could set this to True to stop early`
- **See:** [agent.py docs](./agent_docs.md)


## F

### `feasibility`
- **Occurrences:** 1
- **Context:** `"- Incorporate clarity, feasibility, and crisp sequencing\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `final`
- **Occurrences:** 2
- **Context:** `Returns a dictionary with final plan text and iteration metadata.`
- **See:** [agent.py docs](./agent_docs.md)

### `final_plan`
- **Occurrences:** 1
- **Context:** `"final_plan": last_plan_text or final_text,`
- **See:** [agent.py docs](./agent_docs.md)

### `final_text`
- **Occurrences:** 5
- **Context:** `final_text = ""`
- **See:** [agent.py docs](./agent_docs.md)

### `flag`
- **Occurrences:** 2
- **Context:** `# - Stops if iteration >= target_iterations OR session flag 'accepted' is True`
- **See:** [agent.py docs](./agent_docs.md)

### `flash`
- **Occurrences:** 1
- **Context:** `model="gemini-2.5-flash",`
- **See:** [agent.py docs](./agent_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `"Output format:\n"`
- **See:** [agent.py docs](./agent_docs.md)


## G

### `gemini`
- **Occurrences:** 1
- **Context:** `model="gemini-2.5-flash",`
- **See:** [agent.py docs](./agent_docs.md)

### `genai`
- **Occurrences:** 1
- **Context:** `from google.genai import types`
- **See:** [agent.py docs](./agent_docs.md)

### `generators`
- **Occurrences:** 1
- **Context:** `# Support both async generators and plain iterables`
- **See:** [agent.py docs](./agent_docs.md)

### `get`
- **Occurrences:** 8
- **Context:** `current_iteration = int(ctx.session.state.get("iteration", 0)) + 1`
- **See:** [agent.py docs](./agent_docs.md)

### `get_session`
- **Occurrences:** 1
- **Context:** `session = await _maybe_await(session_service.get_session(`
- **See:** [agent.py docs](./agent_docs.md)

### `getattr`
- **Occurrences:** 6
- **Context:** `if event.content and getattr(event.content, "parts", None):`
- **See:** [agent.py docs](./agent_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `google`
- **Occurrences:** 7
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.agents`
- **Occurrences:** 3
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.agents.base_agent`
- **Occurrences:** 1
- **Context:** `from google.adk.agents.base_agent import BaseAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.agents.invocation_context`
- **Occurrences:** 1
- **Context:** `from google.adk.agents.invocation_context import InvocationContext`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.events`
- **Occurrences:** 1
- **Context:** `from google.adk.events import Event, EventActions`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.runners`
- **Occurrences:** 1
- **Context:** `from google.adk.runners import Runner`
- **See:** [agent.py docs](./agent_docs.md)

### `google.adk.sessions`
- **Occurrences:** 1
- **Context:** `from google.adk.sessions import InMemorySessionService`
- **See:** [agent.py docs](./agent_docs.md)

### `google.genai`
- **Occurrences:** 1
- **Context:** `from google.genai import types`
- **See:** [agent.py docs](./agent_docs.md)


## H

### `hasattr`
- **Occurrences:** 4
- **Context:** `if hasattr(session, "state") and isinstance(session.state, dict):`
- **See:** [agent.py docs](./agent_docs.md)


## I

### `Improve`
- **Occurrences:** 1
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `InMemorySessionService`
- **Occurrences:** 2
- **Context:** `from google.adk.sessions import InMemorySessionService`
- **See:** [agent.py docs](./agent_docs.md)

### `Incorporate`
- **Occurrences:** 1
- **Context:** `"- Incorporate clarity, feasibility, and crisp sequencing\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `IncrementIteration`
- **Occurrences:** 2
- **Context:** `class IncrementIteration(BaseAgent):`
- **See:** [agent.py docs](./agent_docs.md)

### `InvocationContext`
- **Occurrences:** 4
- **Context:** `from google.adk.agents.invocation_context import InvocationContext`
- **See:** [agent.py docs](./agent_docs.md)

### `Iteration`
- **Occurrences:** 10
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `Iteratively`
- **Occurrences:** 3
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `improve`
- **Occurrences:** 1
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `improves`
- **Occurrences:** 1
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `incorporate`
- **Occurrences:** 1
- **Context:** `"- Incorporate clarity, feasibility, and crisp sequencing\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `increment_iteration`
- **Occurrences:** 3
- **Context:** `increment_iteration = IncrementIteration(name="increment_iteration")`
- **See:** [agent.py docs](./agent_docs.md)

### `incrementiteration`
- **Occurrences:** 2
- **Context:** `class IncrementIteration(BaseAgent):`
- **See:** [agent.py docs](./agent_docs.md)

### `increments`
- **Occurrences:** 1
- **Context:** `# Sub-agent 2: Progress tracker increments iteration counter`
- **See:** [agent.py docs](./agent_docs.md)

### `inmemorysessionservice`
- **Occurrences:** 2
- **Context:** `from google.adk.sessions import InMemorySessionService`
- **See:** [agent.py docs](./agent_docs.md)

### `inspect`
- **Occurrences:** 3
- **Context:** `import inspect`
- **See:** [agent.py docs](./agent_docs.md)

### `instruction`
- **Occurrences:** 1
- **Context:** `instruction=(`
- **See:** [agent.py docs](./agent_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `current_iteration = int(ctx.session.state.get("iteration", 0)) + 1`
- **See:** [agent.py docs](./agent_docs.md)

### `invocation_context`
- **Occurrences:** 1
- **Context:** `from google.adk.agents.invocation_context import InvocationContext`
- **See:** [agent.py docs](./agent_docs.md)

### `invocationcontext`
- **Occurrences:** 4
- **Context:** `from google.adk.agents.invocation_context import InvocationContext`
- **See:** [agent.py docs](./agent_docs.md)

### `is_final_response`
- **Occurrences:** 2
- **Context:** `if event.is_final_response():`
- **See:** [agent.py docs](./agent_docs.md)

### `isasyncgen`
- **Occurrences:** 1
- **Context:** `if inspect.isasyncgen(stream):`
- **See:** [agent.py docs](./agent_docs.md)

### `isawaitable`
- **Occurrences:** 1
- **Context:** `return await value if inspect.isawaitable(value) else value`
- **See:** [agent.py docs](./agent_docs.md)

### `isinstance`
- **Occurrences:** 1
- **Context:** `if hasattr(session, "state") and isinstance(session.state, dict):`
- **See:** [agent.py docs](./agent_docs.md)

### `iterables`
- **Occurrences:** 1
- **Context:** `# Support both async generators and plain iterables`
- **See:** [agent.py docs](./agent_docs.md)

### `iterate_spec_until_acceptance`
- **Occurrences:** 1
- **Context:** `async def iterate_spec_until_acceptance(`
- **See:** [agent.py docs](./agent_docs.md)

### `iteration`
- **Occurrences:** 10
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `iterations`
- **Occurrences:** 5
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `iterative`
- **Occurrences:** 1
- **Context:** `"You are an iterative planner. On each turn:\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `iteratively`
- **Occurrences:** 3
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)


## K

### `Keep`
- **Occurrences:** 3
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `keep`
- **Occurrences:** 3
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)


## L

### `LLM`
- **Occurrences:** 3
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `LlmAgent`
- **Occurrences:** 2
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `Load`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)

### `LoopAgent`
- **Occurrences:** 4
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)

### `last`
- **Occurrences:** 2
- **Context:** `# Keep last text from plan_refiner preferentially`
- **See:** [agent.py docs](./agent_docs.md)

### `last_plan_text`
- **Occurrences:** 5
- **Context:** `last_plan_text = ""`
- **See:** [agent.py docs](./agent_docs.md)

### `launch`
- **Occurrences:** 1
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `line`
- **Occurrences:** 1
- **Context:** `"Title line\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `llm`
- **Occurrences:** 3
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `llmagent`
- **Occurrences:** 2
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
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
- **Occurrences:** 3
- **Context:** `else "Continuing loop"`
- **See:** [agent.py docs](./agent_docs.md)

### `loop_refinement_`
- **Occurrences:** 1
- **Context:** `session_id = f"loop_refinement_{user_id}"`
- **See:** [agent.py docs](./agent_docs.md)

### `loop_refinement_app`
- **Occurrences:** 3
- **Context:** `app_name="loop_refinement_app",`
- **See:** [agent.py docs](./agent_docs.md)

### `loopagent`
- **Occurrences:** 4
- **Context:** `from google.adk.agents import LlmAgent, LoopAgent`
- **See:** [agent.py docs](./agent_docs.md)


## M

### `max_iterations`
- **Occurrences:** 2
- **Context:** `# - Termination: max_iterations, or CheckCompletion escalates`
- **See:** [agent.py docs](./agent_docs.md)

### `max_iterations_or_other`
- **Occurrences:** 1
- **Context:** `"stopped_reason": "accepted" if accepted else ("target_iterations" if reached else "max_iterations_o...`
- **See:** [agent.py docs](./agent_docs.md)

### `message`
- **Occurrences:** 1
- **Context:** `# Seed message for LLM`
- **See:** [agent.py docs](./agent_docs.md)

### `met`
- **Occurrences:** 1
- **Context:** `"Stopping criteria met"`
- **See:** [agent.py docs](./agent_docs.md)

### `metadata`
- **Occurrences:** 1
- **Context:** `Returns a dictionary with final plan text and iteration metadata.`
- **See:** [agent.py docs](./agent_docs.md)

### `mode`
- **Occurrences:** 1
- **Context:** `# final events in sync mode`
- **See:** [agent.py docs](./agent_docs.md)

### `model`
- **Occurrences:** 3
- **Context:** `model="gemini-2.5-flash",`
- **See:** [agent.py docs](./agent_docs.md)


## N

### `name`
- **Occurrences:** 9
- **Context:** `name="plan_refiner",`
- **See:** [agent.py docs](./agent_docs.md)

### `new_message`
- **Occurrences:** 1
- **Context:** `stream = runner.run_async(user_id=user_id, session_id=session_id, new_message=user_content)`
- **See:** [agent.py docs](./agent_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `if not session:`
- **See:** [agent.py docs](./agent_docs.md)

### `nplease`
- **Occurrences:** 1
- **Context:** `+ "\nPlease produce or refine a concise plan."`
- **See:** [agent.py docs](./agent_docs.md)


## O

### `Optionally`
- **Occurrences:** 1
- **Context:** `# Optionally, an external process or UI could set this to True to stop early`
- **See:** [agent.py docs](./agent_docs.md)

### `Output`
- **Occurrences:** 2
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `optional`
- **Occurrences:** 1
- **Context:** `# Sub-agent 3: Completion check with optional early stop`
- **See:** [agent.py docs](./agent_docs.md)

### `optionally`
- **Occurrences:** 1
- **Context:** `# Optionally, an external process or UI could set this to True to stop early`
- **See:** [agent.py docs](./agent_docs.md)

### `output`
- **Occurrences:** 2
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)


## P

### `Part`
- **Occurrences:** 18
- **Context:** `types.Part(`
- **See:** [agent.py docs](./agent_docs.md)

### `Progress`
- **Occurrences:** 1
- **Context:** `# Sub-agent 2: Progress tracker increments iteration counter`
- **See:** [agent.py docs](./agent_docs.md)

### `Public`
- **Occurrences:** 1
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)

### `part`
- **Occurrences:** 18
- **Context:** `types.Part(`
- **See:** [agent.py docs](./agent_docs.md)

### `parts`
- **Occurrences:** 9
- **Context:** `parts=[`
- **See:** [agent.py docs](./agent_docs.md)

### `plain`
- **Occurrences:** 1
- **Context:** `# Support both async generators and plain iterables`
- **See:** [agent.py docs](./agent_docs.md)

### `plan`
- **Occurrences:** 7
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `plan_refiner`
- **Occurrences:** 8
- **Context:** `plan_refiner = LlmAgent(`
- **See:** [agent.py docs](./agent_docs.md)

### `planner`
- **Occurrences:** 1
- **Context:** `"You are an iterative planner. On each turn:\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `preferentially`
- **Occurrences:** 2
- **Context:** `# Keep last text from plan_refiner preferentially`
- **See:** [agent.py docs](./agent_docs.md)

### `prior`
- **Occurrences:** 2
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `process`
- **Occurrences:** 1
- **Context:** `# Optionally, an external process or UI could set this to True to stop early`
- **See:** [agent.py docs](./agent_docs.md)

### `produce`
- **Occurrences:** 1
- **Context:** `+ "\nPlease produce or refine a concise plan."`
- **See:** [agent.py docs](./agent_docs.md)

### `product`
- **Occurrences:** 1
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `progress`
- **Occurrences:** 1
- **Context:** `# Sub-agent 2: Progress tracker increments iteration counter`
- **See:** [agent.py docs](./agent_docs.md)

### `public`
- **Occurrences:** 1
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)


## R

### `Refresh`
- **Occurrences:** 1
- **Context:** `# Refresh topic/target if user re-runs on UI`
- **See:** [agent.py docs](./agent_docs.md)

### `Returns`
- **Occurrences:** 1
- **Context:** `Returns a dictionary with final plan text and iteration metadata.`
- **See:** [agent.py docs](./agent_docs.md)

### `Run`
- **Occurrences:** 2
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)

### `Runner`
- **Occurrences:** 5
- **Context:** `from google.adk.runners import Runner`
- **See:** [agent.py docs](./agent_docs.md)

### `reached`
- **Occurrences:** 3
- **Context:** `"are reached or an 'accepted' flag is set in session state."`
- **See:** [agent.py docs](./agent_docs.md)

### `reached_limit`
- **Occurrences:** 2
- **Context:** `reached_limit = current_iteration >= target_iterations`
- **See:** [agent.py docs](./agent_docs.md)

### `refine`
- **Occurrences:** 2
- **Context:** `"""Run the LoopAgent to iteratively refine a plan.`
- **See:** [agent.py docs](./agent_docs.md)

### `refined`
- **Occurrences:** 1
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `refinement`
- **Occurrences:** 1
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)

### `refiner`
- **Occurrences:** 1
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `refines`
- **Occurrences:** 2
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `refresh`
- **Occurrences:** 1
- **Context:** `# Refresh topic/target if user re-runs on UI`
- **See:** [agent.py docs](./agent_docs.md)

### `repeating`
- **Occurrences:** 1
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `Returns a dictionary with final plan text and iteration metadata.`
- **See:** [agent.py docs](./agent_docs.md)

### `role`
- **Occurrences:** 3
- **Context:** `role="model",`
- **See:** [agent.py docs](./agent_docs.md)

### `run`
- **Occurrences:** 2
- **Context:** `# Public API: run the loop refinement for a topic`
- **See:** [agent.py docs](./agent_docs.md)

### `run_async`
- **Occurrences:** 1
- **Context:** `stream = runner.run_async(user_id=user_id, session_id=session_id, new_message=user_content)`
- **See:** [agent.py docs](./agent_docs.md)

### `runner`
- **Occurrences:** 5
- **Context:** `from google.adk.runners import Runner`
- **See:** [agent.py docs](./agent_docs.md)

### `runners`
- **Occurrences:** 1
- **Context:** `from google.adk.runners import Runner`
- **See:** [agent.py docs](./agent_docs.md)

### `runs`
- **Occurrences:** 1
- **Context:** `# Refresh topic/target if user re-runs on UI`
- **See:** [agent.py docs](./agent_docs.md)


## S

### `Same`
- **Occurrences:** 1
- **Context:** `# - Context & State: Same InvocationContext across iterations`
- **See:** [agent.py docs](./agent_docs.md)

### `Seed`
- **Occurrences:** 1
- **Context:** `# Seed message for LLM`
- **See:** [agent.py docs](./agent_docs.md)

### `State`
- **Occurrences:** 16
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `Stopping`
- **Occurrences:** 1
- **Context:** `"Stopping criteria met"`
- **See:** [agent.py docs](./agent_docs.md)

### `Stops`
- **Occurrences:** 2
- **Context:** `# - Stops if iteration >= target_iterations OR session flag 'accepted' is True`
- **See:** [agent.py docs](./agent_docs.md)

### `Sub`
- **Occurrences:** 4
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `Support`
- **Occurrences:** 2
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)

### `same`
- **Occurrences:** 1
- **Context:** `# - Context & State: Same InvocationContext across iterations`
- **See:** [agent.py docs](./agent_docs.md)

### `seed`
- **Occurrences:** 1
- **Context:** `# Seed message for LLM`
- **See:** [agent.py docs](./agent_docs.md)

### `self`
- **Occurrences:** 4
- **Context:** `async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:`
- **See:** [agent.py docs](./agent_docs.md)

### `sequencing`
- **Occurrences:** 1
- **Context:** `"- Incorporate clarity, feasibility, and crisp sequencing\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `sequentially`
- **Occurrences:** 1
- **Context:** `# LoopAgent: Executes sub-agents sequentially in a loop`
- **See:** [agent.py docs](./agent_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)

### `session`
- **Occurrences:** 19
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `session_id`
- **Occurrences:** 7
- **Context:** `session_id = f"loop_refinement_{user_id}"`
- **See:** [agent.py docs](./agent_docs.md)

### `session_service`
- **Occurrences:** 5
- **Context:** `session_service = InMemorySessionService()`
- **See:** [agent.py docs](./agent_docs.md)

### `sessions`
- **Occurrences:** 1
- **Context:** `from google.adk.sessions import InMemorySessionService`
- **See:** [agent.py docs](./agent_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `"are reached or an 'accepted' flag is set in session state."`
- **See:** [agent.py docs](./agent_docs.md)

### `setup`
- **Occurrences:** 1
- **Context:** `# Runner setup`
- **See:** [agent.py docs](./agent_docs.md)

### `should_stop`
- **Occurrences:** 3
- **Context:** `should_stop = accepted or reached_limit`
- **See:** [agent.py docs](./agent_docs.md)

### `spec_refinement_loop`
- **Occurrences:** 3
- **Context:** `spec_refinement_loop = LoopAgent(`
- **See:** [agent.py docs](./agent_docs.md)

### `state`
- **Occurrences:** 16
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `stop`
- **Occurrences:** 2
- **Context:** `# Sub-agent 3: Completion check with optional early stop`
- **See:** [agent.py docs](./agent_docs.md)

### `stopped_reason`
- **Occurrences:** 1
- **Context:** `"stopped_reason": "accepted" if accepted else ("target_iterations" if reached else "max_iterations_o...`
- **See:** [agent.py docs](./agent_docs.md)

### `stopping`
- **Occurrences:** 1
- **Context:** `"Stopping criteria met"`
- **See:** [agent.py docs](./agent_docs.md)

### `stops`
- **Occurrences:** 2
- **Context:** `# - Stops if iteration >= target_iterations OR session flag 'accepted' is True`
- **See:** [agent.py docs](./agent_docs.md)

### `str`
- **Occurrences:** 3
- **Context:** `user_id: str, topic: str, target_iterations: int = 3`
- **See:** [agent.py docs](./agent_docs.md)

### `stream`
- **Occurrences:** 4
- **Context:** `stream = runner.run_async(user_id=user_id, session_id=session_id, new_message=user_content)`
- **See:** [agent.py docs](./agent_docs.md)

### `sub`
- **Occurrences:** 4
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `sub_agents`
- **Occurrences:** 1
- **Context:** `sub_agents=[`
- **See:** [agent.py docs](./agent_docs.md)

### `subsequent`
- **Occurrences:** 1
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `support`
- **Occurrences:** 2
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)

### `sync`
- **Occurrences:** 2
- **Context:** `# Create or get session (support both sync/async services)`
- **See:** [agent.py docs](./agent_docs.md)


## T

### `Termination`
- **Occurrences:** 1
- **Context:** `# - Termination: max_iterations, or CheckCompletion escalates`
- **See:** [agent.py docs](./agent_docs.md)

### `Title`
- **Occurrences:** 1
- **Context:** `"Title line\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `Topic`
- **Occurrences:** 11
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `target`
- **Occurrences:** 2
- **Context:** `"Iteratively refines a plan using LLM, tracks iterations, and stops when target iterations "`
- **See:** [agent.py docs](./agent_docs.md)

### `target_iterations`
- **Occurrences:** 11
- **Context:** `# - Stops if iteration >= target_iterations OR session flag 'accepted' is True`
- **See:** [agent.py docs](./agent_docs.md)

### `termination`
- **Occurrences:** 1
- **Context:** `# - Termination: max_iterations, or CheckCompletion escalates`
- **See:** [agent.py docs](./agent_docs.md)

### `text`
- **Occurrences:** 19
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `# Sub-agent 1: LLM refiner that improves the plan each iteration`
- **See:** [agent.py docs](./agent_docs.md)

### `this`
- **Occurrences:** 2
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `tighten`
- **Occurrences:** 1
- **Context:** `"- Improve and tighten the current plan for the topic in session state\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `title`
- **Occurrences:** 1
- **Context:** `"Title line\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `topic`
- **Occurrences:** 11
- **Context:** `description="Iteratively refines a brief product/launch plan given topic and prior context",`
- **See:** [agent.py docs](./agent_docs.md)

### `tracker`
- **Occurrences:** 1
- **Context:** `# Sub-agent 2: Progress tracker increments iteration counter`
- **See:** [agent.py docs](./agent_docs.md)

### `tracks`
- **Occurrences:** 1
- **Context:** `"Iteratively refines a plan using LLM, tracks iterations, and stops when target iterations "`
- **See:** [agent.py docs](./agent_docs.md)

### `turn`
- **Occurrences:** 1
- **Context:** `"You are an iterative planner. On each turn:\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `types`
- **Occurrences:** 7
- **Context:** `from google.genai import types`
- **See:** [agent.py docs](./agent_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import AsyncGenerator, Dict, Any`
- **See:** [agent.py docs](./agent_docs.md)


## U

### `user`
- **Occurrences:** 2
- **Context:** `# Refresh topic/target if user re-runs on UI`
- **See:** [agent.py docs](./agent_docs.md)

### `user_content`
- **Occurrences:** 2
- **Context:** `user_content = types.Content(`
- **See:** [agent.py docs](./agent_docs.md)

### `user_id`
- **Occurrences:** 8
- **Context:** `user_id: str, topic: str, target_iterations: int = 3`
- **See:** [agent.py docs](./agent_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `"Iteratively refines a plan using LLM, tracks iterations, and stops when target iterations "`
- **See:** [agent.py docs](./agent_docs.md)


## V

### `value`
- **Occurrences:** 4
- **Context:** `async def _maybe_await(value):`
- **See:** [agent.py docs](./agent_docs.md)

### `variables`
- **Occurrences:** 1
- **Context:** `# Load environment variables`
- **See:** [agent.py docs](./agent_docs.md)

### `verbatim`
- **Occurrences:** 1
- **Context:** `"- Keep it concise (5-8 bullets) and avoid repeating prior text verbatim\n"`
- **See:** [agent.py docs](./agent_docs.md)


## W

### `when`
- **Occurrences:** 1
- **Context:** `"Iteratively refines a plan using LLM, tracks iterations, and stops when target iterations "`
- **See:** [agent.py docs](./agent_docs.md)

### `will`
- **Occurrences:** 1
- **Context:** `"- Assume this output will be refined again in subsequent iterations\n\n"`
- **See:** [agent.py docs](./agent_docs.md)


## Y

### `You`
- **Occurrences:** 1
- **Context:** `"You are an iterative planner. On each turn:\n"`
- **See:** [agent.py docs](./agent_docs.md)

### `yield`
- **Occurrences:** 2
- **Context:** `yield Event(`
- **See:** [agent.py docs](./agent_docs.md)

### `you`
- **Occurrences:** 1
- **Context:** `"You are an iterative planner. On each turn:\n"`
- **See:** [agent.py docs](./agent_docs.md)


## _

### `_maybe_await`
- **Occurrences:** 3
- **Context:** `async def _maybe_await(value):`
- **See:** [agent.py docs](./agent_docs.md)

### `_run_async_impl`
- **Occurrences:** 2
- **Context:** `async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:`
- **See:** [agent.py docs](./agent_docs.md)

