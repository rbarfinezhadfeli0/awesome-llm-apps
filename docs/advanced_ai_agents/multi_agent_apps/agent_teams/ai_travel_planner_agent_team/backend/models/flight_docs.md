# flight.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/flight.py`
**Size:** 1264 bytes
**Last Modified:** 2025-11-15T12:51:45.558492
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
- **Lines:** 24
- **Characters:** 1264

## Source Code
```python
from pydantic import BaseModel, Field
from typing import List, Optional

class FlightResult(BaseModel):
    flight_number: str = Field(description="The flight number of the flight")
    price: str = Field(description="The price of the flight")
    airline: str = Field(description="The airline of the flight")
    departure_time: str = Field(description="The departure time of the flight")
    arrival_time: str = Field(description="The arrival time of the flight")
    duration: str = Field(description="The duration of the flight")
    stops: int = Field(description="The number of stops of the flight")

class FlightResults(BaseModel):
    flights: List[FlightResult] = Field(description="The list of flights")

class FlightSearchRequest(BaseModel):
    departure: str = Field(description="The departure airport")
    destination: str = Field(description="The destination airport")
    date: str = Field(description="The date of the flight")
    return_date: Optional[str] = Field(description="The return date of the flight")
    adults: int = Field(description="The number of adults")
    children: int = Field(description="The number of children")
    cabin_class: str = Field(description="The cabin class")
    sort: str = Field(description="The sort order")
```

## Overview

This Python file contains:
- 3 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis

### Class: `FlightResult`

### Class: `FlightResults`

### Class: `FlightSearchRequest`


## Dependencies
- `pydantic`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/index.md)

**Potential test file:** `flight_test.py`

