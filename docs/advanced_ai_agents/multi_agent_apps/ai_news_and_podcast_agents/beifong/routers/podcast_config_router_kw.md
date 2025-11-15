# podcast_config_router.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/podcast_config_router.py`

**Total Keywords:** 99


## A

### `APIRouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `active`
- **Occurrences:** 2
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `active_only`
- **Occurrences:** 4
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `Get all podcast configurations with optional filtering.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `apirouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `async`
- **Occurrences:** 7
- **Context:** `async def get_podcast_configs(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `await`
- **Occurrences:** 7
- **Context:** `return await podcast_config_service.get_all_configs(active_only=active_only)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## B

### `Body`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `body`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## C

### `Create`
- **Occurrences:** 1
- **Context:** `Create a new podcast configuration.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `config`
- **Occurrences:** 5
- **Context:** `config_id: int = Path(..., description="The ID of the podcast config to retrieve"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `config_data`
- **Occurrences:** 15
- **Context:** `async def create_podcast_config(config_data: PodcastConfigCreate = Body(...)):`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `config_id`
- **Occurrences:** 25
- **Context:** `@router.get("/{config_id}", response_model=PodcastConfig)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `configs`
- **Occurrences:** 1
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `configuration`
- **Occurrences:** 13
- **Context:** `Get a specific podcast configuration by ID.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `configurations`
- **Occurrences:** 2
- **Context:** `Get all podcast configurations with optional filtering.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `Create a new podcast configuration.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `create_config`
- **Occurrences:** 1
- **Context:** `return await podcast_config_service.create_config(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `create_podcast_config`
- **Occurrences:** 1
- **Context:** `async def create_podcast_config(config_data: PodcastConfigCreate = Body(...)):`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## D

### `Data`
- **Occurrences:** 2
- **Context:** `- **config_data**: Data for the new podcast configuration`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `Delete`
- **Occurrences:** 4
- **Context:** `@router.delete("/{config_id}")`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `Disable`
- **Occurrences:** 4
- **Context:** `@router.post("/{config_id}/disable", response_model=PodcastConfig)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `data`
- **Occurrences:** 2
- **Context:** `- **config_data**: Data for the new podcast configuration`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `def`
- **Occurrences:** 7
- **Context:** `async def get_podcast_configs(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `delete`
- **Occurrences:** 4
- **Context:** `@router.delete("/{config_id}")`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `delete_config`
- **Occurrences:** 1
- **Context:** `return await podcast_config_service.delete_config(config_id=config_id)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `delete_podcast_config`
- **Occurrences:** 1
- **Context:** `async def delete_podcast_config(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `description`
- **Occurrences:** 8
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `updates = {k: v for k, v in config_data.dict().items() if v is not None}`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `disable`
- **Occurrences:** 4
- **Context:** `@router.post("/{config_id}/disable", response_model=PodcastConfig)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `disable_podcast_config`
- **Occurrences:** 1
- **Context:** `async def disable_podcast_config(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## E

### `Enable`
- **Occurrences:** 6
- **Context:** `@router.post("/{config_id}/enable", response_model=PodcastConfig)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `enable`
- **Occurrences:** 6
- **Context:** `@router.post("/{config_id}/enable", response_model=PodcastConfig)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `enable_podcast_config`
- **Occurrences:** 1
- **Context:** `async def enable_podcast_config(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `existing`
- **Occurrences:** 1
- **Context:** `Update an existing podcast configuration.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## F

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `Get all podcast configurations with optional filtering.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## G

### `Get`
- **Occurrences:** 4
- **Context:** `@router.get("/", response_model=List[PodcastConfig])`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `get`
- **Occurrences:** 4
- **Context:** `@router.get("/", response_model=List[PodcastConfig])`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `get_all_configs`
- **Occurrences:** 1
- **Context:** `return await podcast_config_service.get_all_configs(active_only=active_only)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `get_config`
- **Occurrences:** 1
- **Context:** `return await podcast_config_service.get_config(config_id=config_id)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `get_podcast_config`
- **Occurrences:** 1
- **Context:** `async def get_podcast_config(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `get_podcast_configs`
- **Occurrences:** 1
- **Context:** `async def get_podcast_configs(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## H

### `http_201_created`
- **Occurrences:** 1
- **Context:** `@router.post("/", response_model=PodcastConfig, status_code=status.HTTP_201_CREATED)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## I

### `Include`
- **Occurrences:** 1
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `image_prompt`
- **Occurrences:** 2
- **Context:** `image_prompt=config_data.image_prompt,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `includes`
- **Occurrences:** 1
- **Context:** `- **active_only**: If true, includes only active podcast configurations`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `int`
- **Occurrences:** 5
- **Context:** `config_id: int = Path(..., description="The ID of the podcast config to retrieve"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `is_active`
- **Occurrences:** 2
- **Context:** `is_active=config_data.is_active,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `updates = {k: v for k, v in config_data.dict().items() if v is not None}`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## L

### `List`
- **Occurrences:** 2
- **Context:** `from typing import List`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `language_code`
- **Occurrences:** 2
- **Context:** `language_code=config_data.language_code,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `limit_articles`
- **Occurrences:** 2
- **Context:** `limit_articles=config_data.limit_articles,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `from typing import List`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## M

### `models`
- **Occurrences:** 1
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `models.podcast_config_schemas`
- **Occurrences:** 1
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## N

### `name`
- **Occurrences:** 2
- **Context:** `name=config_data.name,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `new`
- **Occurrences:** 2
- **Context:** `Create a new podcast configuration.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `updates = {k: v for k, v in config_data.dict().items() if v is not None}`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## O

### `only`
- **Occurrences:** 2
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `optional`
- **Occurrences:** 1
- **Context:** `Get all podcast configurations with optional filtering.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## P

### `Path`
- **Occurrences:** 6
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `PodcastConfig`
- **Occurrences:** 7
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `PodcastConfigCreate`
- **Occurrences:** 2
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `PodcastConfigUpdate`
- **Occurrences:** 2
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `path`
- **Occurrences:** 6
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcast`
- **Occurrences:** 21
- **Context:** `active_only: bool = Query(False, description="Include only active podcast configs"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcast_config_schemas`
- **Occurrences:** 1
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcast_config_service`
- **Occurrences:** 9
- **Context:** `from services.podcast_config_service import podcast_config_service`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcast_script_prompt`
- **Occurrences:** 2
- **Context:** `podcast_script_prompt=config_data.podcast_script_prompt,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcastconfig`
- **Occurrences:** 7
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcastconfigcreate`
- **Occurrences:** 2
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `podcastconfigupdate`
- **Occurrences:** 2
- **Context:** `from models.podcast_config_schemas import PodcastConfig, PodcastConfigCreate, PodcastConfigUpdate`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `@router.post("/", response_model=PodcastConfig, status_code=status.HTTP_201_CREATED)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `prompt`
- **Occurrences:** 2
- **Context:** `prompt=config_data.prompt,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `put`
- **Occurrences:** 1
- **Context:** `@router.put("/{config_id}", response_model=PodcastConfig)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## Q

### `Query`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `query`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## R

### `response_model`
- **Occurrences:** 6
- **Context:** `@router.get("/", response_model=List[PodcastConfig])`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `retrieve`
- **Occurrences:** 2
- **Context:** `config_id: int = Path(..., description="The ID of the podcast config to retrieve"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `router`
- **Occurrences:** 8
- **Context:** `router = APIRouter()`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## S

### `services`
- **Occurrences:** 1
- **Context:** `from services.podcast_config_service import podcast_config_service`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `services.podcast_config_service`
- **Occurrences:** 1
- **Context:** `from services.podcast_config_service import podcast_config_service`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `Get a specific podcast configuration by ID.`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `status`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query, Path, Body, status`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `status_code`
- **Occurrences:** 1
- **Context:** `@router.post("/", response_model=PodcastConfig, status_code=status.HTTP_201_CREATED)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## T

### `time_range_hours`
- **Occurrences:** 2
- **Context:** `time_range_hours=config_data.time_range_hours,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `toggle_config`
- **Occurrences:** 2
- **Context:** `return await podcast_config_service.toggle_config(config_id=config_id, enable=True)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `tts_engine`
- **Occurrences:** 2
- **Context:** `tts_engine=config_data.tts_engine,`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)


## U

### `Update`
- **Occurrences:** 3
- **Context:** `config_id: int = Path(..., description="The ID of the podcast config to update"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `Updated`
- **Occurrences:** 1
- **Context:** `- **config_data**: Updated data for the podcast configuration`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `config_id: int = Path(..., description="The ID of the podcast config to update"),`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `update_config`
- **Occurrences:** 1
- **Context:** `return await podcast_config_service.update_config(config_id=config_id, updates=updates)`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `update_podcast_config`
- **Occurrences:** 1
- **Context:** `async def update_podcast_config(`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `updated`
- **Occurrences:** 1
- **Context:** `- **config_data**: Updated data for the podcast configuration`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

### `updates`
- **Occurrences:** 3
- **Context:** `updates = {k: v for k, v in config_data.dict().items() if v is not None}`
- **See:** [podcast_config_router.py docs](./podcast_config_router_docs.md)

