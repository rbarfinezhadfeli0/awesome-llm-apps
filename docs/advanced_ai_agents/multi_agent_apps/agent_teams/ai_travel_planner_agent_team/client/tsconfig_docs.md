# tsconfig.json Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/tsconfig.json`
**Size:** 598 bytes
**Last Modified:** 2025-11-15T12:51:45.594493
**Extension:** `.json`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** JSON Configuration
- **Lines:** 27
- **Characters:** 598

## Source Code
```json
{
  "compilerOptions": {
    "target": "ES2017",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}

```

## Overview
A json configuration with 27 lines.

## Detailed Analysis

### JSON Structure
Top-level keys: `compilerOptions`, `include`, `exclude`


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/index.md)

**Potential test file:** `tsconfig_test.json`

