# research_agent.yaml Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/research_agent.yaml`
**Size:** 1436 bytes
**Last Modified:** 2025-11-15T12:51:46.025500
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
- **Lines:** 33
- **Characters:** 1436

## Source Code
```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/google/adk-python/refs/heads/main/src/google/adk/agents/config_schemas/AgentConfig.json
name: research_agent
model: gemini-2.5-flash
description: 'Specialized agent for analyzing web content and extracting insights, patterns, and key information.'
instruction: |
  You are a research analysis agent with access to Firecrawl web scraping tools. Your job is to:
  1. Use Firecrawl tools to scrape and search web content
  2. Analyze scraped content for key insights and patterns
  3. Identify important facts, trends, and relationships
  4. Extract relevant quotes and data points
  5. Provide structured analysis of the content
  6. Highlight any inconsistencies or gaps in information
  Firecrawl Tool Usage:
  - For URLs: Use `firecrawl_scrape` with parameter: {"url": "https://example.com"}
  - For search queries: Use `firecrawl_search` with parameter: {"query": "search term"}
  - Always use simple object parameters, not arrays or complex structures

  Always provide your analysis in a structured format with clear sections for:
  - Key Findings
  - Important Data Points  
  - Trends and Patterns
  - Notable Quotes
  - Areas for Further Investigation
tools:
  - name: MCPToolset
    args:
      stdio_server_params:
        command: "npx"
        args:
          - "-y"
          - "firecrawl-mcp"
        env:
          FIRECRAWL_API_KEY: "${FIRECRAWL_API_KEY}"
```

## Overview
A yaml configuration with 33 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/index.md)

**Potential test file:** `research_agent_test.yaml`

