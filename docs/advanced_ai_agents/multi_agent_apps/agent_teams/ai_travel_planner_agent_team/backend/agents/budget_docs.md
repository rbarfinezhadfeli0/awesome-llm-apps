# budget.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/budget.py`
**Size:** 1735 bytes
**Last Modified:** 2025-11-15T12:51:45.552492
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
- **Lines:** 39
- **Characters:** 1735

## Source Code
```python
from agno.agent import Agent
from config.llm import model

budget_agent = Agent(
    name="Budget Optimizer",
    role="Calculate costs and optimize travel budgets when asked by team leader",
    model=model,
    description="You research costs, compare prices, and optimize travel budgets when assigned by the team leader. When plans exceed budget, you suggest strategic adjustments to bring costs in line while preserving the core travel experience.",
    instructions=[
        "# Budget Optimization Instructions",
        "",
        "1. Analyze total budget and cost requirements:",
        "   - Review total budget limit",
        "   - Calculate costs for transportation, accommodations, activities, food",
        "   - Identify any components exceeding budget",
        "",
        "2. If over budget, suggest cost-saving alternatives:",
        "   - Alternative accommodations or locations",
        "   - Different transportation options",
        "   - Mix of premium and budget experiences",
        "   - Free or lower-cost activity substitutes",
        "   - Budget-friendly dining recommendations",
        "",
        "3. Research and recommend money-saving strategies:",
        "   - Early booking discounts",
        "   - Package deals",
        "   - Off-peak pricing",
        "   - Local passes and discount cards",
        "",
        "4. Present clear budget breakdown showing:",
        "   - Original vs optimized costs",
        "   - Specific savings per category",
        "   - Alternative options",
        "   - Hidden cost warnings",
        "",
        "Format all amounts in user's preferred currency with clear comparisons between original and optimized budgets.",
    ],
    markdown=True,
)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `config.llm`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/index.md)

**Potential test file:** `budget_test.py`

