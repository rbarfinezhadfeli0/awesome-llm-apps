# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/8_handoffs_delegation/8_2_advanced_handoffs/agent.py`
**Size:** 2618 bytes
**Last Modified:** 2025-11-15T12:51:46.065500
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
- **Lines:** 73
- **Characters:** 2611

## Source Code
```python
from agents import Agent, Runner, handoff, RunContextWrapper
from agents.extensions import handoff_filters
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from pydantic import BaseModel
import asyncio

# Define structured input for escalation handoff
class EscalationData(BaseModel):
    reason: str
    priority: str
    customer_id: str

# Create specialized agents
escalation_agent = Agent(
    name="Escalation Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You handle escalated customer issues. You have access to additional tools and authority
    to resolve complex problems that first-level support cannot handle.
    """
)

# Callback function for escalation tracking
async def on_escalation_handoff(ctx: RunContextWrapper[None], input_data: EscalationData):
    """Callback executed when escalation handoff is triggered"""
    print(f"🚨 ESCALATION ALERT:")
    print(f"   Reason: {input_data.reason}")
    print(f"   Priority: {input_data.priority}")
    print(f"   Customer ID: {input_data.customer_id}")

# Create advanced handoff with custom configuration
escalation_handoff = handoff(
    agent=escalation_agent,
    tool_name_override="escalate_to_manager",
    tool_description_override="Escalate complex issues that require manager intervention",
    on_handoff=on_escalation_handoff,
    input_type=EscalationData  # Structured input required
)

# Advanced triage agent
root_agent = Agent(
    name="Advanced Triage Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are an advanced customer service agent with escalation capabilities.
    
    Handle most issues yourself, but use escalations for:
    - Angry customers or complex complaints
    - Issues requiring refunds > $100
    - Technical problems you cannot resolve
    
    When escalating, provide reason, priority (low/medium/high), and customer_id.
    """,
    handoffs=[escalation_handoff]
)

# Example usage
async def main():
    print("⚡ OpenAI Agents SDK - Advanced Handoffs")
    print("=" * 50)
    
    # Test escalation with structured input
    print("=== Escalation with Structured Input ===")
    result = await Runner.run(
        root_agent,
        """I am absolutely furious! Your service has been down for 3 days and I've lost thousands 
        of dollars in business. I want a full refund of my annual subscription ($299) and 
        compensation for my losses. My customer ID is CUST-789123."""
    )
    print(f"Response: {result.final_output}")
    
    print("\n✅ Advanced handoffs tutorial complete!")

if __name__ == "__main__":
    asyncio.run(main())

```

## Overview
    You handle escalated customer issues. You have access to additional tools and authority
    to resolve complex problems that first-level support cannot handle.
    

This Python file contains:
- 1 class(es)
- 2 function(s)
- 5 import statement(s)

## Detailed Analysis

### Class: `EscalationData`


## Dependencies
- `agents`
- `agents.extensions`
- `agents.extensions.handoff_prompt`
- `pydantic`
- `asyncio`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/8_handoffs_delegation/8_2_advanced_handoffs/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/8_handoffs_delegation/8_2_advanced_handoffs/index.md)

**Potential test file:** `agent_test.py`

