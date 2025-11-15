# utils.py - Keywords

**File:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/utils.py`

**Total Keywords:** 79


## A

### `Action`
- **Occurrences:** 12
- **Context:** `# Extract Action-Name`
- **See:** [utils.py docs](./utils_docs.md)

### `AgentData`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.views import AgentData`
- **See:** [utils.py docs](./utils_docs.md)

### `action`
- **Occurrences:** 12
- **Context:** `# Extract Action-Name`
- **See:** [utils.py docs](./utils_docs.md)

### `action_input_match`
- **Occurrences:** 3
- **Context:** `action_input_match = re.search(r"<Action-Input>(.*?)<\/Action-Input>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `action_input_str`
- **Occurrences:** 3
- **Context:** `action_input_str = action_input_match.group(1).strip()`
- **See:** [utils.py docs](./utils_docs.md)

### `action_name_match`
- **Occurrences:** 3
- **Context:** `action_name_match = re.search(r"<Action-Name>(.*?)<\/Action-Name>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `agent`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.views import AgentData`
- **See:** [utils.py docs](./utils_docs.md)

### `agentdata`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.views import AgentData`
- **See:** [utils.py docs](./utils_docs.md)

### `ast`
- **Occurrences:** 3
- **Context:** `import ast`
- **See:** [utils.py docs](./utils_docs.md)


## B

### `BaseMessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)

### `basemessage`
- **Occurrences:** 2
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)


## C

### `Convert`
- **Occurrences:** 2
- **Context:** `# Extract and convert Action-Input to a dictionary`
- **See:** [utils.py docs](./utils_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `text = message.content`
- **See:** [utils.py docs](./utils_docs.md)

### `conversion`
- **Occurrences:** 1
- **Context:** `# If there's an issue with conversion, store it as raw string`
- **See:** [utils.py docs](./utils_docs.md)

### `convert`
- **Occurrences:** 2
- **Context:** `# Extract and convert Action-Input to a dictionary`
- **See:** [utils.py docs](./utils_docs.md)


## D

### `DOTALL`
- **Occurrences:** 5
- **Context:** `memory_match = re.search(r"<Memory>(.*?)<\/Memory>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `Dictionary`
- **Occurrences:** 3
- **Context:** `# Dictionary to store extracted values`
- **See:** [utils.py docs](./utils_docs.md)

### `def`
- **Occurrences:** 3
- **Context:** `def read_file(file_path: str) -> str:`
- **See:** [utils.py docs](./utils_docs.md)

### `dictionary`
- **Occurrences:** 3
- **Context:** `# Dictionary to store extracted values`
- **See:** [utils.py docs](./utils_docs.md)

### `dotall`
- **Occurrences:** 5
- **Context:** `memory_match = re.search(r"<Memory>(.*?)<\/Memory>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)


## E

### `Evaluate`
- **Occurrences:** 4
- **Context:** `# Extract Evaluate`
- **See:** [utils.py docs](./utils_docs.md)

### `Extract`
- **Occurrences:** 5
- **Context:** `# Extract Memory`
- **See:** [utils.py docs](./utils_docs.md)

### `evaluate`
- **Occurrences:** 4
- **Context:** `# Extract Evaluate`
- **See:** [utils.py docs](./utils_docs.md)

### `evaluate_match`
- **Occurrences:** 3
- **Context:** `evaluate_match = re.search(r"<Evaluate>(.*?)<\/Evaluate>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except (ValueError, SyntaxError):`
- **See:** [utils.py docs](./utils_docs.md)

### `extract`
- **Occurrences:** 5
- **Context:** `# Extract Memory`
- **See:** [utils.py docs](./utils_docs.md)

### `extract_agent_data`
- **Occurrences:** 1
- **Context:** `def extract_agent_data(message: BaseMessage) -> AgentData:`
- **See:** [utils.py docs](./utils_docs.md)

### `extracted`
- **Occurrences:** 1
- **Context:** `# Dictionary to store extracted values`
- **See:** [utils.py docs](./utils_docs.md)


## F

### `file`
- **Occurrences:** 2
- **Context:** `with open(file_path, 'r') as file:`
- **See:** [utils.py docs](./utils_docs.md)

### `file_path`
- **Occurrences:** 2
- **Context:** `def read_file(file_path: str) -> str:`
- **See:** [utils.py docs](./utils_docs.md)


## G

### `group`
- **Occurrences:** 5
- **Context:** `result['memory'] = memory_match.group(1).strip()`
- **See:** [utils.py docs](./utils_docs.md)


## H

### `HumanMessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)

### `humanmessage`
- **Occurrences:** 3
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)


