# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/README.md`
**Size:** 2181 bytes
**Last Modified:** 2025-11-15T12:51:46.047500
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
- **Lines:** 70
- **Characters:** 2166

## Source Code
```markdown
# Agents as Tools

Demonstrates advanced orchestration patterns where agents are used as tools by other agents.

## 🎯 What This Demonstrates

- **Agent.as_tool()**: Converting agents to tools for orchestration
- **Custom Agent Tools**: Using `@function_tool` with `Runner.run()`
- **Multi-Agent Workflows**: Coordinating multiple specialized agents
- **Custom Configuration**: Per-agent settings like max_turns and run_config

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

3. **Run basic orchestration**:
   ```python
   from agents import Runner
   from agent import root_agent
   
   result = Runner.run_sync(root_agent, "Say 'Hello, how are you?' in Spanish.")
   print(result.final_output)
   ```

4. **Try advanced orchestration**:
   ```python
   from advanced_agent import advanced_orchestrator
   
   result = Runner.run_sync(advanced_orchestrator, "Research the benefits of AI in healthcare.")
   print(result.final_output)
   ```

## 💡 Key Concepts

### Basic Agent Tools (`agent.py`)
- **Agent.as_tool()**: Simple agent-to-tool conversion
- **Translation Orchestration**: Multiple language agents coordinated
- **Tool Naming**: Custom tool names and descriptions

### Advanced Agent Tools (`advanced_agent.py`)
- **@function_tool with Runner.run()**: Custom agent tool implementations
- **Custom Configuration**: Per-run settings (max_turns, temperature)
- **Research-Writing Pipeline**: Complex multi-stage workflows

## 🧪 Available Patterns

### Basic Orchestration
- Spanish translation agent
- French translation agent
- Orchestrator coordinates language tasks

### Advanced Orchestration  
- Research agent for information gathering
- Writing agent for content creation
- Custom tool functions with Runner configuration

## 🔗 Next Steps

- [Function Tools](../3_1_function_tools/README.md) - Custom function tools
- [Built-in Tools](../3_2_builtin_tools/README.md) - SDK provided tools
- [Tutorial 4: Running Agents](../../4_running_agents/README.md) - Advanced execution patterns

```

## Overview

This Markdown document contains:
- 10 heading(s)
- 3 link(s)

## Detailed Analysis

### Document Structure
- Agents as Tools
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
    - Basic Agent Tools (`agent.py`)
    - Advanced Agent Tools (`advanced_agent.py`)
  - 🧪 Available Patterns
    - Basic Orchestration
    - Advanced Orchestration  
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/index.md)

**Potential test file:** `README_test.md`

