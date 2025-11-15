# article_router.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/article_router.py`

**Total Keywords:** 82


## A

### `APIRouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query`
- **See:** [article_router.py docs](./article_router_docs.md)

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)

### `Article`
- **Occurrences:** 5
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)

### `all`
- **Occurrences:** 3
- **Context:** `Get all articles with pagination and filtering.`
- **See:** [article_router.py docs](./article_router_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)

### `apirouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, Query`
- **See:** [article_router.py docs](./article_router_docs.md)

### `article`
- **Occurrences:** 5
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)

### `article_id`
- **Occurrences:** 5
- **Context:** `@router.get("/{article_id}", response_model=Article)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `article_schemas`
- **Occurrences:** 1
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)

### `article_service`
- **Occurrences:** 6
- **Context:** `from services.article_service import article_service`
- **See:** [article_router.py docs](./article_router_docs.md)

### `articles`
- **Occurrences:** 1
- **Context:** `Get all articles with pagination and filtering.`
- **See:** [article_router.py docs](./article_router_docs.md)

### `async`
- **Occurrences:** 4
- **Context:** `async def read_articles(`
- **See:** [article_router.py docs](./article_router_docs.md)

### `available`
- **Occurrences:** 2
- **Context:** `"""Get all available sources."""`
- **See:** [article_router.py docs](./article_router_docs.md)

### `await`
- **Occurrences:** 4
- **Context:** `return await article_service.get_articles(`
- **See:** [article_router.py docs](./article_router_docs.md)


## C

### `categories`
- **Occurrences:** 2
- **Context:** `@router.get("/categories/list", response_model=List[Dict[str, Any]])`
- **See:** [article_router.py docs](./article_router_docs.md)

### `categories/list`
- **Occurrences:** 1
- **Context:** `@router.get("/categories/list", response_model=List[Dict[str, Any]])`
- **See:** [article_router.py docs](./article_router_docs.md)

### `category`
- **Occurrences:** 6
- **Context:** `category: Optional[str] = Query(None, description="Filter by category"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `counts`
- **Occurrences:** 1
- **Context:** `"""Get all available categories with article counts."""`
- **See:** [article_router.py docs](./article_router_docs.md)


## D

### `Dict`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)

### `date`
- **Occurrences:** 4
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by start date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `date_from`
- **Occurrences:** 4
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by start date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `date_to`
- **Occurrences:** 4
- **Context:** `date_to: Optional[str] = Query(None, description="Filter by end date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `def`
- **Occurrences:** 4
- **Context:** `async def read_articles(`
- **See:** [article_router.py docs](./article_router_docs.md)

### `description`
- **Occurrences:** 7
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `dict`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)


## E

### `end`
- **Occurrences:** 2
- **Context:** `date_to: Optional[str] = Query(None, description="Filter by end date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)


## F

### `Filter`
- **Occurrences:** 8
- **Context:** `source: Optional[str] = Query(None, description="Filter by source name"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `fastapi`
- **Occurrences:** 1
- **Context:** `from fastapi import APIRouter, Query`
- **See:** [article_router.py docs](./article_router_docs.md)

### `filter`
- **Occurrences:** 8
- **Context:** `source: Optional[str] = Query(None, description="Filter by source name"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `Get all articles with pagination and filtering.`
- **See:** [article_router.py docs](./article_router_docs.md)

### `format`
- **Occurrences:** 4
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by start date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)


## G

### `Get`
- **Occurrences:** 8
- **Context:** `@router.get("/", response_model=PaginatedArticles)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `get`
- **Occurrences:** 8
- **Context:** `@router.get("/", response_model=PaginatedArticles)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `get_article`
- **Occurrences:** 1
- **Context:** `return await article_service.get_article(article_id=article_id)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `get_articles`
- **Occurrences:** 1
- **Context:** `return await article_service.get_articles(`
- **See:** [article_router.py docs](./article_router_docs.md)

### `get_categories`
- **Occurrences:** 1
- **Context:** `return await article_service.get_categories()`
- **See:** [article_router.py docs](./article_router_docs.md)

### `get_sources`
- **Occurrences:** 1
- **Context:** `return await article_service.get_sources()`
- **See:** [article_router.py docs](./article_router_docs.md)


## I

### `Items`
- **Occurrences:** 2
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `int`
- **Occurrences:** 3
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [article_router.py docs](./article_router_docs.md)


## L

### `List`
- **Occurrences:** 5
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)

### `list`
- **Occurrences:** 5
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)


## M

### `max`
- **Occurrences:** 1
- **Context:** `- **per_page**: Number of items per page (max 100)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)

### `models.article_schemas`
- **Occurrences:** 1
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)


## N

### `Number`
- **Occurrences:** 3
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `name`
- **Occurrences:** 2
- **Context:** `source: Optional[str] = Query(None, description="Filter by source name"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `number`
- **Occurrences:** 3
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [article_router.py docs](./article_router_docs.md)


## O

### `Optional`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)

### `optional`
- **Occurrences:** 6
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)


## P

### `Page`
- **Occurrences:** 8
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `PaginatedArticles`
- **Occurrences:** 2
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)

### `page`
- **Occurrences:** 8
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `paginatedarticles`
- **Occurrences:** 2
- **Context:** `from models.article_schemas import Article, PaginatedArticles`
- **See:** [article_router.py docs](./article_router_docs.md)

### `pagination`
- **Occurrences:** 1
- **Context:** `Get all articles with pagination and filtering.`
- **See:** [article_router.py docs](./article_router_docs.md)

### `per`
- **Occurrences:** 2
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `per_page`
- **Occurrences:** 4
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [article_router.py docs](./article_router_docs.md)


## Q

### `Query`
- **Occurrences:** 8
- **Context:** `from fastapi import APIRouter, Query`
- **See:** [article_router.py docs](./article_router_docs.md)

### `query`
- **Occurrences:** 8
- **Context:** `from fastapi import APIRouter, Query`
- **See:** [article_router.py docs](./article_router_docs.md)


## R

### `read_article`
- **Occurrences:** 1
- **Context:** `async def read_article(article_id: int):`
- **See:** [article_router.py docs](./article_router_docs.md)

### `read_articles`
- **Occurrences:** 1
- **Context:** `async def read_articles(`
- **See:** [article_router.py docs](./article_router_docs.md)

### `read_categories`
- **Occurrences:** 1
- **Context:** `async def read_categories():`
- **See:** [article_router.py docs](./article_router_docs.md)

### `read_sources`
- **Occurrences:** 1
- **Context:** `async def read_sources():`
- **See:** [article_router.py docs](./article_router_docs.md)

### `response_model`
- **Occurrences:** 4
- **Context:** `@router.get("/", response_model=PaginatedArticles)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `retrieve`
- **Occurrences:** 1
- **Context:** `- **article_id**: ID of the article to retrieve`
- **See:** [article_router.py docs](./article_router_docs.md)

### `router`
- **Occurrences:** 5
- **Context:** `router = APIRouter()`
- **See:** [article_router.py docs](./article_router_docs.md)


## S

### `Search`
- **Occurrences:** 6
- **Context:** `search: Optional[str] = Query(None, description="Search in title and summary"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `search`
- **Occurrences:** 6
- **Context:** `search: Optional[str] = Query(None, description="Search in title and summary"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.article_service import article_service`
- **See:** [article_router.py docs](./article_router_docs.md)

### `services.article_service`
- **Occurrences:** 1
- **Context:** `from services.article_service import article_service`
- **See:** [article_router.py docs](./article_router_docs.md)

### `source`
- **Occurrences:** 6
- **Context:** `source: Optional[str] = Query(None, description="Filter by source name"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `sources`
- **Occurrences:** 2
- **Context:** `@router.get("/sources/list", response_model=List[str])`
- **See:** [article_router.py docs](./article_router_docs.md)

### `sources/list`
- **Occurrences:** 1
- **Context:** `@router.get("/sources/list", response_model=List[str])`
- **See:** [article_router.py docs](./article_router_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `Get a specific article by ID.`
- **See:** [article_router.py docs](./article_router_docs.md)

### `start`
- **Occurrences:** 2
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by start date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `starting`
- **Occurrences:** 1
- **Context:** `- **page**: Page number (starting from 1)`
- **See:** [article_router.py docs](./article_router_docs.md)

### `str`
- **Occurrences:** 7
- **Context:** `source: Optional[str] = Query(None, description="Filter by source name"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `summary`
- **Occurrences:** 2
- **Context:** `search: Optional[str] = Query(None, description="Search in title and summary"),`
- **See:** [article_router.py docs](./article_router_docs.md)


## T

### `title`
- **Occurrences:** 2
- **Context:** `search: Optional[str] = Query(None, description="Search in title and summary"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Dict, Any`
- **See:** [article_router.py docs](./article_router_docs.md)


## Y

### `YYYY`
- **Occurrences:** 4
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by start date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)

### `yyyy`
- **Occurrences:** 4
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by start date (format: YYYY-MM-DD)"),`
- **See:** [article_router.py docs](./article_router_docs.md)

