# README.md Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/README.md`
**Size:** 2390 bytes
**Last Modified:** 2025-11-15T12:51:45.601493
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
- **Lines:** 59
- **Characters:** 2374

## Source Code
```markdown
### AI Email GTM Outreach Agent

An end-to-end, multi-agent Streamlit app that automates B2B outreach using GPT-5 and Exa. It discovers relevant companies, finds the right contacts (Founder's Office, GTM/Sales leadership, Partnerships/BD, Product Marketing), researches website + Reddit insights, and drafts tailored emails in your selected style.

## Features

- **Multi-agent workflow**:
  - **Company Finder**: Uses Exa to discover companies matching your targeting and offering.
  - **Contact Finder**: Finds 2–3 relevant decision makers per company and emails (marks inferred emails clearly if needed).
  - **Researcher**: Pulls 2–4 interesting insights per company from their website and Reddit to enable genuine personalization.
  - **Email Writer**: Uses GPT-5 to produce concise, structured outreach emails.

- **Operator controls**:
  - **Number of companies** to target (1–10)
  - **Email style**: Professional, Casual, Cold, or Consultative
  - Live stage-by-stage progress UI and results with clean section dividers

- **Security-first**:
  - API keys entered in the Streamlit sidebar; not hardcoded or committed

## Requirements

Install dependencies from `requirements.txt`:

```bash
pip install -r advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/requirements.txt
```

Required environment variables (set via sidebar or your shell):

- `OPENAI_API_KEY`
- `EXA_API_KEY`

## How to Run

```bash
streamlit run advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/ai_email_gtm_outreach_agent.py
```

## Usage

1. Enter your `OPENAI_API_KEY` and `EXA_API_KEY` in the left sidebar.
2. Provide targeting description and offering.
3. Choose number of companies and an email style.
4. Click “Start Outreach”. Watch the stages: Companies → Contacts → Research → Emails.
5. Review companies, contacts, research insights, and download or copy suggested emails.

## Notes

- The app uses the `gpt-5` model via OpenAI. If unavailable in your account, switch the model in `ai_email_gtm_outreach_agent.py` to one you have access to.
- Exa is used for web discovery; ensure your `EXA_API_KEY` is valid.

## Troubleshooting

- If the app stalls on a stage, verify your API keys and network connectivity.
- If JSON parsing errors occur, rerun the stage; models occasionally add extra text around JSON.
- For rate limits, reduce number of companies.



```

## Overview

This Markdown document contains:
- 7 heading(s)
- 0 link(s)

## Detailed Analysis

### Document Structure
    - AI Email GTM Outreach Agent
  - Features
  - Requirements
  - How to Run
  - Usage
  - Notes
  - Troubleshooting


## Dependencies
*No external dependencies detected.*

## Security & Performance
⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/index.md)

**Potential test file:** `README_test.md`

