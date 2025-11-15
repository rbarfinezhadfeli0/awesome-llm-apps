# connection.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/connection.py`
**Size:** 690 bytes
**Last Modified:** 2025-11-15T12:51:45.610493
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
- **Lines:** 27
- **Characters:** 690

## Source Code
```python
import sqlite3
from contextlib import contextmanager


@contextmanager
def db_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def execute_query(db_path, query, params=(), fetch=False, fetch_one=False):
    with db_connection(db_path) as conn:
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

```

## Overview

This Python file contains:
- 0 class(es)
- 2 function(s)
- 2 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`db_connection(db_path)`**

## Dependencies
- `sqlite3`
- `contextlib`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/index.md)

**Potential test file:** `connection_test.py`

