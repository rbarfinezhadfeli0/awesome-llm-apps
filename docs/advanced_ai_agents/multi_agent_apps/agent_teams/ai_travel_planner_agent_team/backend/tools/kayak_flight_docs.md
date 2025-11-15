# kayak_flight.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/kayak_flight.py`
**Size:** 2168 bytes
**Last Modified:** 2025-11-15T12:51:45.564492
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
- **Lines:** 59
- **Characters:** 2168

## Source Code
```python
from config.logger import logger_hook
from typing import Optional
from agno.tools import tool
from models.flight import FlightSearchRequest
from loguru import logger

@tool(
    name="kayak_flight_url_generator",
    show_result=True,
    tool_hooks=[logger_hook]
)
def kayak_flight_url_generator(
    departure: str, destination: str, date: str, return_date: Optional[str] = None, adults: int = 1, children: int = 0, cabin_class: Optional[str] = None, sort: str = "best"
) -> str:
    """
    Generates a Kayak URL for flights between departure and destination on the specified date.

    :param departure: The IATA code for the departure airport (e.g., 'SOF' for Sofia)
    :param destination: The IATA code for the destination airport (e.g., 'BER' for Berlin)
    :param date: The date of the flight in the format 'YYYY-MM-DD'
    :return_date: Only for two-way tickets. The date of return flight in the format 'YYYY-MM-DD'
    :param adults: The number of adults (default 1)
    :param children: The number of children (default 0)
    :param cabin_class: The cabin class (first, business, premium, economy)
    :param sort: The sort order (best, cheapest)
    :return: The Kayak URL for the flight search
    """
    request = FlightSearchRequest(
        departure=departure,
        destination=destination,
        date=date,
        return_date=return_date,
        adults=adults,
        children=children,
        cabin_class=cabin_class,
        sort=sort)

    logger.info(f"Request: {request}")

    logger.info(f"Generating Kayak URL for {departure} to {destination} on {date}")
    URL = f"https://www.kayak.com/flights/{departure}-{destination}/{date}"
    if return_date:
        URL += f"/{return_date}"
    if cabin_class and cabin_class.lower() != "economy":
        URL += f"/{cabin_class.lower()}"
    URL += f"/{adults}adults"
    if children > 0:
        URL += f"/children"
        for _ in range(children):
            URL += "-11"


    URL += "?currency=USD"
    if sort.lower() == "cheapest":
        URL += "&sort=price_a"
    elif sort.lower() == "best":
        URL += "&sort=bestflight_a"
    logger.info(f"URL: {URL}")
    return URL

```

## Overview
    Generates a Kayak URL for flights between departure and destination on the specified date.

    :param departure: The IATA code for the departure airport (e.g., 'SOF' for Sofia)
    :param destination: The IATA code for the destination airport (e.g., 'BER' for Berlin)
    :param date: The date of the flight in the format 'YYYY-MM-DD'
    :return_date: Only for two-way tickets. The date of return flight in the format 'YYYY-MM-DD'
    :param adults: The number of adults (default 1)
    :param children: The number of children (default 0)
    :param cabin_class: The cabin class (first, business, premium, economy)
    :param sort: The sort order (best, cheapest)
    :return: The Kayak URL for the flight search
    

This Python file contains:
- 1 class(es)
- 1 function(s)
- 5 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `config.logger`
- `typing`
- `agno.tools`
- `models.flight`
- `loguru`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/index.md)

**Potential test file:** `kayak_flight_test.py`

