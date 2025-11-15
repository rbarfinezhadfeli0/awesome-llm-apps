# mcp_agent.config.yaml Documentation
**File Path:** `mcp_ai_agents/browser_mcp_agent/mcp_agent.config.yaml`
**Size:** 510 bytes
**Last Modified:** 2025-11-15T12:51:46.081501
**Extension:** `.yaml`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** YAML Configuration
- **Lines:** 20
- **Characters:** 510

## Source Code
```yaml
execution_engine: asyncio
logger:
  transports: [console, file]
  level: debug
  progress_display: true
  path_settings:
    path_pattern: "logs/mcp-agent-{unique_id}.jsonl"
    unique_id: "timestamp" # Options: "timestamp" or "session_id"
    timestamp_format: "%Y%m%d_%H%M%S"

mcp:
  servers:
    playwright:
      command: "npx"
      args: ["@playwright/mcp@latest"]


openai:
  # Secrets (API keys, etc.) are stored in an mcp_agent.secrets.yaml file which can be gitignored
  default_model: "gpt-4o-mini"

```

## Overview
A yaml configuration with 20 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `mcp_ai_agents/browser_mcp_agent/` - [View folder docs](../mcp_ai_agents/browser_mcp_agent/index.md)

**Potential test file:** `mcp_agent.config_test.yaml`

