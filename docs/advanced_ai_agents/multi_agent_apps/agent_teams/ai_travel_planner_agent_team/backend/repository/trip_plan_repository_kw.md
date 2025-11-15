# trip_plan_repository.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/repository/trip_plan_repository.py`

**Total Keywords:** 89


## A

### `AsyncSession`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `add`
- **Occurrences:** 2
- **Context:** `session.add(status_entry)`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `all`
- **Occurrences:** 7
- **Context:** `"""Get all trip plans with pending status."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `async`
- **Occurrences:** 20
- **Context:** `async def create_trip_plan_status(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `asyncio`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `asyncsession`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `await`
- **Occurrences:** 17
- **Context:** `await session.commit()`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## C

### `Create`
- **Occurrences:** 2
- **Context:** `"""Create a new trip plan status entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `commit`
- **Occurrences:** 5
- **Context:** `await session.commit()`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `completed_at`
- **Occurrences:** 3
- **Context:** `completed_at: Optional[datetime] = None,`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `completedat`
- **Occurrences:** 1
- **Context:** `status_entry.completedAt = completed_at.replace(tzinfo=None)`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `create`
- **Occurrences:** 2
- **Context:** `"""Create a new trip plan status entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `create_trip_plan_output`
- **Occurrences:** 1
- **Context:** `async def create_trip_plan_output(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `create_trip_plan_status`
- **Occurrences:** 1
- **Context:** `async def create_trip_plan_status(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `createdat`
- **Occurrences:** 2
- **Context:** `createdAt=datetime.now().replace(tzinfo=None),`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `current_step`
- **Occurrences:** 5
- **Context:** `trip_plan_id: str, status: str = "pending", current_step: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `currentstep`
- **Occurrences:** 2
- **Context:** `currentStep=current_step,`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## D

### `Delete`
- **Occurrences:** 3
- **Context:** `from sqlalchemy import select, delete`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `datetime`
- **Occurrences:** 10
- **Context:** `from datetime import datetime, timezone`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_session`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `def`
- **Occurrences:** 10
- **Context:** `async def create_trip_plan_status(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `delete`
- **Occurrences:** 3
- **Context:** `from sqlalchemy import select, delete`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `delete_trip_plan_outputs`
- **Occurrences:** 1
- **Context:** `async def delete_trip_plan_outputs(trip_plan_id: str) -> None:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## E

### `entries`
- **Occurrences:** 1
- **Context:** `"""Delete all output entries for a given trip plan ID."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `entry`
- **Occurrences:** 4
- **Context:** `"""Create a new trip plan status entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `error`
- **Occurrences:** 4
- **Context:** `error: Optional[str] = None,`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `execute`
- **Occurrences:** 8
- **Context:** `result = await session.execute(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `ext`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## G

### `Get`
- **Occurrences:** 5
- **Context:** `"""Get the status entry for a trip plan."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get`
- **Occurrences:** 5
- **Context:** `"""Get the status entry for a trip plan."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get_all_pending_trip_plans`
- **Occurrences:** 1
- **Context:** `async def get_all_pending_trip_plans() -> List[TripPlanStatus]:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get_all_processing_trip_plans`
- **Occurrences:** 1
- **Context:** `async def get_all_processing_trip_plans() -> List[TripPlanStatus]:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get_db_session`
- **Occurrences:** 11
- **Context:** `from services.db_service import get_db_session`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get_trip_plan_output`
- **Occurrences:** 1
- **Context:** `async def get_trip_plan_output(trip_plan_id: str) -> Optional[TripPlanOutput]:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get_trip_plan_status`
- **Occurrences:** 1
- **Context:** `async def get_trip_plan_status(trip_plan_id: str) -> Optional[TripPlanStatus]:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `get_trip_plans_by_status`
- **Occurrences:** 1
- **Context:** `async def get_trip_plans_by_status(status: str) -> List[TripPlanStatus]:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `"""Delete all output entries for a given trip plan ID."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## I

### `itinerary`
- **Occurrences:** 7
- **Context:** `trip_plan_id: str, itinerary: str, summary: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## L

### `List`
- **Occurrences:** 7
- **Context:** `from typing import Optional, List`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `list`
- **Occurrences:** 7
- **Context:** `from typing import Optional, List`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## M

### `models`
- **Occurrences:** 1
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `models.trip_db`
- **Occurrences:** 1
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## N

### `new`
- **Occurrences:** 2
- **Context:** `"""Create a new trip plan status entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `not`
- **Occurrences:** 6
- **Context:** `if current_step is not None:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `now`
- **Occurrences:** 6
- **Context:** `createdAt=datetime.now().replace(tzinfo=None),`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## O

### `Optional`
- **Occurrences:** 13
- **Context:** `from typing import Optional, List`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `optional`
- **Occurrences:** 13
- **Context:** `from typing import Optional, List`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `output`
- **Occurrences:** 4
- **Context:** `"""Create a new trip plan output entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `output_entry`
- **Occurrences:** 11
- **Context:** `output_entry = TripPlanOutput(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## P

### `pending`
- **Occurrences:** 3
- **Context:** `trip_plan_id: str, status: str = "pending", current_step: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `plan`
- **Occurrences:** 7
- **Context:** `"""Create a new trip plan status entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `plans`
- **Occurrences:** 3
- **Context:** `"""Get all trip plans with pending status."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `processing`
- **Occurrences:** 2
- **Context:** `"""Get all trip plans with processing status."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## R

### `refresh`
- **Occurrences:** 4
- **Context:** `await session.refresh(status_entry)`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `replace`
- **Occurrences:** 8
- **Context:** `createdAt=datetime.now().replace(tzinfo=None),`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `result`
- **Occurrences:** 14
- **Context:** `result = await session.execute(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## S

### `scalar_one_or_none`
- **Occurrences:** 4
- **Context:** `return result.scalar_one_or_none()`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `scalars`
- **Occurrences:** 3
- **Context:** `return list(result.scalars().all())`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `select`
- **Occurrences:** 8
- **Context:** `from sqlalchemy import select, delete`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_session`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_session`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `session`
- **Occurrences:** 29
- **Context:** `async with get_db_session() as session:`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `"""Get all trip plans with a specific status."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `sqlalchemy`
- **Occurrences:** 2
- **Context:** `from sqlalchemy import select, delete`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `sqlalchemy.ext.asyncio`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `started_at`
- **Occurrences:** 3
- **Context:** `started_at: Optional[datetime] = None,`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `startedat`
- **Occurrences:** 1
- **Context:** `status_entry.startedAt = started_at.replace(tzinfo=None)`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `status`
- **Occurrences:** 17
- **Context:** `trip_plan_id: str, status: str = "pending", current_step: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `status_entry`
- **Occurrences:** 14
- **Context:** `status_entry = TripPlanStatus(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `str`
- **Occurrences:** 17
- **Context:** `trip_plan_id: str, status: str = "pending", current_step: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `summary`
- **Occurrences:** 7
- **Context:** `trip_plan_id: str, itinerary: str, summary: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## T

### `TripPlanOutput`
- **Occurrences:** 11
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `TripPlanStatus`
- **Occurrences:** 18
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `timezone`
- **Occurrences:** 5
- **Context:** `from datetime import datetime, timezone`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `trip`
- **Occurrences:** 10
- **Context:** `"""Create a new trip plan status entry."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `trip_db`
- **Occurrences:** 1
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `trip_plan_id`
- **Occurrences:** 14
- **Context:** `trip_plan_id: str, status: str = "pending", current_step: Optional[str] = None`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `tripplanid`
- **Occurrences:** 7
- **Context:** `tripPlanId=trip_plan_id,`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `tripplanoutput`
- **Occurrences:** 11
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `tripplanstatus`
- **Occurrences:** 18
- **Context:** `from models.trip_db import TripPlanStatus, TripPlanOutput`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Optional, List`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `tzinfo`
- **Occurrences:** 8
- **Context:** `createdAt=datetime.now().replace(tzinfo=None),`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## U

### `Update`
- **Occurrences:** 2
- **Context:** `"""Update the status of a trip plan."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `"""Update the status of a trip plan."""`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `update_trip_plan_output`
- **Occurrences:** 1
- **Context:** `async def update_trip_plan_output(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `update_trip_plan_status`
- **Occurrences:** 1
- **Context:** `async def update_trip_plan_status(`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `updatedat`
- **Occurrences:** 4
- **Context:** `updatedAt=datetime.now().replace(tzinfo=None),`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

### `utc`
- **Occurrences:** 4
- **Context:** `status_entry.updatedAt = datetime.now(timezone.utc).replace(tzinfo=None)`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)


## W

### `where`
- **Occurrences:** 8
- **Context:** `select(TripPlanStatus).where(TripPlanStatus.tripPlanId == trip_plan_id)`
- **See:** [trip_plan_repository.py docs](./trip_plan_repository_docs.md)

