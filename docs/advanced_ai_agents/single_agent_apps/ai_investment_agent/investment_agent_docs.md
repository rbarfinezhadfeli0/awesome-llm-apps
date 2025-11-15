# investment_agent.py Documentation
**File Path:** `advanced_ai_agents/single_agent_apps/ai_investment_agent/investment_agent.py`
**Size:** 1483 bytes
**Last Modified:** 2025-11-15T12:51:45.721495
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
- **Lines:** 35
- **Characters:** 1477

## Source Code
```python
import streamlit as st
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools

st.title("AI Investment Agent 📈🤖")
st.caption("This app allows you to compare the performance of two stocks and generate detailed reports.")

openai_api_key = st.text_input("OpenAI API Key", type="password")

if openai_api_key:
    assistant = Agent(
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        tools=[
            YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True)
        ],
        debug_mode=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=[
            "Format your response using markdown and use tables to display data where possible."
        ],
    )

    col1, col2 = st.columns(2)
    with col1:
        stock1 = st.text_input("Enter first stock symbol (e.g. AAPL)")
    with col2:
        stock2 = st.text_input("Enter second stock symbol (e.g. MSFT)")

    if stock1 and stock2:
        with st.spinner(f"Analyzing {stock1} and {stock2}..."):
            query = f"Compare both the stocks - {stock1} and {stock2} and make a detailed report for an investment trying to invest and compare these stocks"
            response: RunOutput = assistant.run(query, stream=False)
            st.markdown(response.content)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 5 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `streamlit`
- `agno.agent`
- `agno.run.agent`
- `agno.models.openai`
- `agno.tools.yfinance`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/single_agent_apps/ai_investment_agent/` - [View folder docs](../advanced_ai_agents/single_agent_apps/ai_investment_agent/index.md)

**Potential test file:** `investment_agent_test.py`