## I

### `Input`
- **Occurrences:** 3
- **Context:** `# Extract and convert Action-Input to a dictionary`
- **See:** [utils.py docs](./utils_docs.md)

### `image`
- **Occurrences:** 2
- **Context:** `def image_message(prompt,image)->HumanMessage:`
- **See:** [utils.py docs](./utils_docs.md)

### `image_message`
- **Occurrences:** 1
- **Context:** `def image_message(prompt,image)->HumanMessage:`
- **See:** [utils.py docs](./utils_docs.md)

### `image_url`
- **Occurrences:** 2
- **Context:** `"type": "image_url",`
- **See:** [utils.py docs](./utils_docs.md)

### `input`
- **Occurrences:** 3
- **Context:** `# Extract and convert Action-Input to a dictionary`
- **See:** [utils.py docs](./utils_docs.md)

### `issue`
- **Occurrences:** 1
- **Context:** `# If there's an issue with conversion, store it as raw string`
- **See:** [utils.py docs](./utils_docs.md)


## L

### `langchain_core`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)

### `langchain_core.messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)

### `literal_eval`
- **Occurrences:** 2
- **Context:** `# Convert string to dictionary safely using ast.literal_eval`
- **See:** [utils.py docs](./utils_docs.md)


## M

### `Memory`
- **Occurrences:** 4
- **Context:** `# Extract Memory`
- **See:** [utils.py docs](./utils_docs.md)

### `memory`
- **Occurrences:** 4
- **Context:** `# Extract Memory`
- **See:** [utils.py docs](./utils_docs.md)

### `memory_match`
- **Occurrences:** 3
- **Context:** `memory_match = re.search(r"<Memory>(.*?)<\/Memory>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `message`
- **Occurrences:** 2
- **Context:** `def extract_agent_data(message: BaseMessage) -> AgentData:`
- **See:** [utils.py docs](./utils_docs.md)

### `messages`
- **Occurrences:** 1
- **Context:** `from langchain_core.messages import BaseMessage,HumanMessage`
- **See:** [utils.py docs](./utils_docs.md)

### `model_validate`
- **Occurrences:** 1
- **Context:** `return  AgentData.model_validate(result)`
- **See:** [utils.py docs](./utils_docs.md)


## N

### `Name`
- **Occurrences:** 4
- **Context:** `# Extract Action-Name`
- **See:** [utils.py docs](./utils_docs.md)

### `name`
- **Occurrences:** 4
- **Context:** `# Extract Action-Name`
- **See:** [utils.py docs](./utils_docs.md)


## O

### `open`
- **Occurrences:** 1
- **Context:** `with open(file_path, 'r') as file:`
- **See:** [utils.py docs](./utils_docs.md)


## P

### `params`
- **Occurrences:** 2
- **Context:** `action['params'] = ast.literal_eval(action_input_str)`
- **See:** [utils.py docs](./utils_docs.md)

### `prompt`
- **Occurrences:** 2
- **Context:** `def image_message(prompt,image)->HumanMessage:`
- **See:** [utils.py docs](./utils_docs.md)


## R

