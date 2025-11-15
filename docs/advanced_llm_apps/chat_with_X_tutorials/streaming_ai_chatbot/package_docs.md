# package.json Documentation
**File Path:** `advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/package.json`
**Size:** 705 bytes
**Last Modified:** 2025-11-15T12:51:45.877497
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
- **Lines:** 29
- **Characters:** 705

## Source Code
```json
{
  "name": "streaming-ai-chatbot",
  "description": "Minimal streaming AI chatbot demonstrating real-time responses and state management",
  "scripts": {
    "dev": "motia dev --verbose",
    "dev:debug": "motia dev --debug",
    "generate-types": "motia generate-types",
    "build": "motia build",
    "clean": "rm -rf dist node_modules python_modules .motia .mermaid"
  },
  "keywords": [
    "motia",
    "streaming",
    "ai",
    "chatbot",
    "openai"
  ],
  "dependencies": {
    "motia": "0.2.2",
    "openai": "^4.102.0",
    "zod": "^3.25.20"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "@types/react": "^19.0.12",
    "ts-node": "^10.9.2",
    "typescript": "^5.8.2"
  }
}

```

## Overview
A json configuration with 29 lines.

## Detailed Analysis

### JSON Structure
Top-level keys: `name`, `description`, `scripts`, `keywords`, `dependencies`, `devDependencies`


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/` - [View folder docs](../advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/index.md)

**Potential test file:** `package_test.json`

