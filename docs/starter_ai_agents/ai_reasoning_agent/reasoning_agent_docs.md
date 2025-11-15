# reasoning_agent.py Documentation
**File Path:** `starter_ai_agents/ai_reasoning_agent/reasoning_agent.py`
**Size:** 643 bytes
**Last Modified:** 2025-11-15T12:51:46.115501
**Extension:** `.py`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Python Script
- **Lines:** 19
- **Characters:** 643

## Source Code
```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from rich.console import Console

regular_agent = Agent(model=OpenAIChat(id="gpt-4o-mini"), markdown=True)
console = Console()
reasoning_agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    reasoning=True,
    markdown=True,
    structured_outputs=True,
)

task = "How many 'r' are in the word 'supercalifragilisticexpialidocious'?"

console.rule("[bold green]Regular Agent[/bold green]")
regular_agent.print_response(task, stream=True)
console.rule("[bold yellow]Reasoning Agent[/bold yellow]")
reasoning_agent.print_response(task, stream=True, show_full_reasoning=True)
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `agno.models.openai`
- `rich.console`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `starter_ai_agents/ai_reasoning_agent/` - [View folder docs](../starter_ai_agents/ai_reasoning_agent/index.md)

**Potential test file:** `reasoning_agent_test.py`

