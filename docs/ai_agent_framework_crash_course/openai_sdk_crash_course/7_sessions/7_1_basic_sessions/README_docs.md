# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_1_basic_sessions/README.md`
**Size:** 1821 bytes
**Last Modified:** 2025-11-15T12:51:46.058500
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
- **Lines:** 64
- **Characters:** 1806

## Source Code
```markdown
# Basic Sessions

Demonstrates fundamental session memory management with SQLiteSession for automatic conversation history.

## 🎯 What This Demonstrates

- **In-Memory Sessions**: Temporary session storage for development
- **Persistent Sessions**: File-based session storage for production
- **Multi-Turn Conversations**: Automatic context preservation
- **Session Memory**: Eliminating manual `.to_input_list()` handling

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
   import asyncio
   from agent import in_memory_session_example, persistent_session_example
   
   # Test in-memory sessions
   asyncio.run(in_memory_session_example())
   
   # Test persistent sessions
   asyncio.run(persistent_session_example())
   ```

## 💡 Key Concepts

- **SQLiteSession**: Automatic conversation memory management
- **In-Memory vs Persistent**: Choose storage based on use case
- **Session IDs**: Organizing conversations by unique identifiers
- **Automatic Context**: No manual conversation threading required

## 🧪 Available Examples

### In-Memory Sessions
- Temporary conversation storage
- Lost when process ends
- Perfect for development and testing

### Persistent Sessions
- File-based conversation storage
- Survives application restarts
- Essential for production applications

### Multi-Turn Conversations
- Extended conversation flows
- Automatic context preservation
- Natural conversation progression

## 🔗 Next Steps

- [Memory Operations](../7_2_memory_operations/README.md) - Advanced memory manipulation
- [Multi Sessions](../7_3_multi_sessions/README.md) - Managing multiple conversations

```

## Overview

This Markdown document contains:
- 9 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
- Basic Sessions
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
  - 🧪 Available Examples
    - In-Memory Sessions
    - Persistent Sessions
    - Multi-Turn Conversations
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_1_basic_sessions/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_1_basic_sessions/index.md)

**Potential test file:** `README_test.md`

