# README.md Documentation
**File Path:** `mcp_ai_agents/github_mcp_agent/README.md`
**Size:** 2255 bytes
**Last Modified:** 2025-11-15T12:51:46.082501
**Extension:** `.md`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Markdown Documentation
- **Lines:** 78
- **Characters:** 2250

## Source Code
```markdown
# 🐙 GitHub MCP Agent

A Streamlit application that allows you to explore and analyze GitHub repositories using natural language queries through the Model Context Protocol (MCP).

**✨ Now using the official [GitHub MCP Server](https://github.com/github/github-mcp-server) from GitHub!**

## Features

- **Natural Language Interface**: Ask questions about repositories in plain English
- **Comprehensive Analysis**: Explore issues, pull requests, repository activity, and code statistics
- **Interactive UI**: User-friendly interface with example queries and custom input
- **MCP Integration**: Leverages the Model Context Protocol to interact with GitHub's API
- **Real-time Results**: Get immediate insights on repository activity and health

## Setup

### Requirements

- Python 3.8+
- Docker (for official GitHub MCP server)
  - Download and install from [docker.com](https://www.docker.com/get-started)
  - Make sure Docker is running before starting the app
- OpenAI API Key
- GitHub Personal Access Token

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd mcp-github-agent
   ```

2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Verify Docker is installed and running:
   ```bash
   docker --version
   docker ps
   ```

4. Get your API keys:
   - **OpenAI API Key**: Get from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
   - **GitHub Token**: Create at [github.com/settings/tokens](https://github.com/settings/tokens) with `repo` scope

### Running the App

1. Start the Streamlit app:
   ```bash
   streamlit run github_agent.py
   ```

2. In the app interface:
   - Enter your OpenAI API key
   - Enter your GitHub token
   - Specify a repository to analyze
   - Select a query type or write your own
   - Click "Run Query"

### Example Queries

#### Issues
- "Show me issues by label"
- "What issues are being actively discussed?"
- "Find issues labeled as bugs"

#### Pull Requests
- "What PRs need review?"
- "Show me recent merged PRs"
- "Find PRs with conflicts"

#### Repository
- "Show repository health metrics"
- "Show repository activity patterns"
- "Analyze code quality trends"

```

## Overview

This Markdown document contains:
- 10 heading(s)
- 4 link(s)

## Detailed Analysis

### Document Structure
- 🐙 GitHub MCP Agent
  - Features
  - Setup
    - Requirements
    - Installation
    - Running the App
    - Example Queries
      - Issues
      - Pull Requests
      - Repository


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `mcp_ai_agents/github_mcp_agent/` - [View folder docs](../mcp_ai_agents/github_mcp_agent/index.md)

**Potential test file:** `README_test.md`

