# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_2_builtin_tools/README.md`
**Size:** 1695 bytes
**Last Modified:** 2025-11-15T12:51:46.046500
**Extension:** `.md`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Markdown Documentation
- **Lines:** 56
- **Characters:** 1680

## Source Code
```markdown
# Built-in Tools Agent

Demonstrates using OpenAI Agents SDK built-in tools like WebSearchTool and CodeInterpreterTool.

## 🎯 What This Demonstrates

- **WebSearchTool**: Real-time web search capabilities
- **CodeInterpreterTool**: Code execution and mathematical computation
- **Built-in Tool Integration**: Using pre-configured SDK tools
- **Tool Combination**: Leveraging multiple tools in one agent

## 🚀 Quick Start

1. **Install OpenAI Agents SDK**:
   ```bash
   pip install openai-agents
   ```

2. **Set up environment**:
   ```bash
   cp ../env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Run the agent**:
   ```python
   from agents import Runner
   from agent import root_agent
   
   result = Runner.run_sync(root_agent, "What's the latest news about AI and calculate 15% of 200?")
   print(result.final_output)
   ```

## 💡 Key Concepts

- **WebSearchTool()**: Search the web for current information
- **CodeInterpreterTool()**: Execute Python code and calculations
- **Tool Instantiation**: Creating tool instances with default configurations
- **Multi-tool Agents**: Combining different tool types

## 🧪 Available Tools

### WebSearchTool
- Search for current information on the internet
- Useful for factual questions requiring recent data
- Automatically formats search results for agent use

### CodeInterpreterTool
- Execute Python code in a secure environment
- Perfect for mathematical calculations
- Can handle data analysis and complex computations

## 🔗 Next Steps

- [Function Tools](../3_1_function_tools/README.md) - Custom function tools
- [Agents as Tools](../3_3_agents_as_tools/README.md) - Advanced orchestration patterns

```

## Overview

This Markdown document contains:
- 8 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
- Built-in Tools Agent
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
  - 🧪 Available Tools
    - WebSearchTool
    - CodeInterpreterTool
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_2_builtin_tools/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_2_builtin_tools/index.md)

**Potential test file:** `README_test.md`

