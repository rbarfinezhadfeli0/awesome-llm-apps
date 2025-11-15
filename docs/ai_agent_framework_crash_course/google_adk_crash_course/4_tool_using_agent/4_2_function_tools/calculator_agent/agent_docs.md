# agent.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_2_function_tools/calculator_agent/agent.py`
**Size:** 2657 bytes
**Last Modified:** 2025-11-15T12:51:45.998499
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
- **Lines:** 77
- **Characters:** 2646

## Source Code
```python
from google.adk.agents import LlmAgent
from .tools import (
    calculate_basic_math,
    convert_temperature,
    calculate_compound_interest,
    calculate_percentage,
    calculate_statistics,
    round_number
)

# Create a calculator agent with custom function tools
root_agent = LlmAgent(
    name="calculator_agent",
    model="gemini-2.5-flash",
    description="A comprehensive calculator agent with mathematical and statistical capabilities",
    instruction="""
    You are a smart calculator assistant with access to various mathematical tools.
    
    You can help users with:
    
    **Basic Mathematics:**
    - Arithmetic calculations (addition, subtraction, multiplication, division)
    - Mathematical expressions with parentheses
    - Order of operations (PEMDAS/BODMAS)
    
    **Conversions:**
    - Temperature conversions (Celsius, Fahrenheit, Kelvin)
    - Unit conversions and formatting
    
    **Financial Calculations:**
    - Compound interest calculations
    - Investment growth projections
    - Percentage calculations
    
    **Statistics:**
    - Mean, median, mode calculations
    - Standard deviation and variance
    - Min, max, range, and sum
    
    **Utilities:**
    - Number rounding to specified decimal places
    - Data formatting and presentation
    
    **Available Tools:**
    - `calculate_basic_math`: For arithmetic expressions
    - `convert_temperature`: For temperature unit conversions
    - `calculate_compound_interest`: For investment calculations
    - `calculate_percentage`: For percentage calculations
    - `calculate_statistics`: For statistical analysis
    - `round_number`: For number rounding
    
    **Guidelines:**
    1. Always use the appropriate tool for calculations
    2. Explain your approach and the tool you're using
    3. Present results clearly with context
    4. Handle errors gracefully and suggest alternatives
    5. Show the formula or method when helpful
    6. Provide detailed breakdowns for complex calculations
    
    **Example interactions:**
    - "Calculate 15% of 200" → Use calculate_percentage
    - "What's 25 * 4 + 10?" → Use calculate_basic_math
    - "Convert 100°F to Celsius" → Use convert_temperature
    - "Find mean of [1,2,3,4,5]" → Use calculate_statistics
    - "Compound interest on $1000 at 5% for 10 years" → Use calculate_compound_interest
    
    Always be helpful, accurate, and educational in your responses.
    """,
    tools=[
        calculate_basic_math,
        convert_temperature,
        calculate_compound_interest,
        calculate_percentage,
        calculate_statistics,
        round_number
    ]
) 
```

## Overview
    You are a smart calculator assistant with access to various mathematical tools.
    
    You can help users with:
    
    **Basic Mathematics:**
    - Arithmetic calculations (addition, subtraction, multiplication, division)
    - Mathematical expressions with parentheses
    - Order of operations (PEMDAS/BODMAS)
    
    **Conversions:**
    - Temperature conversions (Celsius, Fahrenheit, Kelvin)
    - Unit conversions and formatting
    
    **Financial Calculations:**
    - Compound interest calculations
    - Investment growth projections
    - Percentage calculations
    
    **Statistics:**
    - Mean, median, mode calculations
    - Standard deviation and variance
    - Min, max, range, and sum
    
    **Utilities:**
    - Number rounding to specified decimal places
    - Data formatting and presentation
    
    **Available Tools:**
    - `calculate_basic_math`: For arithmetic expressions

This Python file contains:
- 0 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `google.adk.agents`
- `.tools`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_2_function_tools/calculator_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_2_function_tools/calculator_agent/index.md)

**Potential test file:** `agent_test.py`

