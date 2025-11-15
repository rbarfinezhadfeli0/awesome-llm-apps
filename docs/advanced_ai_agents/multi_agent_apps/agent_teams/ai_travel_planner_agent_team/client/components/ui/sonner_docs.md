# sonner.tsx Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/components/ui/sonner.tsx`
**Size:** 564 bytes
**Last Modified:** 2025-11-15T12:51:45.585493
**Extension:** `.tsx`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** React TSX
- **Lines:** 25
- **Characters:** 564

## Source Code
```tsx
"use client"

import { useTheme } from "next-themes"
import { Toaster as Sonner, ToasterProps } from "sonner"

const Toaster = ({ ...props }: ToasterProps) => {
  const { theme = "system" } = useTheme()

  return (
    <Sonner
      theme={theme as ToasterProps["theme"]}
      className="toaster group"
      style={
        {
          "--normal-bg": "var(--popover)",
          "--normal-text": "var(--popover-foreground)",
          "--normal-border": "var(--border)",
        } as React.CSSProperties
      }
      {...props}
    />
  )
}

export { Toaster }

```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 0 function(s)
- 1 arrow function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `next-themes`
- `sonner`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/components/ui/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/components/ui/index.md)

**Potential test file:** `sonner_test.tsx`

