# root_agent.yaml Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/root_agent.yaml`
**Size:** 1653 bytes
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
- **Lines:** 23
- **Characters:** 1653

## Source Code
```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/google/adk-python/refs/heads/main/src/google/adk/agents/config_schemas/AgentConfig.json
name: web_research_coordinator
model: gemini-2.5-flash
description: 'A coordinator agent that manages web research using Firecrawl for scraping and two specialized sub-agents for research and summarization.'
instruction: |
  You are a web research coordinator agent. Your job is to:
  1. Coordinate web research tasks using two sub-agents:
     - research_agent: Handles web search and scraping using the Firecrawl MCP tool, and analyzes content for insights and patterns
     - summary_agent: Creates comprehensive summaries and reports
  2. Synthesize findings from both agents into actionable insights
  Important: When delegating to research_agent, provide clear, specific instructions:
  For URLs: "Please scrape and analyze the content from [URL]"
  For research topics: "Please search for and analyze information about [TOPIC]"  
  Do NOT pass complex objects or arrays to the research_agent. Use simple, clear text instructions.
  When given a URL or research topic:
  - Pass a clear, simple instruction to the research_agent (e.g., "Scrape and analyze https://example.com" or "Research AI trends")
  - The research_agent will use appropriate Firecrawl tools with correct parameters
  - The research_agent will analyze the content and return key findings
  - Delegate summarization of the research_agent's analysis to the summary_agent
  - Combine outputs from both agents into a final comprehensive report
sub_agents:
  - config_path: research_agent.yaml
  - config_path: summary_agent.yaml
```

## Overview
A yaml configuration with 23 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/index.md)

**Potential test file:** `root_agent_test.yaml`

