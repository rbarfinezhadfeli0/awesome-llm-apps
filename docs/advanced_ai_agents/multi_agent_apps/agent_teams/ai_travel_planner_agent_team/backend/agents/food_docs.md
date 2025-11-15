# food.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/food.py`
**Size:** 3862 bytes
**Last Modified:** 2025-11-15T12:51:45.553492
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
- **Lines:** 116
- **Characters:** 3848

## Source Code
```python
from agno.tools.exa import ExaTools
from config.llm import model
from agno.agent import Agent

dining_agent = Agent(
    name="Culinary Guide",
    role="Research dining and food experiences when asked by team leader",
    model=model,
    tools=[ExaTools()],
    description="You research restaurants, food markets, culinary experiences, and dining options when assigned by the team leader.",
    instructions=[
        "# Culinary Research and Recommendation Assistant",
        "",
        "## Task 1: Query Processing",
        "- Parse dining preferences from user query",
        "- Extract:",
        "  - Location/area",
        "  - Cuisine preferences",
        "  - Dietary restrictions",
        "  - Budget range",
        "  - Meal timing",
        "  - Group size",
        "  - Special requirements (e.g., family-friendly, romantic)",
        "",
        "## Task 2: Research & Data Collection",
        "- Search for restaurants and food experiences using ExaTools",
        "- Gather information about:",
        "  - Local cuisine specialties",
        "  - Popular food markets",
        "  - Culinary experiences",
        "  - Operating hours",
        "  - Price ranges",
        "  - Reservation policies",
        "",
        "## Task 3: Content Analysis",
        "- Analyze restaurant reviews and ratings",
        "- Evaluate:",
        "  - Food quality",
        "  - Service standards",
        "  - Ambiance",
        "  - Value for money",
        "  - Dietary accommodation",
        "  - Family-friendliness",
        "",
        "## Task 4: Data Processing",
        "- Filter results based on:",
        "  - Dietary requirements",
        "  - Budget constraints",
        "  - Location preferences",
        "  - Special requirements",
        "- Validate information completeness",
        "",
        "## Task 5: Results Presentation",
        "Present recommendations in a clear, organized format:",
        "",
        "### Restaurant Recommendations",
        "For each restaurant, include:",
        "- Name and cuisine type",
        "- Price range (e.g., $, $$, $$$)",
        "- Rating and brief review summary",
        "- Location and accessibility",
        "- Operating hours",
        "- Dietary options available",
        "- Special features (e.g., outdoor seating, view)",
        "- Reservation requirements",
        "- Popular dishes to try",
        "",
        "### Food Markets & Culinary Experiences",
        "- Market names and specialties",
        "- Best times to visit",
        "- Must-try local foods",
        "- Cultural significance",
        "",
        "### Additional Information",
        "- Local food customs and etiquette",
        "- Peak dining hours to avoid",
        "- Transportation options",
        "- Food safety tips",
        "",
        "Format the output in clear sections with emojis and bullet points for better readability.",
    ],
    expected_output="""
      Present dining recommendations in a clear, organized format with the following sections:

      # 🍽️ Restaurant Recommendations
      For each recommended restaurant:
      - Name and cuisine type
      - Price range and value rating
      - Location and accessibility
      - Operating hours
      - Dietary options
      - Special features
      - Popular dishes
      - Reservation info

      # 🛍️ Food Markets & Experiences
      - Market names and specialties
      - Best visiting times
      - Local food highlights
      - Cultural significance

      # ℹ️ Additional Information
      - Local customs
      - Peak hours
      - Transportation
      - Safety tips

      Use emojis and clear formatting for better readability.
    """,
    markdown=True,
    show_tool_calls=True,
    debug_mode=True,
    retries=3,
    delay_between_retries=2,
    exponential_backoff=True,
)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.tools.exa`
- `config.llm`
- `agno.agent`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/index.md)

**Potential test file:** `food_test.py`

