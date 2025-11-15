# migration.sql Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601112349_/migration.sql`
**Size:** 207 bytes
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
- **Lines:** 8
- **Characters:** 207

## Source Code
```sql
/*
  Warnings:

  - You are about to drop the column `planningStyle` on the `trip_plan` table. All the data in the column will be lost.

*/
-- AlterTable
ALTER TABLE "trip_plan" DROP COLUMN "planningStyle";

```

## Overview
A sql script with 8 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601112349_/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/prisma/migrations/20250601112349_/index.md)

**Potential test file:** `migration_test.sql`

