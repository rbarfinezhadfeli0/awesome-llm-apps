# hotel.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/hotel.py`
**Size:** 1180 bytes
**Last Modified:** 2025-11-15T12:51:45.559493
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
- **Characters:** 1180

## Source Code
```python
from pydantic import BaseModel, Field
from typing import List

class HotelResult(BaseModel):
    hotel_name: str = Field(description="The name of the hotel")
    price: str = Field(description="The price of the hotel")
    rating: str = Field(description="The rating of the hotel")
    address: str = Field(description="The address of the hotel")
    amenities: List[str] = Field(description="The amenities of the hotel")
    description: str = Field(description="The description of the hotel")
    url: str = Field(description="The url of the hotel")

class HotelResults(BaseModel):
    hotels: List[HotelResult] = Field(description="The list of hotels")

class HotelSearchRequest(BaseModel):
    destination: str = Field(description="The destination city or area")
    check_in: str = Field(description="The date of check-in in the format 'YYYY-MM-DD'")
    check_out: str = Field(description="The date of check-out in the format 'YYYY-MM-DD'")
    adults: int = Field(description="The number of adults")
    children: int = Field(description="The number of children")
    rooms: int = Field(description="The number of rooms")
    sort: str = Field(description="The sort order")
```

## Overview

This Python file contains:
- 3 class(es)
- 0 function(s)
- 2 import statement(s)

## Detailed Analysis

### Class: `HotelResult`

### Class: `HotelResults`

### Class: `HotelSearchRequest`


## Dependencies
- `pydantic`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/index.md)

**Potential test file:** `hotel_test.py`

