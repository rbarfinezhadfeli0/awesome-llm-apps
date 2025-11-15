# travel_planning_team.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/travel_planning_team.py`
**Size:** 451 bytes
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
- **Lines:** 14
- **Characters:** 451

## Source Code
```python
from fast_flights import FlightData, Passengers, Result, get_flights

result: Result = get_flights(
    flight_data=[FlightData(date="2025-07-01", from_airport="BOM", to_airport="DEL")],
    trip="one-way",
    seat="economy",
    passengers=Passengers(adults=2, children=1, infants_in_seat=0, infants_on_lap=0),
    fetch_mode="fallback",
)

print(result)

# The price is currently... low/typical/high
print("The price is currently", result.flights)

```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `fast_flights`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/index.md)

**Potential test file:** `travel_planning_team_test.py`

