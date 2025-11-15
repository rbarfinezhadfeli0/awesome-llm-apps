# route.ts Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/app/api/plans/[id]/retry/route.ts`
**Size:** 3922 bytes
**Last Modified:** 2025-11-15T12:51:45.572493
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
- **Lines:** 140
- **Characters:** 3922

## Source Code
```typescript
import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/prisma';

export async function POST(
  request: NextRequest,
  { params }: { params: { id: string } }
) {
  try {
    const { id } = params;

    // First check if the plan exists
    const tripPlan = await prisma.tripPlan.findUnique({
      where: { id },
      include: {
        status: true,
        output: true,
      },
    });

    if (!tripPlan) {
      return NextResponse.json(
        {
          success: false,
          message: 'Trip plan not found'
        },
        { status: 404 }
      );
    }

    // Update the status to pending/processing
    await prisma.tripPlanStatus.upsert({
      where: { tripPlanId: id },
      update: {
        status: 'processing',
        currentStep: 'Restarting trip plan generation...',
      },
      create: {
        tripPlanId: id,
        status: 'processing',
        currentStep: 'Restarting trip plan generation...',
      },
    });

    // Prepare the request body for the backend API
    const requestBody = {
      trip_plan_id: id,
      travel_plan: {
        name: tripPlan.name,
        destination: tripPlan.destination,
        starting_location: tripPlan.startingLocation,
        travel_dates: {
          start: tripPlan.travelDatesStart,
          end: tripPlan.travelDatesEnd || ""
        },
        date_input_type: tripPlan.dateInputType,
        duration: tripPlan.duration,
        traveling_with: tripPlan.travelingWith,
        adults: tripPlan.adults,
        children: tripPlan.children,
        age_groups: tripPlan.ageGroups,
        budget: tripPlan.budget,
        budget_currency: tripPlan.budgetCurrency,
        travel_style: tripPlan.travelStyle,
        budget_flexible: tripPlan.budgetFlexible,
        vibes: tripPlan.vibes,
        priorities: tripPlan.priorities,
        interests: tripPlan.interests || "",
        rooms: tripPlan.rooms,
        pace: tripPlan.pace,
        been_there_before: tripPlan.beenThereBefore || "",
        loved_places: tripPlan.lovedPlaces || "",
        additional_info: tripPlan.additionalInfo || ""
      }
    };

    // Call backend API to trigger trip planning again
    const backendResponse = await fetch(`${process.env.BACKEND_API_URL}/api/plan/trigger`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(requestBody)
    });

    if (!backendResponse.ok) {
      // If backend call fails, update status back to failed
      await prisma.tripPlanStatus.update({
        where: { tripPlanId: id },
        data: {
          status: 'failed',
          currentStep: 'Failed to restart trip plan generation',
        },
      });

      console.error('Backend API error:', await backendResponse.text());
      return NextResponse.json(
        {
          success: false,
          message: 'Failed to retry trip planning'
        },
        { status: 500 }
      );
    }

    const responseData = await backendResponse.json();
    console.log('Backend retry response:', JSON.stringify(responseData, null, 2));

    return NextResponse.json(
      {
        success: true,
        message: 'Trip planning retry triggered successfully',
        response: responseData
      },
      { status: 200 }
    );
  } catch (error) {
    console.error('Error processing trip retry:', error);

    // Ensure we update the status to failed if there's an error
    try {
      await prisma.tripPlanStatus.update({
        where: { tripPlanId: params.id },
        data: {
          status: 'failed',
          currentStep: 'Error occurred while retrying',
        },
      });
    } catch (statusError) {
      console.error('Failed to update status after error:', statusError);
    }

    return NextResponse.json(
      {
        success: false,
        message: 'Failed to retry trip plan'
      },
      { status: 500 }
    );
  }
}
```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 1 function(s)
- 0 arrow function(s)
- 2 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `next/server`
- `@/lib/prisma`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/app/api/plans/[id]/retry/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/app/api/plans/[id]/retry/index.md)

**Potential test file:** `route_test.ts`

