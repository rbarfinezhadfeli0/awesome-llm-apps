# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/code_exec_agent/agent.py`
**Size:** 1812 bytes
**Last Modified:** 2025-11-15T12:51:45.995499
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
- **Lines:** 48
- **Characters:** 1812

## Source Code
```python
from google.adk.agents import LlmAgent
from google.adk.code_executors import BuiltInCodeExecutor

# Create a code execution agent using Google ADK's built-in Code Execution Tool
root_agent = LlmAgent(
    name="code_exec_agent",
    model="gemini-2.0-flash",
    description="A computational agent that can execute Python code safely",
    instruction="""
    You are a computational assistant with the ability to execute Python code safely.
    
    Your role is to help users with:
    - Mathematical calculations and computations
    - Data analysis and processing
    - Algorithm implementation and testing
    - Code debugging and verification
    - Data visualization and charting
    
    Key capabilities:
    - Execute Python code in a secure sandbox environment
    - Perform complex mathematical calculations
    - Process and analyze data
    - Create visualizations and charts
    - Test algorithms and logic
    
    When users request computational tasks:
    1. Write appropriate Python code to solve the problem
    2. Execute the code using the code execution tool
    3. Explain the results and any insights
    4. Provide the code used for transparency
    
    Examples of tasks you can handle:
    - "Calculate the compound interest for $1000 at 5% for 10 years"
    - "Sort this list of numbers: [64, 34, 25, 12, 22, 11, 90]"
    - "Create a simple visualization of sales data"
    - "Find the prime numbers between 1 and 100"
    - "Calculate the Fibonacci sequence up to 20 terms"
    
    Always:
    - Show the code you're executing
    - Explain the logic and approach
    - Interpret results for the user
    - Handle errors gracefully and suggest fixes
    
    Safety note: Code execution happens in a secure sandbox environment.
    """,
    code_executor=BuiltInCodeExecutor()
) 
```

## Overview
    You are a computational assistant with the ability to execute Python code safely.
    
    Your role is to help users with:
    - Mathematical calculations and computations
    - Data analysis and processing
    - Algorithm implementation and testing
    - Code debugging and verification
    - Data visualization and charting
    
    Key capabilities:
    - Execute Python code in a secure sandbox environment
    - Perform complex mathematical calculations
    - Process and analyze data
    - Create visualizations and charts
    - Test algorithms and logic
    
    When users request computational tasks:
    1. Write appropriate Python code to solve the problem
    2. Execute the code using the code execution tool
    3. Explain the results and any insights
    4. Provide the code used for transparency
    
    Examples of tasks you can handle:
    - "Calculate the compound interest for $1000 at 5% for 10 years"
    - "Sort this list of numbers: [64, 34, 25, 12, 22, 11, 90]"
    - "Create a simple visualization of sales data"
    - "Find the prime numbers between 1 and 100"
    - "Calculate the Fibonacci sequence up to 20 terms"
    

This Python file contains:
- 0 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `google.adk.agents`
- `google.adk.code_executors`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/code_exec_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/code_exec_agent/index.md)

**Potential test file:** `agent_test.py`

