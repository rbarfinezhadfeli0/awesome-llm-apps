# views.py Documentation
**File Path:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/desktop/views.py`
**Size:** 937 bytes
**Last Modified:** 2025-11-15T12:51:45.737495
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
- **Lines:** 38
- **Characters:** 937

## Source Code
```python
from windows_use.tree.views import TreeState
from dataclasses import dataclass
from typing import Literal,Optional

@dataclass
class App:
    name:str
    depth:int
    status:Literal['Maximized','Minimized','Normal']
    size:'Size'

    def to_string(self):
        return f'Name: {self.name}|Depth: {self.depth}|Status: {self.status}|Size: {self.size.to_string()}'

@dataclass
class Size:
    width:int
    height:int

    def to_string(self):
        return f'({self.width},{self.height})'

@dataclass
class DesktopState:
    apps:list[App]
    active_app:Optional[App]
    screenshot:bytes|None
    tree_state:TreeState

    def active_app_to_string(self):
        if self.active_app is None:
            return 'No active app'
        return self.active_app.to_string()

    def apps_to_string(self):
        if len(self.apps)==0:
            return 'No apps opened'
        return '\n'.join([app.to_string() for app in self.apps])
```

## Overview

This Python file contains:
- 4 class(es)
- 4 function(s)
- 3 import statement(s)

## Detailed Analysis

### Class: `App`
Methods: `to_string`, `to_string`, `active_app_to_string`, `apps_to_string`

### Class: `Size`
Methods: `to_string`, `active_app_to_string`, `apps_to_string`

### Class: `DesktopState`
Methods: `active_app_to_string`, `apps_to_string`


## Dependencies
- `windows_use.tree.views`
- `dataclasses`
- `typing`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/desktop/` - [View folder docs](../advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/desktop/index.md)

**Potential test file:** `views_test.py`

