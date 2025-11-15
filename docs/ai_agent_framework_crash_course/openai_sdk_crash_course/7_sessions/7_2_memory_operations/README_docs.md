# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_2_memory_operations/README.md`
**Size:** 1895 bytes
**Last Modified:** 2025-11-15T12:51:46.059500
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
- **Lines:** 69
- **Characters:** 1880

## Source Code
```markdown
# Memory Operations

Demonstrates advanced session memory operations including item manipulation, conversation corrections, and session management.

## 🎯 What This Demonstrates

- **get_items()**: Retrieving conversation history programmatically
- **add_items()**: Manually adding conversation items
- **pop_item()**: Removing and correcting conversation turns
- **clear_session()**: Resetting conversation history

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
   from agent import basic_memory_operations, conversation_corrections
   
   # Test memory operations
   asyncio.run(basic_memory_operations())
   
   # Test conversation corrections
   asyncio.run(conversation_corrections())
   ```

## 💡 Key Concepts

- **Memory Inspection**: Understanding conversation structure
- **Manual Item Management**: Adding custom conversation entries
- **Conversation Corrections**: Undoing and modifying interactions
- **Session Cleanup**: Clearing conversation history

## 🧪 Available Operations

### Basic Memory Operations
- Retrieving conversation items
- Adding custom conversation entries
- Inspecting session contents

### Conversation Corrections
- Using `pop_item()` to undo responses
- Correcting user questions
- Modifying conversation flow

### Session Management
- Clearing conversation history
- Starting fresh conversations
- Managing session lifecycle

### Memory Inspection
- Analyzing conversation structure
- Limiting retrieved items
- Understanding memory patterns

## 🔗 Next Steps

- [Basic Sessions](../7_1_basic_sessions/README.md) - Session fundamentals
- [Multi Sessions](../7_3_multi_sessions/README.md) - Multiple conversation management

```

## Overview

This Markdown document contains:
- 10 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
- Memory Operations
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
  - 🧪 Available Operations
    - Basic Memory Operations
    - Conversation Corrections
    - Session Management
    - Memory Inspection
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_2_memory_operations/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_2_memory_operations/index.md)

**Potential test file:** `README_test.md`

