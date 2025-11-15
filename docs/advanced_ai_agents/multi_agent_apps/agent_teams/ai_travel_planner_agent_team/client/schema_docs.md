# schema.sql Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/schema.sql`
**Size:** 1325 bytes
**Last Modified:** 2025-11-15T12:51:45.593493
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
- **Lines:** 30
- **Characters:** 1325

## Source Code
```sql
-- Create trip_plan_status table
CREATE TABLE "trip_plan_status" (
  "id" TEXT NOT NULL,
  "tripPlanId" TEXT NOT NULL,
  "status" TEXT NOT NULL DEFAULT 'pending',
  "currentStep" TEXT,
  "error" TEXT,
  "startedAt" TIMESTAMP,
  "completedAt" TIMESTAMP,
  "createdAt" TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  "updatedAt" TIMESTAMP NOT NULL,
  CONSTRAINT "trip_plan_status_pkey" PRIMARY KEY ("id"),
  CONSTRAINT "trip_plan_status_tripPlanId_key" UNIQUE ("tripPlanId"),
  CONSTRAINT "trip_plan_status_tripPlanId_fkey" FOREIGN KEY ("tripPlanId") REFERENCES "trip_plan"("id") ON DELETE CASCADE
);
-- Create trip_plan_output table
CREATE TABLE "trip_plan_output" (
  "id" TEXT NOT NULL,
  "tripPlanId" TEXT NOT NULL,
  "itinerary" TEXT NOT NULL,
  "summary" TEXT,
  "createdAt" TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  "updatedAt" TIMESTAMP NOT NULL,
  CONSTRAINT "trip_plan_output_pkey" PRIMARY KEY ("id"),
  CONSTRAINT "trip_plan_output_tripPlanId_key" UNIQUE ("tripPlanId"),
  CONSTRAINT "trip_plan_output_tripPlanId_fkey" FOREIGN KEY ("tripPlanId") REFERENCES "trip_plan"("id") ON DELETE CASCADE
);
-- Create indexes for better query performance
CREATE INDEX "idx_trip_plan_status_tripPlanId" ON "trip_plan_status"("tripPlanId");
CREATE INDEX "idx_trip_plan_output_tripPlanId" ON "trip_plan_output"("tripPlanId");
```

## Overview
A sql script with 30 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/index.md)

**Potential test file:** `schema_test.sql`

