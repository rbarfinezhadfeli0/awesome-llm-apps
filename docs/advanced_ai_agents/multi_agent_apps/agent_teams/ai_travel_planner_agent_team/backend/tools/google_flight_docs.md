# google_flight.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/google_flight.py`
**Size:** 1768 bytes
**Last Modified:** 2025-11-15T12:51:45.563493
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
- **Lines:** 52
- **Characters:** 1768

## Source Code
```python
from fast_flights import FlightData, Passengers, Result, get_flights
from typing import Literal
from loguru import logger
from agno.tools import tool
from config.logger import logger_hook


@tool(name="get_flights", show_result=True, tool_hooks=[logger_hook])
def get_google_flights(
    departure: str,
    destination: str,
    date: str,
    trip: Literal["one-way", "round-trip"] = "one-way",
    adults: int = 1,
    children: int = 0,
    cabin_class: Literal["first", "business", "premium-economy", "economy"] = "economy",
) -> Result:
    """
    Get flights from Google Flights

    :param departure: The departure airport code
    :param destination: The destination airport code
    :param date: The date of the flight in the format 'YYYY-MM-DD'
    :param trip: The type of trip (one-way, round-trip)
    :param adults: The number of adults (default 1)
    :param children: The number of children (default 0)
    :param cabin_class: The cabin class (first, business, premium-economy, economy)
    :return: Flight Results

    """
    logger.info(
        f"Getting flights from Google Flights for {departure} to {destination} on {date}"
    )

    try:
        result: Result = get_flights(
            flight_data=[
                FlightData(date=date, from_airport=departure, to_airport=destination)
            ],
            trip=trip,
            seat=cabin_class,
            passengers=Passengers(
                adults=adults, children=children, infants_in_seat=0, infants_on_lap=0
            ),
            fetch_mode="fallback",
        )
        logger.info(f"Flights found: {result.flights}")

        return result.flights
    except Exception as e:
        logger.error(f"Error getting flights from Google Flights: {e}")
        return []

```

## Overview
    Get flights from Google Flights

    :param departure: The departure airport code
    :param destination: The destination airport code
    :param date: The date of the flight in the format 'YYYY-MM-DD'
    :param trip: The type of trip (one-way, round-trip)
    :param adults: The number of adults (default 1)
    :param children: The number of children (default 0)
    :param cabin_class: The cabin class (first, business, premium-economy, economy)
    :return: Flight Results

    

This Python file contains:
- 0 class(es)
- 1 function(s)
- 5 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `fast_flights`
- `typing`
- `loguru`
- `agno.tools`
- `config.logger`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/index.md)

**Potential test file:** `google_flight_test.py`

