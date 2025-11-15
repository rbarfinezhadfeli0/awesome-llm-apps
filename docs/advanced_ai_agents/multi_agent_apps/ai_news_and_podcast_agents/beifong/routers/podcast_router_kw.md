# podcast_router.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/podcast_router.py`

**Total Keywords:** 165


## A

### `APIRouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Audio`
- **Occurrences:** 12
- **Context:** `has_audio: Optional[bool] = Query(None, description="Filter by audio availability"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `about`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `apirouter`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `async`
- **Occurrences:** 12
- **Context:** `async def get_podcasts(`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `attach`
- **Occurrences:** 2
- **Context:** `- **podcast_id**: The ID of the podcast to attach the audio to`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `audio`
- **Occurrences:** 12
- **Context:** `has_audio: Optional[bool] = Query(None, description="Filter by audio availability"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `audio_path`
- **Occurrences:** 3
- **Context:** `audio_path = os.path.join("podcasts", "audio", filename)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `audio_url`
- **Occurrences:** 6
- **Context:** `audio_url = await podcast_service.get_podcast_audio_url(podcast)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `availability`
- **Occurrences:** 1
- **Context:** `has_audio: Optional[bool] = Query(None, description="Filter by audio availability"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `available`
- **Occurrences:** 3
- **Context:** `Get a list of available podcast formats for filtering.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `await`
- **Occurrences:** 15
- **Context:** `return await podcast_service.get_podcasts(`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## B

### `Body`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `banner`
- **Occurrences:** 3
- **Context:** `@router.post("/{podcast_id}/banner", response_model=Podcast)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `banner_images`
- **Occurrences:** 12
- **Context:** `banner_images = podcast.get("banner_images", [])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `body`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `has_audio: Optional[bool] = Query(None, description="Filter by audio availability"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## C

### `Create`
- **Occurrences:** 1
- **Context:** `Create a new podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `code`
- **Occurrences:** 1
- **Context:** `language_code: Optional[str] = Query(None, description="Filter by language code"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `codes`
- **Occurrences:** 2
- **Context:** `@router.get("/language-codes", response_model=List[str])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `content`
- **Occurrences:** 12
- **Context:** `Returns the podcast metadata and content.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `Create a new podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `create_podcast`
- **Occurrences:** 2
- **Context:** `async def create_podcast(podcast_data: PodcastCreate = Body(...)):`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `created`
- **Occurrences:** 1
- **Context:** `Returns the created podcast metadata.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## D

### `Delete`
- **Occurrences:** 4
- **Context:** `@router.delete("/{podcast_id}")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `data`
- **Occurrences:** 2
- **Context:** `- **podcast_data**: Podcast data including title, date, content, sources, language_code, and tts_eng...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `date`
- **Occurrences:** 7
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by date from (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `date_from`
- **Occurrences:** 3
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by date from (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `date_to`
- **Occurrences:** 3
- **Context:** `date_to: Optional[str] = Query(None, description="Filter by date to (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `datetime`
- **Occurrences:** 3
- **Context:** `from datetime import datetime`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `async def get_podcasts(`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `del`
- **Occurrences:** 4
- **Context:** `del podcast["sources"]`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `delete`
- **Occurrences:** 4
- **Context:** `@router.delete("/{podcast_id}")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `delete_podcast`
- **Occurrences:** 2
- **Context:** `async def delete_podcast(podcast_id: int = Path(..., description="The ID of the podcast to delete"))...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `deleted`
- **Occurrences:** 2
- **Context:** `return {"message": f"Podcast {podcast_id} deleted successfully"}`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `description`
- **Occurrences:** 15
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `detail`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Audio file not found")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `detailed`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `update_data = {k: v for k, v in podcast_data.dict().items() if v is not None}`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `download`
- **Occurrences:** 1
- **Context:** `Returns the audio file as a download.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## E

### `engine`
- **Occurrences:** 1
- **Context:** `tts_engine: Optional[str] = Query(None, description="Filter by TTS engine"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `engines`
- **Occurrences:** 2
- **Context:** `@router.get("/tts-engines", response_model=List[str])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `existing`
- **Occurrences:** 1
- **Context:** `Update an existing podcast's metadata and/or content.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `exists`
- **Occurrences:** 1
- **Context:** `if not os.path.exists(audio_path):`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## F

### `File`
- **Occurrences:** 17
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `FileResponse`
- **Occurrences:** 2
- **Context:** `from fastapi.responses import FileResponse`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Filter`
- **Occurrences:** 5
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by date from (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `fastapi`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `fastapi.responses`
- **Occurrences:** 1
- **Context:** `from fastapi.responses import FileResponse`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `file`
- **Occurrences:** 17
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `filename`
- **Occurrences:** 6
- **Context:** `@router.get("/audio/{filename}")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `fileresponse`
- **Occurrences:** 2
- **Context:** `from fastapi.responses import FileResponse`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `filter`
- **Occurrences:** 5
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by date from (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `filtering`
- **Occurrences:** 4
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `formats`
- **Occurrences:** 2
- **Context:** `@router.get("/formats", response_model=List[str])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Audio file not found")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## G

### `Get`
- **Occurrences:** 18
- **Context:** `@router.get("/", response_model=PaginatedPodcasts)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get`
- **Occurrences:** 18
- **Context:** `@router.get("/", response_model=PaginatedPodcasts)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_audio_file`
- **Occurrences:** 1
- **Context:** `async def get_audio_file(filename: str = Path(..., description="The filename of the audio file")):`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_language_codes`
- **Occurrences:** 2
- **Context:** `async def get_language_codes():`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_podcast`
- **Occurrences:** 2
- **Context:** `async def get_podcast(podcast_id: int = Path(..., description="The ID of the podcast to retrieve")):`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_podcast_audio_url`
- **Occurrences:** 2
- **Context:** `audio_url = await podcast_service.get_podcast_audio_url(podcast)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_podcast_by_identifier`
- **Occurrences:** 2
- **Context:** `async def get_podcast_by_identifier(identifier: str = Path(..., description="The unique identifier o...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_podcast_content`
- **Occurrences:** 2
- **Context:** `content = await podcast_service.get_podcast_content(podcast_id)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_podcast_formats`
- **Occurrences:** 2
- **Context:** `async def get_podcast_formats():`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_podcasts`
- **Occurrences:** 2
- **Context:** `async def get_podcasts(`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `get_tts_engines`
- **Occurrences:** 2
- **Context:** `async def get_tts_engines():`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## H

### `HTTPException`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `has_audio`
- **Occurrences:** 3
- **Context:** `has_audio: Optional[bool] = Query(None, description="Filter by audio availability"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `httpexception`
- **Occurrences:** 2
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## I

### `Items`
- **Occurrences:** 2
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `identifier`
- **Occurrences:** 8
- **Context:** `@router.get("/by-identifier/{identifier}", response_model=PodcastDetail)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `image`
- **Occurrences:** 2
- **Context:** `Upload a banner image for a podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `including`
- **Occurrences:** 1
- **Context:** `- **podcast_data**: Podcast data including title, date, content, sources, language_code, and tts_eng...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `information`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `audio_path = os.path.join("podcasts", "audio", filename)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## L

### `List`
- **Occurrences:** 8
- **Context:** `from typing import List, Optional`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `language`
- **Occurrences:** 3
- **Context:** `language_code: Optional[str] = Query(None, description="Filter by language code"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `language-codes`
- **Occurrences:** 1
- **Context:** `@router.get("/language-codes", response_model=List[str])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `language_code`
- **Occurrences:** 6
- **Context:** `language_code: Optional[str] = Query(None, description="Filter by language code"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `list`
- **Occurrences:** 8
- **Context:** `from typing import List, Optional`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## M

### `message`
- **Occurrences:** 3
- **Context:** `Returns a success message.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `metadata`
- **Occurrences:** 5
- **Context:** `Returns the podcast metadata and content.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `models.podcast_schemas`
- **Occurrences:** 1
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## N

### `new`
- **Occurrences:** 1
- **Context:** `Create a new podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `update_data = {k: v for k, v in podcast_data.dict().items() if v is not None}`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `date = podcast_data.date or datetime.now().strftime("%Y-%m-%d")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `number`
- **Occurrences:** 1
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## O

### `Optional`
- **Occurrences:** 8
- **Context:** `from typing import List, Optional`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `optional`
- **Occurrences:** 8
- **Context:** `from typing import List, Optional`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## P

### `Page`
- **Occurrences:** 5
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `PaginatedPodcasts`
- **Occurrences:** 2
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Parameters`
- **Occurrences:** 8
- **Context:** `Parameters:`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Path`
- **Occurrences:** 10
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Podcast`
- **Occurrences:** 57
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `PodcastCreate`
- **Occurrences:** 2
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `PodcastDetail`
- **Occurrences:** 3
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `PodcastUpdate`
- **Occurrences:** 2
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `page`
- **Occurrences:** 5
- **Context:** `page: int = Query(1, ge=1, description="Page number"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `paginated`
- **Occurrences:** 1
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `paginatedpodcasts`
- **Occurrences:** 2
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `parameters`
- **Occurrences:** 8
- **Context:** `Parameters:`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `path`
- **Occurrences:** 10
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `per`
- **Occurrences:** 1
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `per_page`
- **Occurrences:** 3
- **Context:** `per_page: int = Query(10, ge=1, le=100, description="Items per page"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcast`
- **Occurrences:** 57
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcast_data`
- **Occurrences:** 11
- **Context:** `async def create_podcast(podcast_data: PodcastCreate = Body(...)):`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcast_id`
- **Occurrences:** 24
- **Context:** `@router.get("/{podcast_id}", response_model=PodcastDetail)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcast_schemas`
- **Occurrences:** 1
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcast_service`
- **Occurrences:** 17
- **Context:** `from services.podcast_service import podcast_service`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcastcreate`
- **Occurrences:** 2
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcastdetail`
- **Occurrences:** 3
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcasts`
- **Occurrences:** 2
- **Context:** `Get a paginated list of podcasts with optional filtering.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `podcastupdate`
- **Occurrences:** 2
- **Context:** `from models.podcast_schemas import Podcast, PodcastDetail, PodcastCreate, PodcastUpdate, PaginatedPo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `@router.post("/", response_model=Podcast)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `put`
- **Occurrences:** 1
- **Context:** `@router.put("/{podcast_id}", response_model=Podcast)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## Q

### `Query`
- **Occurrences:** 9
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `query`
- **Occurrences:** 9
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## R

### `Returns`
- **Occurrences:** 8
- **Context:** `Returns the podcast metadata and content.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `raise`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Audio file not found")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `response_model`
- **Occurrences:** 10
- **Context:** `@router.get("/", response_model=PaginatedPodcasts)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `responses`
- **Occurrences:** 1
- **Context:** `from fastapi.responses import FileResponse`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `retrieve`
- **Occurrences:** 4
- **Context:** `async def get_podcast(podcast_id: int = Path(..., description="The ID of the podcast to retrieve")):`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `returns`
- **Occurrences:** 8
- **Context:** `Returns the podcast metadata and content.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `router`
- **Occurrences:** 13
- **Context:** `router = APIRouter()`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## S

### `Search`
- **Occurrences:** 4
- **Context:** `search: Optional[str] = Query(None, description="Search in title"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `search`
- **Occurrences:** 4
- **Context:** `search: Optional[str] = Query(None, description="Search in title"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.podcast_service import podcast_service`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `services.podcast_service`
- **Occurrences:** 1
- **Context:** `from services.podcast_service import podcast_service`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `sources`
- **Occurrences:** 15
- **Context:** `sources = podcast.get("sources", [])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `specific`
- **Occurrences:** 2
- **Context:** `Get detailed information about a specific podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `status_code`
- **Occurrences:** 1
- **Context:** `raise HTTPException(status_code=404, detail="Audio file not found")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `str`
- **Occurrences:** 10
- **Context:** `search: Optional[str] = Query(None, description="Search in title"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `strftime`
- **Occurrences:** 1
- **Context:** `date = podcast_data.date or datetime.now().strftime("%Y-%m-%d")`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `string`
- **Occurrences:** 1
- **Context:** `Get detailed information about a specific podcast using string identifier.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `success`
- **Occurrences:** 3
- **Context:** `Returns a success message.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `successfully`
- **Occurrences:** 1
- **Context:** `return {"message": f"Podcast {podcast_id} deleted successfully"}`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## T

### `TTS`
- **Occurrences:** 3
- **Context:** `tts_engine: Optional[str] = Query(None, description="Filter by TTS engine"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `title`
- **Occurrences:** 4
- **Context:** `search: Optional[str] = Query(None, description="Search in title"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `tts`
- **Occurrences:** 3
- **Context:** `tts_engine: Optional[str] = Query(None, description="Filter by TTS engine"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `tts-engines`
- **Occurrences:** 1
- **Context:** `@router.get("/tts-engines", response_model=List[str])`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `tts_engine`
- **Occurrences:** 6
- **Context:** `tts_engine: Optional[str] = Query(None, description="Filter by TTS engine"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## U

### `Update`
- **Occurrences:** 3
- **Context:** `async def update_podcast(podcast_id: int = Path(..., description="The ID of the podcast to update"),...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Updated`
- **Occurrences:** 4
- **Context:** `- **podcast_data**: Updated data for the podcast`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `Upload`
- **Occurrences:** 4
- **Context:** `Upload an audio file for a podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `UploadFile`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `unique`
- **Occurrences:** 2
- **Context:** `async def get_podcast_by_identifier(identifier: str = Path(..., description="The unique identifier o...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `async def update_podcast(podcast_id: int = Path(..., description="The ID of the podcast to update"),...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `update_data`
- **Occurrences:** 2
- **Context:** `update_data = {k: v for k, v in podcast_data.dict().items() if v is not None}`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `update_podcast`
- **Occurrences:** 2
- **Context:** `async def update_podcast(podcast_id: int = Path(..., description="The ID of the podcast to update"),...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `updated`
- **Occurrences:** 4
- **Context:** `- **podcast_data**: Updated data for the podcast`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `upload`
- **Occurrences:** 4
- **Context:** `Upload an audio file for a podcast.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `upload_audio`
- **Occurrences:** 1
- **Context:** `async def upload_audio(podcast_id: int = Path(..., description="The ID of the podcast"), file: Uploa...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `upload_banner`
- **Occurrences:** 1
- **Context:** `async def upload_banner(podcast_id: int = Path(..., description="The ID of the podcast"), file: Uplo...`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `upload_podcast_audio`
- **Occurrences:** 1
- **Context:** `return await podcast_service.upload_podcast_audio(podcast_id, file)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `upload_podcast_banner`
- **Occurrences:** 1
- **Context:** `return await podcast_service.upload_podcast_banner(podcast_id, file)`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `uploadfile`
- **Occurrences:** 3
- **Context:** `from fastapi import APIRouter, HTTPException, File, UploadFile, Body, Query, Path`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `Get detailed information about a specific podcast using string identifier.`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## W

### `was`
- **Occurrences:** 1
- **Context:** `return {"message": "No podcast was deleted"}`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)


## Y

### `YYYY`
- **Occurrences:** 2
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by date from (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

### `yyyy`
- **Occurrences:** 2
- **Context:** `date_from: Optional[str] = Query(None, description="Filter by date from (YYYY-MM-DD)"),`
- **See:** [podcast_router.py docs](./podcast_router_docs.md)

