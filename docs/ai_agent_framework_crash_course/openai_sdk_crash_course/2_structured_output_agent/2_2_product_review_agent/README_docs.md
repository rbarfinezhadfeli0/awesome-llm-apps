# README.md Documentation
**File Path:** `ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_2_product_review_agent/README.md`
**Size:** 1835 bytes
**Last Modified:** 2025-11-15T12:51:46.042500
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
- **Lines:** 60
- **Characters:** 1820

## Source Code
```markdown
# Product Review Agent

A complex structured output agent demonstrating advanced Pydantic schemas for product review analysis.

## 🎯 What This Demonstrates

- **Complex Schemas**: Multi-field Pydantic models with various data types
- **List Fields**: Arrays of strings for pros/cons analysis
- **Boolean Logic**: Recommendation decisions based on review content
- **Sentiment Analysis**: Automated sentiment classification

## 🚀 Quick Start

1. **Install OpenAI Agents SDK**:
   ```bash
   pip install openai-agents
   ```

2. **Set up environment**:
   ```bash
   cp ../env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Run the agent**:
   ```python
   from agents import Runner
   from agent import root_agent
   
   review_text = "This laptop is amazing! Great performance, long battery life, but a bit heavy."
   result = Runner.run_sync(root_agent, f"Analyze this review: {review_text}")
   print(result.final_output)  # Returns ProductReview object
   ```

## 💡 Key Concepts

- **Rating Validation**: Integer constraints (1-5 stars)
- **Sentiment Enum**: Automatic positive/negative/neutral classification
- **List Processing**: Extracting multiple pros and cons
- **Optional Fields**: Handling missing reviewer information

## 🧪 Example Output

```python
{
    "product_name": "Gaming Laptop XYZ",
    "rating": 4,
    "summary": "Great performance but heavy design",
    "sentiment": "positive",
    "pros": ["Great performance", "Long battery life", "Good display"],
    "cons": ["Heavy weight", "Expensive price"],
    "recommend": true,
    "reviewer_name": "TechEnthusiast123"
}
```

## 🔗 Next Steps

- [Support Ticket Agent](../2_1_support_ticket_agent/README.md) - Basic structured output
- [Tutorial 3: Tool Using Agent](../../3_tool_using_agent/README.md) - Adding tools to agents

```

## Overview

This Markdown document contains:
- 6 heading(s)
- 2 link(s)

## Detailed Analysis

### Document Structure
- Product Review Agent
  - 🎯 What This Demonstrates
  - 🚀 Quick Start
  - 💡 Key Concepts
  - 🧪 Example Output
  - 🔗 Next Steps


## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_2_product_review_agent/` - [View folder docs](../ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_2_product_review_agent/index.md)

**Potential test file:** `README_test.md`