### `raw`
- **Occurrences:** 1
- **Context:** `# If there's an issue with conversion, store it as raw string`
- **See:** [utils.py docs](./utils_docs.md)

### `read`
- **Occurrences:** 1
- **Context:** `return file.read()`
- **See:** [utils.py docs](./utils_docs.md)

### `read_file`
- **Occurrences:** 1
- **Context:** `def read_file(file_path: str) -> str:`
- **See:** [utils.py docs](./utils_docs.md)

### `result`
- **Occurrences:** 6
- **Context:** `result = {}`
- **See:** [utils.py docs](./utils_docs.md)


## S

### `SyntaxError`
- **Occurrences:** 1
- **Context:** `except (ValueError, SyntaxError):`
- **See:** [utils.py docs](./utils_docs.md)

### `safely`
- **Occurrences:** 1
- **Context:** `# Convert string to dictionary safely using ast.literal_eval`
- **See:** [utils.py docs](./utils_docs.md)

### `search`
- **Occurrences:** 5
- **Context:** `memory_match = re.search(r"<Memory>(.*?)<\/Memory>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `store`
- **Occurrences:** 2
- **Context:** `# Dictionary to store extracted values`
- **See:** [utils.py docs](./utils_docs.md)

### `str`
- **Occurrences:** 2
- **Context:** `def read_file(file_path: str) -> str:`
- **See:** [utils.py docs](./utils_docs.md)

### `string`
- **Occurrences:** 2
- **Context:** `# Convert string to dictionary safely using ast.literal_eval`
- **See:** [utils.py docs](./utils_docs.md)

### `strip`
- **Occurrences:** 5
- **Context:** `result['memory'] = memory_match.group(1).strip()`
- **See:** [utils.py docs](./utils_docs.md)

### `syntaxerror`
- **Occurrences:** 1
- **Context:** `except (ValueError, SyntaxError):`
- **See:** [utils.py docs](./utils_docs.md)


## T

### `Thought`
- **Occurrences:** 4
- **Context:** `# Extract Thought`
- **See:** [utils.py docs](./utils_docs.md)

### `text`
- **Occurrences:** 8
- **Context:** `text = message.content`
- **See:** [utils.py docs](./utils_docs.md)

### `there`
- **Occurrences:** 1
- **Context:** `# If there's an issue with conversion, store it as raw string`
- **See:** [utils.py docs](./utils_docs.md)

### `thought`
- **Occurrences:** 4
- **Context:** `# Extract Thought`
- **See:** [utils.py docs](./utils_docs.md)

### `thought_match`
- **Occurrences:** 3
- **Context:** `thought_match = re.search(r"<Thought>(.*?)<\/Thought>", text, re.DOTALL)`
- **See:** [utils.py docs](./utils_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [utils.py docs](./utils_docs.md)

### `type`
- **Occurrences:** 2
- **Context:** `"type": "text",`
- **See:** [utils.py docs](./utils_docs.md)


## U

### `using`
- **Occurrences:** 1
- **Context:** `# Convert string to dictionary safely using ast.literal_eval`
- **See:** [utils.py docs](./utils_docs.md)


## V

### `ValueError`
- **Occurrences:** 1
- **Context:** `except (ValueError, SyntaxError):`
- **See:** [utils.py docs](./utils_docs.md)

### `valueerror`
- **Occurrences:** 1
- **Context:** `except (ValueError, SyntaxError):`
- **See:** [utils.py docs](./utils_docs.md)

### `values`
- **Occurrences:** 1
- **Context:** `# Dictionary to store extracted values`
- **See:** [utils.py docs](./utils_docs.md)

### `views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.views import AgentData`
- **See:** [utils.py docs](./utils_docs.md)


## W

### `windows_use`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.views import AgentData`
- **See:** [utils.py docs](./utils_docs.md)

### `windows_use.agent.views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.views import AgentData`
- **See:** [utils.py docs](./utils_docs.md)

