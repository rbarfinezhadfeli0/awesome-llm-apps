# xai_finance_agent.py Documentation
**File Path:** `starter_ai_agents/xai_finance_agent/xai_finance_agent.py`
**Size:** 804 bytes
**Last Modified:** 2025-11-15T12:51:46.121501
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
- **Lines:** 23
- **Characters:** 804

## Source Code
```python
# import necessary python libraries
from agno.agent import Agent
from agno.models.xai import xAI
from agno.tools.yfinance import YFinanceTools
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.os import AgentOS

# create the AI finance agent
agent = Agent(
    name="xAI Finance Agent",
    model = xAI(id="grok-beta"),
    tools=[DuckDuckGoTools(), YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True)],
    instructions = ["Always use tables to display financial/numerical data. For text data use bullet points and small paragrpahs."],
    debug_mode = True,
    markdown = True,
    )

# UI for finance agent
agent_os = AgentOS(agents=[agent])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="xai_finance_agent:app", reload=True)
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 5 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `agno.models.xai`
- `agno.tools.yfinance`
- `agno.tools.duckduckgo`
- `agno.os`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `starter_ai_agents/xai_finance_agent/` - [View folder docs](../starter_ai_agents/xai_finance_agent/index.md)

**Potential test file:** `xai_finance_agent_test.py`

