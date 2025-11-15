# source_router.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/source_router.py`

**Total Keywords:** 128


## A

### `APIRouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Add`
- **Occurrences:** 2
- **Context:** `Add a new feed to a source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Any`
- **Occurrences:** 5
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)

### `about`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `add`
- **Occurrences:** 2
- **Context:** `Add a new feed to a source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `add_feed`
- **Occurrences:** 1
- **Context:** `async def add_feed(feed_data: SourceFeedCreate, source_id: int = Path(..., gt=0)):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `add_feed_to_source`
- **Occurrences:** 1
- **Context:** `return await source_service.add_feed_to_source(source_id, feed_data)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `"""Get all available source categories."""`
- **See:** [source_router.py docs](./source_router_docs.md)

### `any`
- **Occurrences:** 5
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)

### `apirouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `async`
- **Occurrences:** 11
- **Context:** `async def read_sources(`
- **See:** [source_router.py docs](./source_router_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `"""Get all available source categories."""`
- **See:** [source_router.py docs](./source_router_docs.md)

### `await`
- **Occurrences:** 16
- **Context:** `return await source_service.get_sources(page=page, per_page=per_page, category=category, search=sear...`
- **See:** [source_router.py docs](./source_router_docs.md)


## B

### `Body`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `body`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `bool`
- **Occurrences:** 2
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)


## C

### `Category`
- **Occurrences:** 10
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `Create a new source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `categories`
- **Occurrences:** 2
- **Context:** `@router.get("/categories", response_model=List[Category])`
- **See:** [source_router.py docs](./source_router_docs.md)

### `category`
- **Occurrences:** 10
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `category_name`
- **Occurrences:** 5
- **Context:** `@router.get("/by-category/{category_name}", response_model=List[Source])`
- **See:** [source_router.py docs](./source_router_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `Create a new source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `create_source`
- **Occurrences:** 2
- **Context:** `async def create_source(source_data: SourceCreate):`
- **See:** [source_router.py docs](./source_router_docs.md)


## D

### `Data`
- **Occurrences:** 4
- **Context:** `- **source_data**: Data for the new source`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Delete`
- **Occurrences:** 7
- **Context:** `@router.delete("/{source_id}", response_model=Dict[str, Any])`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Dict`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)

### `data`
- **Occurrences:** 4
- **Context:** `- **source_data**: Data for the new source`
- **See:** [source_router.py docs](./source_router_docs.md)

### `def`
- **Occurrences:** 11
- **Context:** `async def read_sources(`
- **See:** [source_router.py docs](./source_router_docs.md)

### `delete`
- **Occurrences:** 7
- **Context:** `@router.delete("/{source_id}", response_model=Dict[str, Any])`
- **See:** [source_router.py docs](./source_router_docs.md)

### `delete_feed`
- **Occurrences:** 2
- **Context:** `async def delete_feed(feed_id: int = Path(..., gt=0)):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `delete_source`
- **Occurrences:** 2
- **Context:** `async def delete_source(source_id: int = Path(..., gt=0), permanent: bool = False):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `deletes`
- **Occurrences:** 1
- **Context:** `- **permanent**: If true, permanently deletes the source; otherwise, performs a soft delete`
- **See:** [source_router.py docs](./source_router_docs.md)

### `description`
- **Occurrences:** 1
- **Context:** `- **search**: Search in name and description`
- **See:** [source_router.py docs](./source_router_docs.md)

### `detailed`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `dict`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)


## E

### `existing`
- **Occurrences:** 2
- **Context:** `Update an existing source.`
- **See:** [source_router.py docs](./source_router_docs.md)


## F

### `Filter`
- **Occurrences:** 2
- **Context:** `- **category**: Filter by source category`
- **See:** [source_router.py docs](./source_router_docs.md)

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `feed`
- **Occurrences:** 8
- **Context:** `Add a new feed to a source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `feed_data`
- **Occurrences:** 6
- **Context:** `async def add_feed(feed_data: SourceFeedCreate, source_id: int = Path(..., gt=0)):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `feed_id`
- **Occurrences:** 8
- **Context:** `@router.put("/feeds/{feed_id}", response_model=Dict[str, Any])`
- **See:** [source_router.py docs](./source_router_docs.md)

