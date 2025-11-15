# auth.ts Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/auth.ts`
**Size:** 349 bytes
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
- **Lines:** 15
- **Characters:** 349

## Source Code
```typescript

import { betterAuth } from "better-auth";
import { prismaAdapter } from "better-auth/adapters/prisma";
import { PrismaClient } from "@/lib/generated/prisma";

const prisma = new PrismaClient();

export const auth = betterAuth({
  database: prismaAdapter(prisma, {
    provider: "postgresql",
  }),
  emailAndPassword: {
    enabled: true,
  },
});

```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 0 function(s)
- 0 arrow function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `better-auth`
- `better-auth/adapters/prisma`
- `@/lib/generated/prisma`

## Security & Performance
⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/lib/index.md)

**Potential test file:** `auth_test.ts`

