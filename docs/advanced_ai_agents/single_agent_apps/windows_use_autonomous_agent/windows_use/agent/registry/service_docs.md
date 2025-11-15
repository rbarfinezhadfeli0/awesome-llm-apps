# service.py Documentation
**File Path:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/registry/service.py`
**Size:** 1496 bytes
**Last Modified:** 2025-11-15T12:51:45.733495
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
- **Lines:** 42
- **Characters:** 1496

## Source Code
```python
from windows_use.agent.registry.views import Tool as ToolData, ToolResult
from windows_use.desktop import Desktop
from langchain.tools import Tool
from textwrap import dedent

class Registry:
    def __init__(self,tools:list[Tool]):
        self.tools=tools
        self.tools_registry=self.registry()

    def tool_prompt(self, tool_name: str) -> str:
        tool = self.tools_registry.get(tool_name)
        return dedent(f"""
        Tool Name: {tool.name}
        Description: {tool.description}
        Parameters: {tool.params}
        """)

    def registry(self):
        return {tool.name: ToolData(
            name=tool.name,
            description=tool.description,
            params=tool.args,
            function=tool.run
        ) for tool in self.tools}
    
    def get_tools_prompt(self) -> str:
        tools_prompt = [self.tool_prompt(tool.name) for tool in self.tools]
        return dedent(f"""
        Available Tools:
        {'\n\n'.join(tools_prompt)}
        """)
    
    def execute(self, tool_name: str, desktop: Desktop, **kwargs) -> ToolResult:
        tool = self.tools_registry.get(tool_name)
        if tool is None:
            return ToolResult(is_success=False, error=f"Tool '{tool_name}' not found.")
        try:
            content = tool.function(tool_input={'desktop':desktop}|kwargs)
            return ToolResult(is_success=True, content=content)
        except Exception as error:
            return ToolResult(is_success=False, error=str(error))
```

## Overview
        Tool Name: {tool.name}
        Description: {tool.description}
        Parameters: {tool.params}
        

This Python file contains:
- 1 class(es)
- 5 function(s)
- 4 import statement(s)

## Detailed Analysis

### Class: `Registry`
Methods: `__init__`, `registry`


## Dependencies
- `windows_use.agent.registry.views`
- `windows_use.desktop`
- `langchain.tools`
- `textwrap`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/registry/` - [View folder docs](../advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/registry/index.md)

**Potential test file:** `service_test.py`