### `feeds`
- **Occurrences:** 15
- **Context:** `feeds = await source_service.get_source_feeds(source_id=source_id)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `filter`
- **Occurrences:** 2
- **Context:** `- **category**: Filter by source category`
- **See:** [source_router.py docs](./source_router_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `Get sources with pagination and filtering.`
- **See:** [source_router.py docs](./source_router_docs.md)


## G

### `Get`
- **Occurrences:** 10
- **Context:** `@router.get("/", response_model=PaginatedSources)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get`
- **Occurrences:** 10
- **Context:** `@router.get("/", response_model=PaginatedSources)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get_categories`
- **Occurrences:** 1
- **Context:** `return await source_service.get_categories()`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get_source`
- **Occurrences:** 1
- **Context:** `source = await source_service.get_source(source_id=source_id)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get_source_by_category`
- **Occurrences:** 1
- **Context:** `return await source_service.get_source_by_category(category_name=category_name)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get_source_by_name`
- **Occurrences:** 1
- **Context:** `source = await source_service.get_source_by_name(name=name)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get_source_feeds`
- **Occurrences:** 4
- **Context:** `feeds = await source_service.get_source_feeds(source_id=source_id)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `get_sources`
- **Occurrences:** 1
- **Context:** `return await source_service.get_sources(page=page, per_page=per_page, category=category, search=sear...`
- **See:** [source_router.py docs](./source_router_docs.md)


## H

### `hard_delete_source`
- **Occurrences:** 1
- **Context:** `return await source_service.hard_delete_source(source_id)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `http_201_created`
- **Occurrences:** 1
- **Context:** `@router.post("/", response_model=SourceWithFeeds, status_code=status.HTTP_201_CREATED)`
- **See:** [source_router.py docs](./source_router_docs.md)


## I

### `Include`
- **Occurrences:** 1
- **Context:** `- **include_inactive**: Include inactive sources`
- **See:** [source_router.py docs](./source_router_docs.md)

### `inactive`
- **Occurrences:** 1
- **Context:** `- **include_inactive**: Include inactive sources`
- **See:** [source_router.py docs](./source_router_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `- **include_inactive**: Include inactive sources`
- **See:** [source_router.py docs](./source_router_docs.md)

### `include_inactive`
- **Occurrences:** 4
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `information`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `items`
- **Occurrences:** 1
- **Context:** `- **per_page**: Number of items per page`
- **See:** [source_router.py docs](./source_router_docs.md)


## L

### `List`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)

### `list`
- **Occurrences:** 4
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)


## M

### `models`
- **Occurrences:** 1
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `models.source_schemas`
- **Occurrences:** 1
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)


## N

### `Name`
- **Occurrences:** 11
- **Context:** `- **search**: Search in name and description`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Number`
- **Occurrences:** 2
- **Context:** `- **page**: Page number (starting from 1)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `name`
- **Occurrences:** 11
- **Context:** `- **search**: Search in name and description`
- **See:** [source_router.py docs](./source_router_docs.md)

### `new`
- **Occurrences:** 4
- **Context:** `Create a new source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `number`
- **Occurrences:** 2
- **Context:** `- **page**: Page number (starting from 1)`
- **See:** [source_router.py docs](./source_router_docs.md)


## O

### `Optional`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)

### `optional`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)

### `otherwise`
- **Occurrences:** 1
- **Context:** `- **permanent**: If true, permanently deletes the source; otherwise, performs a soft delete`
- **See:** [source_router.py docs](./source_router_docs.md)


## P

### `Page`
- **Occurrences:** 6
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `PaginatedSources`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Path`
- **Occurrences:** 7
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `page`
- **Occurrences:** 6
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `paginatedsources`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `pagination`
- **Occurrences:** 1
- **Context:** `Get sources with pagination and filtering.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `path`
- **Occurrences:** 7
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `per`
- **Occurrences:** 1
- **Context:** `- **per_page**: Number of items per page`
- **See:** [source_router.py docs](./source_router_docs.md)

### `per_page`
- **Occurrences:** 4
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `performs`
- **Occurrences:** 1
- **Context:** `- **permanent**: If true, permanently deletes the source; otherwise, performs a soft delete`
- **See:** [source_router.py docs](./source_router_docs.md)

### `permanent`
- **Occurrences:** 3
- **Context:** `async def delete_source(source_id: int = Path(..., gt=0), permanent: bool = False):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `permanently`
- **Occurrences:** 1
- **Context:** `- **permanent**: If true, permanently deletes the source; otherwise, performs a soft delete`
- **See:** [source_router.py docs](./source_router_docs.md)

