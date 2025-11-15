# prisma.ts Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/prisma.ts`
**Size:** 390 bytes
**Last Modified:** 2025-11-15T12:51:45.587493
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
- **Lines:** 13
- **Characters:** 390

## Source Code
```typescript
import { PrismaClient } from "@/lib/generated/prisma";

const globalForPrisma = globalThis as unknown as {
  prisma: PrismaClient | undefined;
};

export const prisma =
  globalForPrisma.prisma ??
  new PrismaClient({
    log: process.env.NODE_ENV === "development" ? ["query", "error", "warn"] : ["error"],
  });

if (process.env.NODE_ENV !== "production") globalForPrisma.prisma = prisma;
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
- `@/lib/generated/prisma`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/index.md)

**Potential test file:** `prisma_test.ts`

