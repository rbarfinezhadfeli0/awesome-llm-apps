# plan_task_repository.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/repository/plan_task_repository.py`

**Total Keywords:** 72


## A

### `AsyncSession`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `session.add(task)`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `all`
- **Occurrences:** 4
- **Context:** `"""Get all tasks for a specific trip plan."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `async`
- **Occurrences:** 10
- **Context:** `async def create_plan_task(`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `asyncio`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `asyncsession`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `await`
- **Occurrences:** 8
- **Context:** `await session.commit()`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## C

### `Create`
- **Occurrences:** 1
- **Context:** `"""Create a new plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `commit`
- **Occurrences:** 2
- **Context:** `await session.commit()`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `"""Create a new plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `create_plan_task`
- **Occurrences:** 1
- **Context:** `async def create_plan_task(`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## D

### `datetime`
- **Occurrences:** 3
- **Context:** `from datetime import datetime, timezone`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_session`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `async def create_plan_task(`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `dict`
- **Occurrences:** 2
- **Context:** `input_data: dict,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## E

### `error_message`
- **Occurrences:** 4
- **Context:** `error_message: Optional[str] = None,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `execute`
- **Occurrences:** 4
- **Context:** `result = await session.execute(select(PlanTask).where(PlanTask.id == task_id))`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `ext`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## G

### `Get`
- **Occurrences:** 3
- **Context:** `"""Get a plan task by its ID."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `get`
- **Occurrences:** 3
- **Context:** `"""Get a plan task by its ID."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `get_db_session`
- **Occurrences:** 6
- **Context:** `from services.db_service import get_db_session`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `get_task_by_id`
- **Occurrences:** 1
- **Context:** `async def get_task_by_id(task_id: int) -> Optional[PlanTask]:`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `get_tasks_by_status`
- **Occurrences:** 1
- **Context:** `async def get_tasks_by_status(status: TaskStatus) -> List[PlanTask]:`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `get_tasks_by_trip_plan`
- **Occurrences:** 1
- **Context:** `async def get_tasks_by_trip_plan(trip_plan_id: str) -> List[PlanTask]:`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## I

### `input_data`
- **Occurrences:** 3
- **Context:** `input_data: dict,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `int`
- **Occurrences:** 2
- **Context:** `task_id: int,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `its`
- **Occurrences:** 1
- **Context:** `"""Get a plan task by its ID."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## L

### `List`
- **Occurrences:** 5
- **Context:** `from typing import Optional, List`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `list`
- **Occurrences:** 5
- **Context:** `from typing import Optional, List`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## M

### `models`
- **Occurrences:** 1
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `models.plan_task`
- **Occurrences:** 1
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## N

### `new`
- **Occurrences:** 1
- **Context:** `"""Create a new plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `not`
- **Occurrences:** 2
- **Context:** `if output_data is not None:`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `task.updated_at = datetime.now(timezone.utc)`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## O

### `Optional`
- **Occurrences:** 5
- **Context:** `from typing import Optional, List`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `optional`
- **Occurrences:** 5
- **Context:** `from typing import Optional, List`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `output`
- **Occurrences:** 1
- **Context:** `"""Update the status and output of a plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `output_data`
- **Occurrences:** 4
- **Context:** `output_data: Optional[dict] = None,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## P

### `PlanTask`
- **Occurrences:** 15
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `plan`
- **Occurrences:** 4
- **Context:** `"""Create a new plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `plan_task`
- **Occurrences:** 1
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `plantask`
- **Occurrences:** 15
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## Q

### `queued`
- **Occurrences:** 1
- **Context:** `status: TaskStatus = TaskStatus.queued,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## R

### `refresh`
- **Occurrences:** 2
- **Context:** `await session.refresh(task)`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `result`
- **Occurrences:** 8
- **Context:** `result = await session.execute(select(PlanTask).where(PlanTask.id == task_id))`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## S

### `scalar_one_or_none`
- **Occurrences:** 2
- **Context:** `task = result.scalar_one_or_none()`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `scalars`
- **Occurrences:** 2
- **Context:** `return list(result.scalars().all())`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `select`
- **Occurrences:** 5
- **Context:** `from sqlalchemy import select`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_session`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `services.db_service`
- **Occurrences:** 1
- **Context:** `from services.db_service import get_db_session`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `session`
- **Occurrences:** 14
- **Context:** `async with get_db_session() as session:`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `specific`
- **Occurrences:** 2
- **Context:** `"""Get all tasks for a specific trip plan."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `sqlalchemy`
- **Occurrences:** 2
- **Context:** `from sqlalchemy import select`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `sqlalchemy.ext.asyncio`
- **Occurrences:** 1
- **Context:** `from sqlalchemy.ext.asyncio import AsyncSession`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `status`
- **Occurrences:** 11
- **Context:** `status: TaskStatus = TaskStatus.queued,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `str`
- **Occurrences:** 4
- **Context:** `trip_plan_id: str,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## T

### `TaskStatus`
- **Occurrences:** 5
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `task`
- **Occurrences:** 15
- **Context:** `"""Create a new plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `task_id`
- **Occurrences:** 4
- **Context:** `task_id: int,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `task_type`
- **Occurrences:** 3
- **Context:** `task_type: str,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `tasks`
- **Occurrences:** 2
- **Context:** `"""Get all tasks for a specific trip plan."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `taskstatus`
- **Occurrences:** 5
- **Context:** `from models.plan_task import PlanTask, TaskStatus`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `timezone`
- **Occurrences:** 2
- **Context:** `from datetime import datetime, timezone`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `trip`
- **Occurrences:** 1
- **Context:** `"""Get all tasks for a specific trip plan."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `trip_plan_id`
- **Occurrences:** 6
- **Context:** `trip_plan_id: str,`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Optional, List`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## U

### `Update`
- **Occurrences:** 1
- **Context:** `"""Update the status and output of a plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `update`
- **Occurrences:** 1
- **Context:** `"""Update the status and output of a plan task."""`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `update_task_status`
- **Occurrences:** 1
- **Context:** `async def update_task_status(`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `updated_at`
- **Occurrences:** 1
- **Context:** `task.updated_at = datetime.now(timezone.utc)`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

### `utc`
- **Occurrences:** 1
- **Context:** `task.updated_at = datetime.now(timezone.utc)`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)


## W

### `where`
- **Occurrences:** 4
- **Context:** `result = await session.execute(select(PlanTask).where(PlanTask.id == task_id))`
- **See:** [plan_task_repository.py docs](./plan_task_repository_docs.md)

