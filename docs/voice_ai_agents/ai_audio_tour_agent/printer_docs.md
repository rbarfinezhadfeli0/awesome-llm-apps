# printer.py Documentation
**File Path:** `voice_ai_agents/ai_audio_tour_agent/printer.py`
**Size:** 1477 bytes
**Last Modified:** 2025-11-15T12:51:46.122501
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
- **Lines:** 46
- **Characters:** 1475

## Source Code
```python
from typing import Any

from rich.console import Console, Group
from rich.live import Live
from rich.spinner import Spinner


class Printer:
    """
    Simple wrapper to stream status updates. Used by the financial bot
    manager as it orchestrates planning, search and writing.
    """

    def __init__(self, console: Console) -> None:
        self.live = Live(console=console)
        self.items: dict[str, tuple[str, bool]] = {}
        self.hide_done_ids: set[str] = set()
        self.live.start()

    def end(self) -> None:
        self.live.stop()

    def hide_done_checkmark(self, item_id: str) -> None:
        self.hide_done_ids.add(item_id)

    def update_item(
        self, item_id: str, content: str, is_done: bool = False, hide_checkmark: bool = False
    ) -> None:
        self.items[item_id] = (content, is_done)
        if hide_checkmark:
            self.hide_done_ids.add(item_id)
        self.flush()

    def mark_item_done(self, item_id: str) -> None:
        self.items[item_id] = (self.items[item_id][0], True)
        self.flush()

    def flush(self) -> None:
        renderables: list[Any] = []
        for item_id, (content, is_done) in self.items.items():
            if is_done:
                prefix = "✅ " if item_id not in self.hide_done_ids else ""
                renderables.append(prefix + content)
            else:
                renderables.append(Spinner("dots", text=content))
        self.live.update(Group(*renderables))

```

## Overview
    Simple wrapper to stream status updates. Used by the financial bot
    manager as it orchestrates planning, search and writing.
    

This Python file contains:
- 1 class(es)
- 6 function(s)
- 4 import statement(s)

## Detailed Analysis

### Class: `Printer`


## Dependencies
- `typing`
- `rich.console`
- `rich.live`
- `rich.spinner`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `voice_ai_agents/ai_audio_tour_agent/` - [View folder docs](../voice_ai_agents/ai_audio_tour_agent/index.md)

**Potential test file:** `printer_test.py`