### `post`
- **Occurrences:** 2
- **Context:** `@router.post("/", response_model=SourceWithFeeds, status_code=status.HTTP_201_CREATED)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `put`
- **Occurrences:** 2
- **Context:** `@router.put("/{source_id}", response_model=SourceWithFeeds)`
- **See:** [source_router.py docs](./source_router_docs.md)


## R

### `read_categories`
- **Occurrences:** 1
- **Context:** `async def read_categories():`
- **See:** [source_router.py docs](./source_router_docs.md)

### `read_source`
- **Occurrences:** 1
- **Context:** `async def read_source(source_id: int = Path(..., gt=0)):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `read_source_by_name`
- **Occurrences:** 1
- **Context:** `async def read_source_by_name(name: str):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `read_sources`
- **Occurrences:** 1
- **Context:** `async def read_sources(`
- **See:** [source_router.py docs](./source_router_docs.md)

### `read_sources_by_category`
- **Occurrences:** 1
- **Context:** `async def read_sources_by_category(category_name: str):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `response_model`
- **Occurrences:** 11
- **Context:** `@router.get("/", response_model=PaginatedSources)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `retrieve`
- **Occurrences:** 2
- **Context:** `- **source_id**: ID of the source to retrieve`
- **See:** [source_router.py docs](./source_router_docs.md)

### `router`
- **Occurrences:** 12
- **Context:** `router = APIRouter()`
- **See:** [source_router.py docs](./source_router_docs.md)


## S

### `Search`
- **Occurrences:** 5
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Source`
- **Occurrences:** 29
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `SourceCreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `SourceFeedCreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `SourceUpdate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `SourceWithFeeds`
- **Occurrences:** 5
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `search`
- **Occurrences:** 5
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.source_service import source_service`
- **See:** [source_router.py docs](./source_router_docs.md)

### `services.source_service`
- **Occurrences:** 1
- **Context:** `from services.source_service import source_service`
- **See:** [source_router.py docs](./source_router_docs.md)

### `soft`
- **Occurrences:** 1
- **Context:** `- **permanent**: If true, permanently deletes the source; otherwise, performs a soft delete`
- **See:** [source_router.py docs](./source_router_docs.md)

### `source`
- **Occurrences:** 29
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `source_data`
- **Occurrences:** 6
- **Context:** `async def create_source(source_data: SourceCreate):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `source_id`
- **Occurrences:** 23
- **Context:** `@router.get("/{source_id}", response_model=SourceWithFeeds)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `source_schemas`
- **Occurrences:** 1
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `source_service`
- **Occurrences:** 18
- **Context:** `from services.source_service import source_service`
- **See:** [source_router.py docs](./source_router_docs.md)

### `source_with_feeds`
- **Occurrences:** 8
- **Context:** `source_with_feeds = {**source, "feeds": feeds}`
- **See:** [source_router.py docs](./source_router_docs.md)

### `sourcecreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `sourcefeedcreate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `sources`
- **Occurrences:** 3
- **Context:** `Get sources with pagination and filtering.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `sourceupdate`
- **Occurrences:** 2
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `sourcewithfeeds`
- **Occurrences:** 5
- **Context:** `from models.source_schemas import Source, SourceWithFeeds, Category, PaginatedSources, SourceCreate,...`
- **See:** [source_router.py docs](./source_router_docs.md)

### `specific`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `starting`
- **Occurrences:** 1
- **Context:** `- **page**: Page number (starting from 1)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `status`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Body, Path, status`
- **See:** [source_router.py docs](./source_router_docs.md)

### `status_code`
- **Occurrences:** 1
- **Context:** `@router.post("/", response_model=SourceWithFeeds, status_code=status.HTTP_201_CREATED)`
- **See:** [source_router.py docs](./source_router_docs.md)

### `str`
- **Occurrences:** 10
- **Context:** `page: int = 1, per_page: int = 10, category: Optional[str] = None, search: Optional[str] = None, inc...`
- **See:** [source_router.py docs](./source_router_docs.md)


## T

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [source_router.py docs](./source_router_docs.md)


## U

### `Update`
- **Occurrences:** 4
- **Context:** `Update an existing source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `Updated`
- **Occurrences:** 2
- **Context:** `- **source_data**: Updated data for the source`
- **See:** [source_router.py docs](./source_router_docs.md)

### `update`
- **Occurrences:** 4
- **Context:** `Update an existing source.`
- **See:** [source_router.py docs](./source_router_docs.md)

### `update_feed`
- **Occurrences:** 2
- **Context:** `async def update_feed(feed_data: Dict[str, Any] = Body(...), feed_id: int = Path(..., gt=0)):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `update_source`
- **Occurrences:** 2
- **Context:** `async def update_source(source_data: SourceUpdate, source_id: int = Path(..., gt=0)):`
- **See:** [source_router.py docs](./source_router_docs.md)

### `updated`
- **Occurrences:** 2
- **Context:** `- **source_data**: Updated data for the source`
- **See:** [source_router.py docs](./source_router_docs.md)

