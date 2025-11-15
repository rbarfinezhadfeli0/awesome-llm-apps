# header.tsx Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/components/header.tsx`
**Size:** 2663 bytes
**Last Modified:** 2025-11-15T12:51:45.580493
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
- **Lines:** 79
- **Characters:** 2663

## Source Code
```tsx
"use client";

import { Button } from "@/components/ui/button";
import Link from "next/link";
import { authClient } from "@/lib/auth-client";
import { useRouter } from "next/navigation";
import { toast } from "sonner";
import { Luggage } from "lucide-react";

export default function Header() {
  const router = useRouter();
  const { data: session, isPending } = authClient.useSession();

  async function handleLogout() {
    try {
      await authClient.signOut();
      toast.success("Logged out successfully");
      router.push("/");
    } catch (error) {
      toast.error("Failed to log out");
      console.error("Logout error:", error);
    }
  }

  return (
    <header className="bg-card shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center py-6">
          <div className="flex items-center gap-8">
            <Link href="/" className="hover:opacity-80 transition-opacity">
              <h1 className="text-2xl font-bold text-accent">TripCraft AI</h1>
            </Link>

            <nav className="flex items-center gap-6">
              <Link
                href="/plans"
                className="flex items-center gap-2 text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
              >
                <Luggage className="w-4 h-4" />
                My Plans
              </Link>
            </nav>
          </div>

          <div className="flex items-center gap-4">
            {isPending ? (
              <div className="text-sm text-muted-foreground">Loading...</div>
            ) : session?.user ? (
              <div className="flex items-center gap-4">
                <div className="text-sm">
                  <span className="text-muted-foreground">Welcome, </span>
                  <span className="font-medium">
                    {session.user.name || session.user.email}
                  </span>
                </div>
                <Button variant="outline" size="sm" onClick={handleLogout}>
                  Logout
                </Button>
              </div>
            ) : (
              <div className="flex items-center gap-3">
                <Link href="/auth">
                  <Button variant="outline" size="sm">
                    Sign In
                  </Button>
                </Link>
                <Link href="/plan">
                  <Button className="bg-primary hover:bg-primary/90">
                    Get Started
                  </Button>
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  );
}

```

## Overview

This JavaScript/TypeScript file contains:
- 0 class(es)
- 2 function(s)
- 0 arrow function(s)
- 6 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `@/components/ui/button`
- `next/link`
- `@/lib/auth-client`
- `next/navigation`
- `sonner`
- `lucide-react`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/components/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/components/index.md)

**Potential test file:** `header_test.tsx`

