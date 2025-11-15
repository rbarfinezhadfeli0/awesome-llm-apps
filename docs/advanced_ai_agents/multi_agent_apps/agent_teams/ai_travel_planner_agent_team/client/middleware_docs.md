# middleware.ts Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/middleware.ts`
**Size:** 706 bytes
**Last Modified:** 2025-11-15T12:51:45.588493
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
- **Lines:** 34
- **Characters:** 706

## Source Code
```typescript
import { NextRequest, NextResponse } from "next/server";

const BASE_URL = process.env.NEXT_PUBLIC_BASE_URL

export async function middleware(request: NextRequest) {

  console.log("Host: ", BASE_URL);

  const url = `${BASE_URL}/api/auth/get-session`;

  console.log("URL: ", url);

  const response = await fetch(url, {
    headers: {
      cookie: request.headers.get("cookie") || "",
    },
  });

  if (!response.ok) {
    return NextResponse.redirect(new URL("/auth", request.url));
  }

  const session = await response.json();

  if (!session) {
    return NextResponse.redirect(new URL("/auth", request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: ["/plan",],
};
```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 1 function(s)
- 0 arrow function(s)
- 1 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `next/server`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/index.md)

**Potential test file:** `middleware_test.ts`

