# plan_task.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/plan_task.py`
**Size:** 1562 bytes
**Last Modified:** 2025-11-15T12:51:45.559493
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
- **Lines:** 49
- **Characters:** 1562

## Source Code
```python
from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from sqlalchemy import String, DateTime, Enum as SQLEnum, JSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class TaskStatus(str, Enum):
    queued = "queued"
    in_progress = "in_progress"
    success = "success"
    error = "error"

    @classmethod
    def _missing_(cls, value):
        """Handle case-insensitive enum values."""
        for member in cls:
            if member.value.lower() == value.lower():
                return member
        return None


class Base(DeclarativeBase):
    pass


class PlanTask(Base):
    """Model for tracking plan tasks and their states."""

    __tablename__ = "plan_tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    trip_plan_id: Mapped[str] = mapped_column(String(50), index=True)
    task_type: Mapped[str] = mapped_column(String(50))
    status: Mapped[TaskStatus] = mapped_column(
        SQLEnum(TaskStatus, name="plan_task_status")
    )
    input_data: Mapped[dict] = mapped_column(JSON)
    output_data: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    error_message: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

```

## Overview
Handle case-insensitive enum values.

This Python file contains:
- 3 class(es)
- 1 function(s)
- 5 import statement(s)

## Detailed Analysis

### Class: `TaskStatus`
Methods: `_missing_`

### Class: `Base`

### Class: `PlanTask`


## Dependencies
- `datetime`
- `enum`
- `typing`
- `sqlalchemy`
- `sqlalchemy.orm`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/index.md)

**Potential test file:** `plan_task_test.py`

