# auth-client.ts Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/auth-client.ts`
**Size:** 273 bytes
**Last Modified:** 2025-11-15T12:51:45.586493
**Extension:** `.ts`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** TypeScript
- **Lines:** 12
- **Characters:** 273

## Source Code
```typescript
import { createAuthClient } from "better-auth/react"

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_BASE_URL || "",
  redirects: {
    afterSignIn: "/plan",
    afterSignOut: "/auth"
  },
  fetchOptions: {
    credentials: "include"
  }
})
```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 0 function(s)
- 0 arrow function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `better-auth/react`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/index.md)

**Potential test file:** `auth-client_test.ts`

