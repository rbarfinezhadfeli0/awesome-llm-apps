# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_1_execution_methods/README.md`
**Size:** 1298 bytes
**Last Modified:** 2025-11-15T12:51:46.050500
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
- **Lines:** 45
- **Characters:** 1286

## Source Code
```markdown
# Execution Methods

Demonstrates the three execution methods available in the OpenAI Agents SDK: sync, async, and streaming.

## 🎯 What This Demonstrates

- **Runner.run()**: Asynchronous execution for non-blocking operations
- **Runner.run_sync()**: Synchronous execution for simple blocking calls
- **Runner.run_streamed()**: Streaming execution for real-time responses
- **Performance Comparison**: When to use each method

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
   
   # Test sync execution
   result = root_agent.sync_execution_example()
   print(result)
   ```

## 💡 Key Concepts

- **Sync Execution**: Blocks until completion, simple to use
- **Async Execution**: Non-blocking, enables concurrency
- **Streaming Execution**: Real-time response processing
- **Use Case Selection**: Choose based on application needs

## 🔗 Next Steps

- [Conversation Management](../4_2_conversation_management/README.md) - Threading and sessions
- [Run Configuration](../4_3_run_configuration/README.md) - Advanced settings

```

## Overview

This Markdown document contains:
- 5 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
- Execution Methods
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_1_execution_methods/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_1_execution_methods/index.md)

**Potential test file:** `README_test.md`

