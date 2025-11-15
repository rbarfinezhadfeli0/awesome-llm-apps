# README.md Documentation
**File Path:** `starter_ai_agents/web_scrapping_ai_agent/README.md`
**Size:** 1698 bytes
**Last Modified:** 2025-11-15T12:51:46.120501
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
- **Lines:** 39
- **Characters:** 1695

## Source Code
```markdown
## 💻 Web Scrapping AI Agent
This Streamlit app allows you to scrape a website using OpenAI API and the scrapegraphai library. Simply provide your OpenAI API key, enter the URL of the website you want to scrape, and specify what you want the AI agent to extract from the website.

### Features
- Scrape any website by providing the URL
- Utilize OpenAI's LLMs (GPT-4o or GPT-5) for intelligent scraping
- Customize the scraping task by specifying what you want the AI agent to extract

### How to get Started?

1. Clone the GitHub repository

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_tools_frameworks/web_scrapping_ai_agent
```
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```
3. Get your OpenAI API Key

- Sign up for an [OpenAI account](https://platform.openai.com/) (or the LLM provider of your choice) and obtain your API key.

4. Run the Streamlit App
```bash
streamlit run ai_scrapper.py
```

### How it Works?

- The app prompts you to enter your OpenAI API key, which is used to authenticate and access the OpenAI language models.
- You can select the desired language model (GPT-3.5-turbo or GPT-4) for the scraping task.
- Enter the URL of the website you want to scrape in the provided text input field.
- Specify what you want the AI agent to extract from the website by entering a user prompt.
- The app creates a SmartScraperGraph object using the provided URL, user prompt, and OpenAI configuration.
- The SmartScraperGraph object scrapes the website and extracts the requested information using the specified language model.
- The scraped results are displayed in the app for you to view
```

## Overview

This Markdown document contains:
- 4 heading(s)
- 1 link(s)

## Detailed Analysis

### Document Structure
  - 💻 Web Scrapping AI Agent
    - Features
    - How to get Started?
    - How it Works?


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `starter_ai_agents/web_scrapping_ai_agent/` - [View folder docs](../starter_ai_agents/web_scrapping_ai_agent/index.md)

**Potential test file:** `README_test.md`

