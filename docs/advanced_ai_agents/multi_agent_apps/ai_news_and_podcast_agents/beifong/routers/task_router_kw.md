# task_router.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/task_router.py`

**Total Keywords:** 118


## A

### `APIRouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `all`
- **Occurrences:** 2
- **Context:** `Get all tasks with optional filtering.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `apirouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `are`
- **Occurrences:** 1
- **Context:** `Get tasks that are due to run.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `async`
- **Occurrences:** 11
- **Context:** `async def get_tasks(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `Get all available task types.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `await`
- **Occurrences:** 10
- **Context:** `return await task_service.get_tasks(include_disabled=include_disabled)`
- **See:** [task_router.py docs](./task_router_docs.md)


## B

### `Body`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `body`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)


## C

### `Create`
- **Occurrences:** 1
- **Context:** `Create a new task.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `Create a new task.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `create_task`
- **Occurrences:** 2
- **Context:** `async def create_task(task_data: TaskCreate = Body(...)):`
- **See:** [task_router.py docs](./task_router_docs.md)


## D

### `Data`
- **Occurrences:** 2
- **Context:** `- **task_data**: Data for the new task`
- **See:** [task_router.py docs](./task_router_docs.md)

### `Delete`
- **Occurrences:** 4
- **Context:** `@router.delete("/{task_id}")`
- **See:** [task_router.py docs](./task_router_docs.md)

### `Dict`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)

### `Disable`
- **Occurrences:** 4
- **Context:** `@router.post("/{task_id}/disable", response_model=Task)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `data`
- **Occurrences:** 2
- **Context:** `- **task_data**: Data for the new task`
- **See:** [task_router.py docs](./task_router_docs.md)

### `def`
- **Occurrences:** 11
- **Context:** `async def get_tasks(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `delete`
- **Occurrences:** 4
- **Context:** `@router.delete("/{task_id}")`
- **See:** [task_router.py docs](./task_router_docs.md)

### `delete_task`
- **Occurrences:** 2
- **Context:** `async def delete_task(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `description`
- **Occurrences:** 11
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `dict`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)

### `disable`
- **Occurrences:** 4
- **Context:** `@router.post("/{task_id}/disable", response_model=Task)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `disable_task`
- **Occurrences:** 1
- **Context:** `async def disable_task(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `disabled`
- **Occurrences:** 2
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `due`
- **Occurrences:** 1
- **Context:** `Get tasks that are due to run.`
- **See:** [task_router.py docs](./task_router_docs.md)


## E

### `Enable`
- **Occurrences:** 6
- **Context:** `@router.post("/{task_id}/enable", response_model=Task)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `enable`
- **Occurrences:** 6
- **Context:** `@router.post("/{task_id}/enable", response_model=Task)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `enable_task`
- **Occurrences:** 1
- **Context:** `async def enable_task(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `enabled`
- **Occurrences:** 2
- **Context:** `enabled=task_data.enabled,`
- **See:** [task_router.py docs](./task_router_docs.md)

### `executions`
- **Occurrences:** 2
- **Context:** `@router.get("/executions")`
- **See:** [task_router.py docs](./task_router_docs.md)

### `existing`
- **Occurrences:** 1
- **Context:** `Update an existing task.`
- **See:** [task_router.py docs](./task_router_docs.md)


## F

### `Filter`
- **Occurrences:** 2
- **Context:** `task_id: Optional[int] = Query(None, description="Filter by task ID"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `filter`
- **Occurrences:** 2
- **Context:** `task_id: Optional[int] = Query(None, description="Filter by task ID"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `Get all tasks with optional filtering.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `frequency`
- **Occurrences:** 2
- **Context:** `frequency=task_data.frequency,`
- **See:** [task_router.py docs](./task_router_docs.md)

### `frequency_unit`
- **Occurrences:** 2
- **Context:** `frequency_unit=task_data.frequency_unit,`
- **See:** [task_router.py docs](./task_router_docs.md)


## G

### `Get`
- **Occurrences:** 12
- **Context:** `@router.get("/", response_model=List[Task])`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get`
- **Occurrences:** 12
- **Context:** `@router.get("/", response_model=List[Task])`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_pending_tasks`
- **Occurrences:** 2
- **Context:** `async def get_pending_tasks():`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_stats`
- **Occurrences:** 1
- **Context:** `return await task_service.get_stats()`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_task`
- **Occurrences:** 2
- **Context:** `async def get_task(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_task_executions`
- **Occurrences:** 2
- **Context:** `async def get_task_executions(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_task_stats`
- **Occurrences:** 1
- **Context:** `async def get_task_stats():`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_task_types`
- **Occurrences:** 1
- **Context:** `async def get_task_types():`
- **See:** [task_router.py docs](./task_router_docs.md)

### `get_tasks`
- **Occurrences:** 2
- **Context:** `async def get_tasks(`
- **See:** [task_router.py docs](./task_router_docs.md)


## H

### `http_201_created`
- **Occurrences:** 1
- **Context:** `@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)`
- **See:** [task_router.py docs](./task_router_docs.md)


## I

### `Include`
- **Occurrences:** 1
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `Items`
- **Occurrences:** 3
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `include_disabled`
- **Occurrences:** 4
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `includes`
- **Occurrences:** 1
- **Context:** `- **include_disabled**: If true, includes disabled tasks`
- **See:** [task_router.py docs](./task_router_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `task_id: Optional[int] = Query(None, description="Filter by task ID"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `items`
- **Occurrences:** 3
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [task_router.py docs](./task_router_docs.md)


## L

### `List`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)

### `list`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)


## M

### `max`
- **Occurrences:** 1
- **Context:** `- **per_page**: Number of items per page (max 100)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `models.tasks_schemas`
- **Occurrences:** 1
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)


## N

### `Number`
- **Occurrences:** 3
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `name`
- **Occurrences:** 2
- **Context:** `name=task_data.name,`
- **See:** [task_router.py docs](./task_router_docs.md)

### `new`
- **Occurrences:** 2
- **Context:** `Create a new task.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `updates = {k: v for k, v in task_data.dict().items() if v is not None}`
- **See:** [task_router.py docs](./task_router_docs.md)

### `number`
- **Occurrences:** 3
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [task_router.py docs](./task_router_docs.md)


## O

### `Optional`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)

### `optional`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)


## P

### `Page`
- **Occurrences:** 8
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `Path`
- **Occurrences:** 6
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `page`
- **Occurrences:** 8
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `paginated`
- **Occurrences:** 1
- **Context:** `Get paginated task executions.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `path`
- **Occurrences:** 6
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `pending`
- **Occurrences:** 1
- **Context:** `@router.get("/pending", response_model=List[Task])`
- **See:** [task_router.py docs](./task_router_docs.md)

### `per`
- **Occurrences:** 2
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `per_page`
- **Occurrences:** 4
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `put`
- **Occurrences:** 1
- **Context:** `@router.put("/{task_id}", response_model=Task)`
- **See:** [task_router.py docs](./task_router_docs.md)


## Q

### `Query`
- **Occurrences:** 5
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `query`
- **Occurrences:** 5
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)


## R

### `response_model`
- **Occurrences:** 9
- **Context:** `@router.get("/", response_model=List[Task])`
- **See:** [task_router.py docs](./task_router_docs.md)

### `retrieve`
- **Occurrences:** 2
- **Context:** `task_id: int = Path(..., description="The ID of the task to retrieve"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `router`
- **Occurrences:** 12
- **Context:** `router = APIRouter()`
- **See:** [task_router.py docs](./task_router_docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `Get tasks that are due to run.`
- **See:** [task_router.py docs](./task_router_docs.md)


## S

### `services`
- **Occurrences:** 1
- **Context:** `from services.task_service import task_service`
- **See:** [task_router.py docs](./task_router_docs.md)

### `services.task_service`
- **Occurrences:** 1
- **Context:** `from services.task_service import task_service`
- **See:** [task_router.py docs](./task_router_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `Get a specific task by ID.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `starting`
- **Occurrences:** 1
- **Context:** `- **page**: Page number (starting from 1)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `statistics`
- **Occurrences:** 1
- **Context:** `Get task statistics.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `stats`
- **Occurrences:** 1
- **Context:** `@router.get("/stats", response_model=TaskStats)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `status`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [task_router.py docs](./task_router_docs.md)

### `status_code`
- **Occurrences:** 1
- **Context:** `@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `str`
- **Occurrences:** 3
- **Context:** `@router.get("/types", response_model=Dict[str, Dict[str, str]])`
- **See:** [task_router.py docs](./task_router_docs.md)


## T

### `Task`
- **Occurrences:** 31
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `TaskCreate`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `TaskStats`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `TaskUpdate`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `task`
- **Occurrences:** 31
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `task_data`
- **Occurrences:** 11
- **Context:** `async def create_task(task_data: TaskCreate = Body(...)):`
- **See:** [task_router.py docs](./task_router_docs.md)

### `task_id`
- **Occurrences:** 29
- **Context:** `task_id: Optional[int] = Query(None, description="Filter by task ID"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `task_service`
- **Occurrences:** 12
- **Context:** `from services.task_service import task_service`
- **See:** [task_router.py docs](./task_router_docs.md)

### `task_type`
- **Occurrences:** 2
- **Context:** `task_type=task_data.task_type,`
- **See:** [task_router.py docs](./task_router_docs.md)

### `task_types`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `taskcreate`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `tasks`
- **Occurrences:** 4
- **Context:** `include_disabled: bool = Query(False, description="Include disabled tasks"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `tasks_schemas`
- **Occurrences:** 1
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `taskstats`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `taskupdate`
- **Occurrences:** 2
- **Context:** `from models.tasks_schemas import Task, TaskCreate, TaskUpdate, TaskStats, TASK_TYPES`
- **See:** [task_router.py docs](./task_router_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `Get tasks that are due to run.`
- **See:** [task_router.py docs](./task_router_docs.md)

### `toggle_task`
- **Occurrences:** 2
- **Context:** `return await task_service.toggle_task(task_id=task_id, enable=True)`
- **See:** [task_router.py docs](./task_router_docs.md)

### `types`
- **Occurrences:** 2
- **Context:** `@router.get("/types", response_model=Dict[str, Dict[str, str]])`
- **See:** [task_router.py docs](./task_router_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict`
- **See:** [task_router.py docs](./task_router_docs.md)


## U

### `Update`
- **Occurrences:** 3
- **Context:** `task_id: int = Path(..., description="The ID of the task to update"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `Updated`
- **Occurrences:** 1
- **Context:** `- **task_data**: Updated data for the task`
- **See:** [task_router.py docs](./task_router_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `task_id: int = Path(..., description="The ID of the task to update"),`
- **See:** [task_router.py docs](./task_router_docs.md)

### `update_task`
- **Occurrences:** 2
- **Context:** `async def update_task(`
- **See:** [task_router.py docs](./task_router_docs.md)

### `updated`
- **Occurrences:** 1
- **Context:** `- **task_data**: Updated data for the task`
- **See:** [task_router.py docs](./task_router_docs.md)

### `updates`
- **Occurrences:** 3
- **Context:** `updates = {k: v for k, v in task_data.dict().items() if v is not None}`
- **See:** [task_router.py docs](./task_router_docs.md)

