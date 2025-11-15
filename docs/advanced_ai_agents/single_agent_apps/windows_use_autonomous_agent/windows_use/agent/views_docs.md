# views.py Documentation
**File Path:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/views.py`
**Size:** 1537 bytes
**Last Modified:** 2025-11-15T12:51:45.736495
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
- **Lines:** 51
- **Characters:** 1537

## Source Code
```python
from langchain_core.messages.base import BaseMessage
from pydantic import BaseModel,Field
from typing import Optional
from uuid import uuid4

class AgentState(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    consecutive_failures: int = 0
    result: str = ''
    agent_data: 'AgentData' = None
    messages: list[BaseMessage] =  Field(default_factory=list)
    previous_observation: str = None

    def is_done(self):
        return self.agent_data is not None and self.agent_data.action.name == 'Done Tool'

    def initialize_state(self, messages: list[BaseMessage]):
        self.consecutive_failures = 0
        self.result = ""
        self.messages = messages

    def update_state(self, agent_data: 'AgentData' = None, observation: str = None, result: str = None, messages: list[BaseMessage] = None):
        self.result = result
        self.previous_observation = observation
        self.agent_data = agent_data
        self.messages.extend(messages or [])

class AgentStep(BaseModel):
    step_number: int=0
    max_steps: int

    def is_last_step(self):
        return self.step_number >= self.max_steps-1
    
    def increment_step(self):
        self.step_number += 1
    
class AgentResult(BaseModel):
    is_done:bool|None=False
    content:str|None=None
    error:str|None=None

class Action(BaseModel):
    name:str
    params: dict

class AgentData(BaseModel):
    evaluate: Optional[str]=None
    memory: Optional[str]=None
    thought: Optional[str]=None
    action: Optional[Action]=None

```

## Overview

This Python file contains:
- 5 class(es)
- 5 function(s)
- 4 import statement(s)

## Detailed Analysis

### Class: `AgentState`
Methods: `is_done`, `initialize_state`, `update_state`, `is_last_step`, `increment_step`

### Class: `AgentStep`
Methods: `is_last_step`, `increment_step`

### Class: `AgentResult`

### Class: `Action`

### Class: `AgentData`


## Dependencies
- `langchain_core.messages.base`
- `pydantic`
- `typing`
- `uuid`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/` - [View folder docs](../advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/index.md)

**Potential test file:** `views_test.py`

