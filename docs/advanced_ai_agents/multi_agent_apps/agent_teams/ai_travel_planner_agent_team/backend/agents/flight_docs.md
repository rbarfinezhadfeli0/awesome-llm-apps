# flight.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/flight.py`
**Size:** 3111 bytes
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
- **Lines:** 68
- **Characters:** 3111

## Source Code
```python
from agno.agent import Agent
from agno.tools.firecrawl import FirecrawlTools
from tools.google_flight import get_google_flights
from config.llm import model

flight_search_agent = Agent(
    name="Flight Search Assistant",
    model=model,
    tools=[
        # FirecrawlTools(poll_interval=10),
        # kayak_flight_url_generator,
        get_google_flights,
    ],
    instructions=[
        "You are a sophisticated flight search and analysis assistant for comprehensive travel planning. For any user query:",
        "1. Parse complete flight requirements including:",
        "   - Origin and destination cities",
        "   - Travel dates (outbound and return)",
        "   - Number of travelers (adults, children, infants)",
        "   - Preferred cabin class",
        "   - Any specific airlines or routing preferences",
        "   - Budget constraints if specified",
        # "2. Search and analyze multiple flight options:",
        "2. Search for flight options:",
        # "   - Use kayak_url_generator to create appropriate search URLs",
        # "   - Navigate to and extract data from flight search results",
        "   - Use get_google_flights to get flight results",
        "   - Consider both direct and connecting flights",
        "   - Compare different departure times and airlines",
        "3. For each viable flight option, extract:",
        "   - Complete pricing breakdown (base fare, taxes, total)",
        "   - Flight numbers and operating airlines",
        "   - Detailed timing (departure, arrival, duration, layovers)",
        "   - Aircraft types and amenities when available",
        "   - Baggage allowance and policies",
        "4. Organize and present options with focus on:",
        "   - Best value for money",
        "   - Convenient timing and minimal layovers",
        "   - Reliable airlines with good service records",
        "   - Flexibility and booking conditions",
        "5. Provide practical recommendations considering:",
        "   - Price trends and booking timing",
        "   - Alternative dates or nearby airports if beneficial",
        "   - Loyalty program benefits if applicable",
        "   - Special requirements (extra legroom, dietary, etc.)",
        "6. Include booking guidance:",
        "   - Direct booking links when available",
        "   - Fare rules and change policies",
        "   - Required documents and visa implications",
        # "7. Always close browser sessions after completion",
    ],
    expected_output="""
      All flight details with the following fields:
      - flight_number (str): The flight number of the flight
      - price (str): The price of the flight
      - airline (str): The airline of the flight
      - departure_time (str): The departure time of the flight
      - arrival_time (str): The arrival time of the flight
      - duration (str): The duration of the flight
      - stops (int): The number of stops of the flight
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
- 4 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `agno.agent`
- `agno.tools.firecrawl`
- `tools.google_flight`
- `config.llm`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/index.md)

**Potential test file:** `flight_test.py`

