# db_service.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/db_service.py`
**Size:** 2655 bytes
**Last Modified:** 2025-11-15T12:51:45.624494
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
- **Lines:** 75
- **Characters:** 2655

## Source Code
```python
import os
from typing import Dict, List, Any, Tuple, Union
from fastapi import HTTPException
from contextlib import contextmanager
import sqlite3
from db.config import get_db_path


@contextmanager
def db_connection(db_path: str):
    """Context manager for database connections."""
    if not os.path.exists(db_path):
        raise HTTPException(status_code=404, detail=f"Database {db_path} not found. Initialize the database first.")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


class DatabaseService:
    """Service for managing database connections and operations."""

    def __init__(self, db_name: str):
        """
        Initialize the database service.

        Args:
            db_name: Name of the database (sources_db, tracking_db, etc.)
        """
        self.db_path = get_db_path(db_name)

    async def execute_query(
        self, query: str, params: Tuple = (), fetch: bool = False, fetch_one: bool = False
    ) -> Union[List[Dict[str, Any]], Dict[str, Any], int]:
        """Execute a query with error handling for FastAPI."""
        try:
            with db_connection(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)

                if fetch_one:
                    result = cursor.fetchone()
                    return dict(result) if result else None
                elif fetch:
                    return [dict(row) for row in cursor.fetchall()]
                else:
                    conn.commit()
                    return cursor.lastrowid
        except Exception as e:
            if isinstance(e, HTTPException):
                raise e
            raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

    async def execute_write_many(self, query: str, params_list: List[Tuple]) -> int:
        """Execute multiple write operations in a single transaction."""
        try:
            with db_connection(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.executemany(query, params_list)
                conn.commit()
                return cursor.rowcount
        except Exception as e:
            if isinstance(e, HTTPException):
                raise e
            raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")



sources_db = DatabaseService(db_name="sources_db")
tracking_db = DatabaseService(db_name="tracking_db")
podcasts_db = DatabaseService(db_name="podcasts_db")
tasks_db = DatabaseService(db_name="tasks_db")
social_media_db = DatabaseService(db_name="social_media_db")

```

## Overview
Context manager for database connections.

This Python file contains:
- 1 class(es)
- 4 function(s)
- 6 import statement(s)

## Detailed Analysis

### Class: `DatabaseService`
Methods: `__init__`

### Top-Level Functions
- **`db_connection(db_path: str)`**

## Dependencies
- `os`
- `typing`
- `fastapi`
- `contextlib`
- `sqlite3`
- `db.config`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/index.md)

**Potential test file:** `db_service_test.py`

