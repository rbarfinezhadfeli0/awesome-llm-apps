# migration.sql Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601105031_trip/migration.sql`
**Size:** 1200 bytes
**Last Modified:** 2025-11-15T12:51:45.592493
**Extension:** `.sql`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** SQL Script
- **Lines:** 36
- **Characters:** 1200

## Source Code
```sql
-- CreateTable
CREATE TABLE "trip_plan" (
    "id" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "destination" TEXT NOT NULL,
    "startingLocation" TEXT NOT NULL,
    "travelDatesStart" TEXT NOT NULL,
    "travelDatesEnd" TEXT,
    "dateInputType" TEXT NOT NULL DEFAULT 'picker',
    "duration" INTEGER,
    "travelingWith" TEXT NOT NULL,
    "adults" INTEGER NOT NULL DEFAULT 1,
    "children" INTEGER NOT NULL DEFAULT 0,
    "ageGroups" TEXT[],
    "budget" DOUBLE PRECISION NOT NULL,
    "budgetCurrency" TEXT NOT NULL DEFAULT 'USD',
    "travelStyle" TEXT NOT NULL,
    "budgetFlexible" BOOLEAN NOT NULL DEFAULT false,
    "vibes" TEXT[],
    "priorities" TEXT[],
    "interests" TEXT,
    "rooms" INTEGER NOT NULL DEFAULT 1,
    "pace" INTEGER[],
    "planningStyle" TEXT,
    "beenThereBefore" TEXT,
    "lovedPlaces" TEXT,
    "additionalInfo" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,
    "userId" TEXT,

    CONSTRAINT "trip_plan_pkey" PRIMARY KEY ("id")
);

-- AddForeignKey
ALTER TABLE "trip_plan" ADD CONSTRAINT "trip_plan_userId_fkey" FOREIGN KEY ("userId") REFERENCES "user"("id") ON DELETE CASCADE ON UPDATE CASCADE;

```

## Overview
A sql script with 36 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601105031_trip/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601105031_trip/index.md)

**Potential test file:** `migration_test.sql`

