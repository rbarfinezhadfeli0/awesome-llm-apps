# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_1_support_ticket_agent/README.md`
**Size:** 1870 bytes
**Last Modified:** 2025-11-15T12:51:46.041500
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
- **Lines:** 59
- **Characters:** 1855

## Source Code
```markdown
# Support Ticket Agent

A structured output agent demonstrating Pydantic schema-based responses for customer support ticket creation.

## 🎯 What This Demonstrates

- **Structured Output**: Using Pydantic models to define response schemas
- **Enum Types**: Priority levels with controlled values
- **Optional Fields**: Flexible schema with required and optional properties
- **Field Validation**: Input validation and description metadata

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
   
   result = Runner.run_sync(root_agent, "I can't log into my account and it's urgent!")
   print(result.final_output)  # Returns SupportTicket object
   ```

## 💡 Key Concepts

- **Pydantic Models**: Defining structured response schemas
- **Enum Validation**: Priority levels (low, medium, high, critical)
- **Field Descriptions**: Helping the LLM understand field requirements
- **Optional Fields**: Handling optional vs required data

## 🧪 Example Usage

```python
# The agent will return a SupportTicket object like:
{
    "title": "Account Login Issue",
    "description": "User unable to access account",
    "priority": "high",
    "category": "account_access",
    "steps_to_reproduce": ["Go to login page", "Enter credentials", "Error occurs"],
    "estimated_resolution_time": "2-4 hours"
}
```

## 🔗 Next Steps

- [Product Review Agent](../2_2_product_review_agent/README.md) - Complex structured output
- [Email Generator Agent](../2_3_email_generator_agent/README.md) - Simple structured output
- [Tutorial 3: Tool Using Agent](../../3_tool_using_agent/README.md) - Adding tools to agents

```

## Overview

This Markdown document contains:
- 7 heading(s)
- 3 link(s)

## Detailed Analysis

### Document Structure
- Support Ticket Agent
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
  - 🧪 Example Usage
- The agent will return a SupportTicket object like:
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_1_support_ticket_agent/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_1_support_ticket_agent/index.md)

**Potential test file:** `README_test.md`

