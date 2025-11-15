# agent.py - Keywords

**File:** `ai_agent_framework_crash_course/openai_sdk_crash_course/10_tracing_observability/10_2_custom_tracing/agent.py`

**Total Keywords:** 292


## A

### `Agent`
- **Occurrences:** 8
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `Agents`
- **Occurrences:** 3
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `All`
- **Occurrences:** 1
- **Context:** `print("All three agent runs are grouped in a single trace!")`
- **See:** [agent.py docs](./agent_docs.md)

### `Analysis`
- **Occurrences:** 4
- **Context:** `name="Analysis Agent",`
- **See:** [agent.py docs](./agent_docs.md)

### `Analyze`
- **Occurrences:** 2
- **Context:** `instructions="You analyze information and provide insights."`
- **See:** [agent.py docs](./agent_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `"""Shows how to add custom spans for monitoring business logic"""`
- **See:** [agent.py docs](./agent_docs.md)

### `add_event`
- **Occurrences:** 13
- **Context:** `prep_span.add_event("Data loaded", {"records": 100})`
- **See:** [agent.py docs](./agent_docs.md)

### `additional`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `agent`
- **Occurrences:** 8
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `agents`
- **Occurrences:** 3
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `ai_span`
- **Occurrences:** 2
- **Context:** `with custom_span("AI Processing") as ai_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `print("All three agent runs are grouped in a single trace!")`
- **See:** [agent.py docs](./agent_docs.md)

### `amount`
- **Occurrences:** 1
- **Context:** `payment_span.add_event("Payment authorized", {"amount": 99.99})`
- **See:** [agent.py docs](./agent_docs.md)

### `analysis`
- **Occurrences:** 4
- **Context:** `name="Analysis Agent",`
- **See:** [agent.py docs](./agent_docs.md)

### `analysis_agent`
- **Occurrences:** 4
- **Context:** `analysis_agent = Agent(`
- **See:** [agent.py docs](./agent_docs.md)

### `analysis_result`
- **Occurrences:** 4
- **Context:** `analysis_result = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `analyze`
- **Occurrences:** 2
- **Context:** `instructions="You analyze information and provide insights."`
- **See:** [agent.py docs](./agent_docs.md)

### `are`
- **Occurrences:** 4
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `artificial`
- **Occurrences:** 1
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)

### `assistant`
- **Occurrences:** 1
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `async`
- **Occurrences:** 5
- **Context:** `async def multi_step_workflow_trace():`
- **See:** [agent.py docs](./agent_docs.md)

### `asyncio`
- **Occurrences:** 6
- **Context:** `import asyncio`
- **See:** [agent.py docs](./agent_docs.md)

### `authorized`
- **Occurrences:** 1
- **Context:** `payment_span.add_event("Payment authorized", {"amount": 99.99})`
- **See:** [agent.py docs](./agent_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `inventory_span.add_event("Stock verified", {"available": True})`
- **See:** [agent.py docs](./agent_docs.md)

### `await`
- **Occurrences:** 15
- **Context:** `research_result = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)


## B

### `Based`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `based`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `benefits`
- **Occurrences:** 2
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)

### `breakdown`
- **Occurrences:** 1
- **Context:** `print("Hierarchical spans show detailed operation breakdown!")`
- **See:** [agent.py docs](./agent_docs.md)

### `brief`
- **Occurrences:** 1
- **Context:** `f"Create a brief executive summary of these findings: {analysis_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)

### `business`
- **Occurrences:** 2
- **Context:** `# Example 2: Custom spans for business logic`
- **See:** [agent.py docs](./agent_docs.md)


## C

### `Check`
- **Occurrences:** 4
- **Context:** `post_span.add_event("Quality check passed", {"score": 0.95})`
- **See:** [agent.py docs](./agent_docs.md)

### `Completing`
- **Occurrences:** 1
- **Context:** `print("Completing order...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Completion`
- **Occurrences:** 1
- **Context:** `with custom_span("Order Completion") as completion_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `Context`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `Conversation`
- **Occurrences:** 4
- **Context:** `# First interaction in conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `Create`
- **Occurrences:** 4
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `Custom`
- **Occurrences:** 13
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `Customer`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `category`
- **Occurrences:** 1
- **Context:** `trace1.add_event("Initial inquiry processed", {"category": "password_reset"})`
- **See:** [agent.py docs](./agent_docs.md)

### `characters`
- **Occurrences:** 3
- **Context:** `print(f"Research complete: {len(research_result.final_output)} characters")`
- **See:** [agent.py docs](./agent_docs.md)

### `check`
- **Occurrences:** 4
- **Context:** `post_span.add_event("Quality check passed", {"score": 0.95})`
- **See:** [agent.py docs](./agent_docs.md)

### `commerce`
- **Occurrences:** 2
- **Context:** `with trace("E-commerce Order Processing") as order_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `complementary`
- **Occurrences:** 1
- **Context:** `"What are good complementary products for a wireless headset purchase?"`
- **See:** [agent.py docs](./agent_docs.md)

### `complete`
- **Occurrences:** 5
- **Context:** `print(f"Research complete: {len(research_result.final_output)} characters")`
- **See:** [agent.py docs](./agent_docs.md)

### `completed`
- **Occurrences:** 1
- **Context:** `trace2.add_event("Follow-up completed", {"recommendations_provided": True})`
- **See:** [agent.py docs](./agent_docs.md)

### `completing`
- **Occurrences:** 1
- **Context:** `print("Completing order...")`
- **See:** [agent.py docs](./agent_docs.md)

### `completion`
- **Occurrences:** 1
- **Context:** `with custom_span("Order Completion") as completion_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `completion_span`
- **Occurrences:** 3
- **Context:** `with custom_span("Order Completion") as completion_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `complex`
- **Occurrences:** 1
- **Context:** `"""Demonstrates nested spans for complex workflows"""`
- **See:** [agent.py docs](./agent_docs.md)

### `concise`
- **Occurrences:** 1
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `confidence`
- **Occurrences:** 1
- **Context:** `"confidence": 0.89`
- **See:** [agent.py docs](./agent_docs.md)

### `confirmation`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Email sent", {"type": "confirmation"})`
- **See:** [agent.py docs](./agent_docs.md)

### `context`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `conv_12345`
- **Occurrences:** 1
- **Context:** `conversation_id = "conv_12345"`
- **See:** [agent.py docs](./agent_docs.md)

### `conversation`
- **Occurrences:** 4
- **Context:** `# First interaction in conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `conversation_id`
- **Occurrences:** 4
- **Context:** `conversation_id = "conv_12345"`
- **See:** [agent.py docs](./agent_docs.md)

### `count`
- **Occurrences:** 1
- **Context:** `"count": 3,`
- **See:** [agent.py docs](./agent_docs.md)

### `create`
- **Occurrences:** 4
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `created`
- **Occurrences:** 1
- **Context:** `print(f"Workflow trace created: {workflow_trace.trace_id}")`
- **See:** [agent.py docs](./agent_docs.md)

### `cust_789`
- **Occurrences:** 2
- **Context:** `metadata={"customer_id": "cust_789", "priority": "high"}`
- **See:** [agent.py docs](./agent_docs.md)

### `custom`
- **Occurrences:** 13
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `custom_span`
- **Occurrences:** 9
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `custom_spans_demo`
- **Occurrences:** 2
- **Context:** `async def custom_spans_demo():`
- **See:** [agent.py docs](./agent_docs.md)

### `customer`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `customer_id`
- **Occurrences:** 2
- **Context:** `metadata={"customer_id": "cust_789", "priority": "high"}`
- **See:** [agent.py docs](./agent_docs.md)


## D

### `Data`
- **Occurrences:** 7
- **Context:** `# Custom span for data preparation`
- **See:** [agent.py docs](./agent_docs.md)

### `Demo`
- **Occurrences:** 1
- **Context:** `print("\n=== Custom Spans Demo ===")`
- **See:** [agent.py docs](./agent_docs.md)

### `Demonstrates`
- **Occurrences:** 2
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)

### `Document`
- **Occurrences:** 2
- **Context:** `with trace("Document Processing Workflow") as doc_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `dashboard`
- **Occurrences:** 2
- **Context:** `print("Metadata helps organize and filter traces in dashboard!")`
- **See:** [agent.py docs](./agent_docs.md)

### `data`
- **Occurrences:** 7
- **Context:** `# Custom span for data preparation`
- **See:** [agent.py docs](./agent_docs.md)

### `def`
- **Occurrences:** 5
- **Context:** `async def multi_step_workflow_trace():`
- **See:** [agent.py docs](./agent_docs.md)

### `demo`
- **Occurrences:** 1
- **Context:** `print("\n=== Custom Spans Demo ===")`
- **See:** [agent.py docs](./agent_docs.md)

### `demonstrates`
- **Occurrences:** 2
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)

### `demonstrations`
- **Occurrences:** 1
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `detailed`
- **Occurrences:** 2
- **Context:** `print("Custom spans provide detailed workflow visibility!")`
- **See:** [agent.py docs](./agent_docs.md)

### `doc_trace`
- **Occurrences:** 2
- **Context:** `with trace("Document Processing Workflow") as doc_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `document`
- **Occurrences:** 2
- **Context:** `with trace("Document Processing Workflow") as doc_trace:`
- **See:** [agent.py docs](./agent_docs.md)


## E

### `Email`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Email sent", {"type": "confirmation"})`
- **See:** [agent.py docs](./agent_docs.md)

### `Example`
- **Occurrences:** 4
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `email`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Email sent", {"type": "confirmation"})`
- **See:** [agent.py docs](./agent_docs.md)

### `errors`
- **Occurrences:** 1
- **Context:** `prep_span.add_event("Data validated", {"errors": 0})`
- **See:** [agent.py docs](./agent_docs.md)

### `example`
- **Occurrences:** 4
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `execution`
- **Occurrences:** 1
- **Context:** `# Main execution`
- **See:** [agent.py docs](./agent_docs.md)

### `executive`
- **Occurrences:** 1
- **Context:** `f"Create a brief executive summary of these findings: {analysis_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)


## F

### `First`
- **Occurrences:** 1
- **Context:** `# First interaction in conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `Follow`
- **Occurrences:** 3
- **Context:** `# Follow-up interaction in same conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `factual`
- **Occurrences:** 1
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `filter`
- **Occurrences:** 1
- **Context:** `print("Metadata helps organize and filter traces in dashboard!")`
- **See:** [agent.py docs](./agent_docs.md)

### `final_output`
- **Occurrences:** 7
- **Context:** `print(f"Research complete: {len(research_result.final_output)} characters")`
- **See:** [agent.py docs](./agent_docs.md)

### `findings`
- **Occurrences:** 1
- **Context:** `f"Create a brief executive summary of these findings: {analysis_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)

### `first`
- **Occurrences:** 1
- **Context:** `# First interaction in conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `follow`
- **Occurrences:** 3
- **Context:** `# Follow-up interaction in same conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `post_span.add_event("Results formatted", {"format": "text"})`
- **See:** [agent.py docs](./agent_docs.md)

### `formatted`
- **Occurrences:** 1
- **Context:** `post_span.add_event("Results formatted", {"format": "text"})`
- **See:** [agent.py docs](./agent_docs.md)


## G

### `Generating`
- **Occurrences:** 1
- **Context:** `print("Generating recommendations...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Generation`
- **Occurrences:** 1
- **Context:** `with custom_span("AI Recommendation Generation") as rec_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `Grouped`
- **Occurrences:** 2
- **Context:** `print("All three agent runs are grouped in a single trace!")`
- **See:** [agent.py docs](./agent_docs.md)

### `Grouping`
- **Occurrences:** 4
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)

### `generated`
- **Occurrences:** 1
- **Context:** `rec_span.add_event("Recommendations generated", {`
- **See:** [agent.py docs](./agent_docs.md)

### `generating`
- **Occurrences:** 1
- **Context:** `print("Generating recommendations...")`
- **See:** [agent.py docs](./agent_docs.md)

### `generation`
- **Occurrences:** 1
- **Context:** `with custom_span("AI Recommendation Generation") as rec_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `good`
- **Occurrences:** 1
- **Context:** `"What are good complementary products for a wireless headset purchase?"`
- **See:** [agent.py docs](./agent_docs.md)

### `gpt`
- **Occurrences:** 1
- **Context:** `"model_used": "gpt-4o"`
- **See:** [agent.py docs](./agent_docs.md)

### `group`
- **Occurrences:** 1
- **Context:** `# Create multiple traces with shared group ID`
- **See:** [agent.py docs](./agent_docs.md)

### `group_id`
- **Occurrences:** 2
- **Context:** `group_id=conversation_id,`
- **See:** [agent.py docs](./agent_docs.md)

### `grouped`
- **Occurrences:** 2
- **Context:** `print("All three agent runs are grouped in a single trace!")`
- **See:** [agent.py docs](./agent_docs.md)

### `grouping`
- **Occurrences:** 4
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)

### `groups`
- **Occurrences:** 1
- **Context:** `# Create custom trace that groups multiple operations`
- **See:** [agent.py docs](./agent_docs.md)


## H

### `Hierarchical`
- **Occurrences:** 3
- **Context:** `# Example 3: Hierarchical spans`
- **See:** [agent.py docs](./agent_docs.md)

### `How`
- **Occurrences:** 3
- **Context:** `"""Shows how to add custom spans for monitoring business logic"""`
- **See:** [agent.py docs](./agent_docs.md)

### `headset`
- **Occurrences:** 1
- **Context:** `"What are good complementary products for a wireless headset purchase?"`
- **See:** [agent.py docs](./agent_docs.md)

### `healthcare`
- **Occurrences:** 1
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)

### `helps`
- **Occurrences:** 1
- **Context:** `print("Metadata helps organize and filter traces in dashboard!")`
- **See:** [agent.py docs](./agent_docs.md)

### `hierarchical`
- **Occurrences:** 3
- **Context:** `# Example 3: Hierarchical spans`
- **See:** [agent.py docs](./agent_docs.md)

### `hierarchical_spans`
- **Occurrences:** 2
- **Context:** `async def hierarchical_spans():`
- **See:** [agent.py docs](./agent_docs.md)

### `high`
- **Occurrences:** 1
- **Context:** `metadata={"customer_id": "cust_789", "priority": "high"}`
- **See:** [agent.py docs](./agent_docs.md)

### `how`
- **Occurrences:** 3
- **Context:** `"""Shows how to add custom spans for monitoring business logic"""`
- **See:** [agent.py docs](./agent_docs.md)


## I

### `Initial`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `Inquiry`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `Inventory`
- **Occurrences:** 2
- **Context:** `# Nested span for inventory check`
- **See:** [agent.py docs](./agent_docs.md)

### `identify`
- **Occurrences:** 1
- **Context:** `f"Analyze this research and identify the top 3 benefits: {research_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)

### `importance`
- **Occurrences:** 1
- **Context:** `"Summarize the importance of data quality in AI systems."`
- **See:** [agent.py docs](./agent_docs.md)

### `information`
- **Occurrences:** 2
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `initial`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `inquiry`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `insights`
- **Occurrences:** 1
- **Context:** `instructions="You analyze information and provide insights."`
- **See:** [agent.py docs](./agent_docs.md)

### `instructions`
- **Occurrences:** 2
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `intelligence`
- **Occurrences:** 1
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)

### `interaction`
- **Occurrences:** 3
- **Context:** `# First interaction in conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `inventory`
- **Occurrences:** 2
- **Context:** `# Nested span for inventory check`
- **See:** [agent.py docs](./agent_docs.md)

### `inventory_span`
- **Occurrences:** 2
- **Context:** `with custom_span("Inventory Check") as inventory_span:`
- **See:** [agent.py docs](./agent_docs.md)


## K

### `key`
- **Occurrences:** 1
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)


## L

### `len`
- **Occurrences:** 4
- **Context:** `print(f"Research complete: {len(research_result.final_output)} characters")`
- **See:** [agent.py docs](./agent_docs.md)

### `loaded`
- **Occurrences:** 1
- **Context:** `prep_span.add_event("Data loaded", {"records": 100})`
- **See:** [agent.py docs](./agent_docs.md)

### `logic`
- **Occurrences:** 2
- **Context:** `# Example 2: Custom spans for business logic`
- **See:** [agent.py docs](./agent_docs.md)


## M

### `Main`
- **Occurrences:** 3
- **Context:** `# Main execution`
- **See:** [agent.py docs](./agent_docs.md)

### `Metadata`
- **Occurrences:** 6
- **Context:** `# Example 4: Trace metadata and grouping`
- **See:** [agent.py docs](./agent_docs.md)

### `Multi`
- **Occurrences:** 2
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `main`
- **Occurrences:** 3
- **Context:** `# Main execution`
- **See:** [agent.py docs](./agent_docs.md)

### `measures`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `metadata`
- **Occurrences:** 6
- **Context:** `# Example 4: Trace metadata and grouping`
- **See:** [agent.py docs](./agent_docs.md)

### `model_used`
- **Occurrences:** 1
- **Context:** `"model_used": "gpt-4o"`
- **See:** [agent.py docs](./agent_docs.md)

### `monitoring`
- **Occurrences:** 1
- **Context:** `"""Shows how to add custom spans for monitoring business logic"""`
- **See:** [agent.py docs](./agent_docs.md)

### `multi`
- **Occurrences:** 2
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `multi_step_workflow_trace`
- **Occurrences:** 2
- **Context:** `async def multi_step_workflow_trace():`
- **See:** [agent.py docs](./agent_docs.md)

### `multiple`
- **Occurrences:** 3
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)


## N

### `Nested`
- **Occurrences:** 3
- **Context:** `"""Demonstrates nested spans for complex workflows"""`
- **See:** [agent.py docs](./agent_docs.md)

### `name`
- **Occurrences:** 2
- **Context:** `name="Research Agent",`
- **See:** [agent.py docs](./agent_docs.md)

### `nested`
- **Occurrences:** 3
- **Context:** `"""Demonstrates nested spans for complex workflows"""`
- **See:** [agent.py docs](./agent_docs.md)


## O

### `ORD`
- **Occurrences:** 1
- **Context:** `validation_span.add_event("Order validated", {"order_id": "ORD-12345"})`
- **See:** [agent.py docs](./agent_docs.md)

### `OpenAI`
- **Occurrences:** 2
- **Context:** `print("🎨 OpenAI Agents SDK - Custom Tracing")`
- **See:** [agent.py docs](./agent_docs.md)

### `Order`
- **Occurrences:** 7
- **Context:** `with trace("E-commerce Order Processing") as order_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `openai`
- **Occurrences:** 2
- **Context:** `print("🎨 OpenAI Agents SDK - Custom Tracing")`
- **See:** [agent.py docs](./agent_docs.md)

### `operation`
- **Occurrences:** 1
- **Context:** `print("Hierarchical spans show detailed operation breakdown!")`
- **See:** [agent.py docs](./agent_docs.md)

### `operations`
- **Occurrences:** 1
- **Context:** `# Create custom trace that groups multiple operations`
- **See:** [agent.py docs](./agent_docs.md)

### `ord`
- **Occurrences:** 1
- **Context:** `validation_span.add_event("Order validated", {"order_id": "ORD-12345"})`
- **See:** [agent.py docs](./agent_docs.md)

### `order`
- **Occurrences:** 7
- **Context:** `with trace("E-commerce Order Processing") as order_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `order_id`
- **Occurrences:** 1
- **Context:** `validation_span.add_event("Order validated", {"order_id": "ORD-12345"})`
- **See:** [agent.py docs](./agent_docs.md)

### `order_trace`
- **Occurrences:** 2
- **Context:** `with trace("E-commerce Order Processing") as order_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `organize`
- **Occurrences:** 1
- **Context:** `print("Metadata helps organize and filter traces in dashboard!")`
- **See:** [agent.py docs](./agent_docs.md)

### `output_length`
- **Occurrences:** 1
- **Context:** `"output_length": len(result.final_output),`
- **See:** [agent.py docs](./agent_docs.md)


## P

### `Payment`
- **Occurrences:** 3
- **Context:** `# Nested span for payment validation`
- **See:** [agent.py docs](./agent_docs.md)

### `Post`
- **Occurrences:** 3
- **Context:** `# Custom span for post-processing`
- **See:** [agent.py docs](./agent_docs.md)

### `Preparation`
- **Occurrences:** 2
- **Context:** `# Custom span for data preparation`
- **See:** [agent.py docs](./agent_docs.md)

### `Preparing`
- **Occurrences:** 1
- **Context:** `print("Preparing data...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Processing`
- **Occurrences:** 11
- **Context:** `with trace("Document Processing Workflow") as doc_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `Provide`
- **Occurrences:** 3
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `passed`
- **Occurrences:** 1
- **Context:** `post_span.add_event("Quality check passed", {"score": 0.95})`
- **See:** [agent.py docs](./agent_docs.md)

### `password`
- **Occurrences:** 2
- **Context:** `"How do I reset my password?"`
- **See:** [agent.py docs](./agent_docs.md)

### `password_reset`
- **Occurrences:** 1
- **Context:** `trace1.add_event("Initial inquiry processed", {"category": "password_reset"})`
- **See:** [agent.py docs](./agent_docs.md)

### `payment`
- **Occurrences:** 3
- **Context:** `# Nested span for payment validation`
- **See:** [agent.py docs](./agent_docs.md)

### `payment_span`
- **Occurrences:** 2
- **Context:** `with custom_span("Payment Validation") as payment_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `phase`
- **Occurrences:** 1
- **Context:** `print("Starting research phase...")`
- **See:** [agent.py docs](./agent_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `# Custom span for post-processing`
- **See:** [agent.py docs](./agent_docs.md)

### `post_span`
- **Occurrences:** 3
- **Context:** `with custom_span("Post Processing") as post_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `prep_span`
- **Occurrences:** 3
- **Context:** `with custom_span("Data Preparation") as prep_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `preparation`
- **Occurrences:** 2
- **Context:** `# Custom span for data preparation`
- **See:** [agent.py docs](./agent_docs.md)

### `preparing`
- **Occurrences:** 1
- **Context:** `print("Preparing data...")`
- **See:** [agent.py docs](./agent_docs.md)

### `print`
- **Occurrences:** 27
- **Context:** `print("=== Multi-Step Workflow Trace ===")`
- **See:** [agent.py docs](./agent_docs.md)

### `priority`
- **Occurrences:** 1
- **Context:** `metadata={"customer_id": "cust_789", "priority": "high"}`
- **See:** [agent.py docs](./agent_docs.md)

### `processed`
- **Occurrences:** 1
- **Context:** `trace1.add_event("Initial inquiry processed", {"category": "password_reset"})`
- **See:** [agent.py docs](./agent_docs.md)

### `processing`
- **Occurrences:** 11
- **Context:** `with trace("Document Processing Workflow") as doc_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `products`
- **Occurrences:** 1
- **Context:** `"What are good complementary products for a wireless headset purchase?"`
- **See:** [agent.py docs](./agent_docs.md)

### `provide`
- **Occurrences:** 3
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `purchase`
- **Occurrences:** 1
- **Context:** `"What are good complementary products for a wireless headset purchase?"`
- **See:** [agent.py docs](./agent_docs.md)


## Q

### `Quality`
- **Occurrences:** 2
- **Context:** `"Summarize the importance of data quality in AI systems."`
- **See:** [agent.py docs](./agent_docs.md)

### `quality`
- **Occurrences:** 2
- **Context:** `"Summarize the importance of data quality in AI systems."`
- **See:** [agent.py docs](./agent_docs.md)


## R

### `Recommendation`
- **Occurrences:** 1
- **Context:** `with custom_span("AI Recommendation Generation") as rec_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `Recommendations`
- **Occurrences:** 2
- **Context:** `print("Generating recommendations...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Research`
- **Occurrences:** 7
- **Context:** `name="Research Agent",`
- **See:** [agent.py docs](./agent_docs.md)

### `Results`
- **Occurrences:** 2
- **Context:** `print("Post-processing results...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Runner`
- **Occurrences:** 8
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `rec_span`
- **Occurrences:** 2
- **Context:** `with custom_span("AI Recommendation Generation") as rec_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `recommend`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `recommendation`
- **Occurrences:** 1
- **Context:** `with custom_span("AI Recommendation Generation") as rec_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `recommendations`
- **Occurrences:** 2
- **Context:** `print("Generating recommendations...")`
- **See:** [agent.py docs](./agent_docs.md)

### `recommendations_provided`
- **Occurrences:** 1
- **Context:** `trace2.add_event("Follow-up completed", {"recommendations_provided": True})`
- **See:** [agent.py docs](./agent_docs.md)

### `records`
- **Occurrences:** 1
- **Context:** `prep_span.add_event("Data loaded", {"records": 100})`
- **See:** [agent.py docs](./agent_docs.md)

### `request`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `research`
- **Occurrences:** 7
- **Context:** `name="Research Agent",`
- **See:** [agent.py docs](./agent_docs.md)

### `research_agent`
- **Occurrences:** 5
- **Context:** `research_agent = Agent(`
- **See:** [agent.py docs](./agent_docs.md)

### `research_result`
- **Occurrences:** 4
- **Context:** `research_result = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `reset`
- **Occurrences:** 2
- **Context:** `"How do I reset my password?"`
- **See:** [agent.py docs](./agent_docs.md)

### `result`
- **Occurrences:** 5
- **Context:** `result = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `result1`
- **Occurrences:** 3
- **Context:** `result1 = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `result2`
- **Occurrences:** 2
- **Context:** `result2 = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `results`
- **Occurrences:** 2
- **Context:** `print("Post-processing results...")`
- **See:** [agent.py docs](./agent_docs.md)

### `run`
- **Occurrences:** 8
- **Context:** `research_result = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `runner`
- **Occurrences:** 8
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `runs`
- **Occurrences:** 2
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)


## S

### `SDK`
- **Occurrences:** 1
- **Context:** `print("🎨 OpenAI Agents SDK - Custom Tracing")`
- **See:** [agent.py docs](./agent_docs.md)

### `Shipping`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Shipping scheduled", {"tracking": "TRK-789"})`
- **See:** [agent.py docs](./agent_docs.md)

### `Shows`
- **Occurrences:** 2
- **Context:** `"""Shows how to add custom spans for monitoring business logic"""`
- **See:** [agent.py docs](./agent_docs.md)

### `Simulate`
- **Occurrences:** 1
- **Context:** `# Simulate data processing`
- **See:** [agent.py docs](./agent_docs.md)

### `Spans`
- **Occurrences:** 8
- **Context:** `# Example 2: Custom spans for business logic`
- **See:** [agent.py docs](./agent_docs.md)

### `Starting`
- **Occurrences:** 1
- **Context:** `print("Starting research phase...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Step`
- **Occurrences:** 5
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `Stock`
- **Occurrences:** 1
- **Context:** `inventory_span.add_event("Stock verified", {"available": True})`
- **See:** [agent.py docs](./agent_docs.md)

### `Summarize`
- **Occurrences:** 1
- **Context:** `"Summarize the importance of data quality in AI systems."`
- **See:** [agent.py docs](./agent_docs.md)

### `Summary`
- **Occurrences:** 3
- **Context:** `# Step 3: Summary`
- **See:** [agent.py docs](./agent_docs.md)

### `Support`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `same`
- **Occurrences:** 1
- **Context:** `# Follow-up interaction in same conversation`
- **See:** [agent.py docs](./agent_docs.md)

### `scheduled`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Shipping scheduled", {"tracking": "TRK-789"})`
- **See:** [agent.py docs](./agent_docs.md)

### `score`
- **Occurrences:** 1
- **Context:** `post_span.add_event("Quality check passed", {"score": 0.95})`
- **See:** [agent.py docs](./agent_docs.md)

### `sdk`
- **Occurrences:** 1
- **Context:** `print("🎨 OpenAI Agents SDK - Custom Tracing")`
- **See:** [agent.py docs](./agent_docs.md)

### `security`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `see`
- **Occurrences:** 1
- **Context:** `print("Check the OpenAI Traces dashboard to see your custom workflow visualizations")`
- **See:** [agent.py docs](./agent_docs.md)

### `sent`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Email sent", {"type": "confirmation"})`
- **See:** [agent.py docs](./agent_docs.md)

### `shared`
- **Occurrences:** 1
- **Context:** `# Create multiple traces with shared group ID`
- **See:** [agent.py docs](./agent_docs.md)

### `shipping`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Shipping scheduled", {"tracking": "TRK-789"})`
- **See:** [agent.py docs](./agent_docs.md)

### `should`
- **Occurrences:** 1
- **Context:** `f"Based on this password reset request, what additional security measures should we recommend? Conte...`
- **See:** [agent.py docs](./agent_docs.md)

### `show`
- **Occurrences:** 1
- **Context:** `print("Hierarchical spans show detailed operation breakdown!")`
- **See:** [agent.py docs](./agent_docs.md)

### `shows`
- **Occurrences:** 2
- **Context:** `"""Shows how to add custom spans for monitoring business logic"""`
- **See:** [agent.py docs](./agent_docs.md)

### `simulate`
- **Occurrences:** 1
- **Context:** `# Simulate data processing`
- **See:** [agent.py docs](./agent_docs.md)

### `single`
- **Occurrences:** 2
- **Context:** `"""Demonstrates grouping multiple agent runs in a single trace"""`
- **See:** [agent.py docs](./agent_docs.md)

### `sleep`
- **Occurrences:** 4
- **Context:** `await asyncio.sleep(0.1)`
- **See:** [agent.py docs](./agent_docs.md)

### `span`
- **Occurrences:** 5
- **Context:** `# Custom span for data preparation`
- **See:** [agent.py docs](./agent_docs.md)

### `spans`
- **Occurrences:** 8
- **Context:** `# Example 2: Custom spans for business logic`
- **See:** [agent.py docs](./agent_docs.md)

### `starting`
- **Occurrences:** 1
- **Context:** `print("Starting research phase...")`
- **See:** [agent.py docs](./agent_docs.md)

### `step`
- **Occurrences:** 5
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `stock`
- **Occurrences:** 1
- **Context:** `inventory_span.add_event("Stock verified", {"available": True})`
- **See:** [agent.py docs](./agent_docs.md)

### `summarize`
- **Occurrences:** 1
- **Context:** `"Summarize the importance of data quality in AI systems."`
- **See:** [agent.py docs](./agent_docs.md)

### `summary`
- **Occurrences:** 3
- **Context:** `# Step 3: Summary`
- **See:** [agent.py docs](./agent_docs.md)

### `summary_result`
- **Occurrences:** 3
- **Context:** `summary_result = await Runner.run(`
- **See:** [agent.py docs](./agent_docs.md)

### `support`
- **Occurrences:** 2
- **Context:** `"Customer Support - Initial Inquiry",`
- **See:** [agent.py docs](./agent_docs.md)

### `systems`
- **Occurrences:** 1
- **Context:** `"Summarize the importance of data quality in AI systems."`
- **See:** [agent.py docs](./agent_docs.md)


## T

### `TRK`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Shipping scheduled", {"tracking": "TRK-789"})`
- **See:** [agent.py docs](./agent_docs.md)

### `Trace`
- **Occurrences:** 17
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `Traces`
- **Occurrences:** 4
- **Context:** `# Create multiple traces with shared group ID`
- **See:** [agent.py docs](./agent_docs.md)

### `Tracing`
- **Occurrences:** 3
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `text`
- **Occurrences:** 1
- **Context:** `post_span.add_event("Results formatted", {"format": "text"})`
- **See:** [agent.py docs](./agent_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `# Create custom trace that groups multiple operations`
- **See:** [agent.py docs](./agent_docs.md)

### `these`
- **Occurrences:** 1
- **Context:** `f"Create a brief executive summary of these findings: {analysis_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)

### `this`
- **Occurrences:** 2
- **Context:** `f"Analyze this research and identify the top 3 benefits: {research_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)

### `three`
- **Occurrences:** 1
- **Context:** `print("All three agent runs are grouped in a single trace!")`
- **See:** [agent.py docs](./agent_docs.md)

### `top`
- **Occurrences:** 1
- **Context:** `f"Analyze this research and identify the top 3 benefits: {research_result.final_output}"`
- **See:** [agent.py docs](./agent_docs.md)

### `trace`
- **Occurrences:** 17
- **Context:** `from agents import Agent, Runner, trace, custom_span`
- **See:** [agent.py docs](./agent_docs.md)

### `trace1`
- **Occurrences:** 3
- **Context:** `) as trace1:`
- **See:** [agent.py docs](./agent_docs.md)

### `trace2`
- **Occurrences:** 3
- **Context:** `) as trace2:`
- **See:** [agent.py docs](./agent_docs.md)

### `trace_id`
- **Occurrences:** 5
- **Context:** `print(f"Workflow trace created: {workflow_trace.trace_id}")`
- **See:** [agent.py docs](./agent_docs.md)

### `trace_metadata_demo`
- **Occurrences:** 2
- **Context:** `async def trace_metadata_demo():`
- **See:** [agent.py docs](./agent_docs.md)

### `traces`
- **Occurrences:** 4
- **Context:** `# Create multiple traces with shared group ID`
- **See:** [agent.py docs](./agent_docs.md)

### `tracing`
- **Occurrences:** 3
- **Context:** `# Create agents for custom tracing demonstrations`
- **See:** [agent.py docs](./agent_docs.md)

### `tracking`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Shipping scheduled", {"tracking": "TRK-789"})`
- **See:** [agent.py docs](./agent_docs.md)

### `trk`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Shipping scheduled", {"tracking": "TRK-789"})`
- **See:** [agent.py docs](./agent_docs.md)

### `tutorial`
- **Occurrences:** 1
- **Context:** `print("\n✅ Custom tracing tutorial complete!")`
- **See:** [agent.py docs](./agent_docs.md)

### `type`
- **Occurrences:** 1
- **Context:** `completion_span.add_event("Email sent", {"type": "confirmation"})`
- **See:** [agent.py docs](./agent_docs.md)


## U

### `under`
- **Occurrences:** 1
- **Context:** `print(f"Grouped under conversation: {conversation_id}")`
- **See:** [agent.py docs](./agent_docs.md)

### `use`
- **Occurrences:** 1
- **Context:** `"""Shows how to use trace metadata and grouping"""`
- **See:** [agent.py docs](./agent_docs.md)


## V

### `Validating`
- **Occurrences:** 1
- **Context:** `print("Validating order...")`
- **See:** [agent.py docs](./agent_docs.md)

### `Validation`
- **Occurrences:** 3
- **Context:** `with custom_span("Order Validation") as validation_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `validated`
- **Occurrences:** 2
- **Context:** `prep_span.add_event("Data validated", {"errors": 0})`
- **See:** [agent.py docs](./agent_docs.md)

### `validating`
- **Occurrences:** 1
- **Context:** `print("Validating order...")`
- **See:** [agent.py docs](./agent_docs.md)

### `validation`
- **Occurrences:** 3
- **Context:** `with custom_span("Order Validation") as validation_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `validation_span`
- **Occurrences:** 2
- **Context:** `with custom_span("Order Validation") as validation_span:`
- **See:** [agent.py docs](./agent_docs.md)

### `verified`
- **Occurrences:** 1
- **Context:** `inventory_span.add_event("Stock verified", {"available": True})`
- **See:** [agent.py docs](./agent_docs.md)

### `visibility`
- **Occurrences:** 1
- **Context:** `print("Custom spans provide detailed workflow visibility!")`
- **See:** [agent.py docs](./agent_docs.md)

### `visualizations`
- **Occurrences:** 1
- **Context:** `print("Check the OpenAI Traces dashboard to see your custom workflow visualizations")`
- **See:** [agent.py docs](./agent_docs.md)


## W

### `What`
- **Occurrences:** 3
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)

### `Workflow`
- **Occurrences:** 7
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `what`
- **Occurrences:** 3
- **Context:** `"What are the key benefits of artificial intelligence in healthcare?"`
- **See:** [agent.py docs](./agent_docs.md)

### `wireless`
- **Occurrences:** 1
- **Context:** `"What are good complementary products for a wireless headset purchase?"`
- **See:** [agent.py docs](./agent_docs.md)

### `workflow`
- **Occurrences:** 7
- **Context:** `# Example 1: Custom trace for multi-step workflow`
- **See:** [agent.py docs](./agent_docs.md)

### `workflow_trace`
- **Occurrences:** 2
- **Context:** `with trace("Research and Analysis Workflow") as workflow_trace:`
- **See:** [agent.py docs](./agent_docs.md)

### `workflows`
- **Occurrences:** 1
- **Context:** `"""Demonstrates nested spans for complex workflows"""`
- **See:** [agent.py docs](./agent_docs.md)


## Y

### `You`
- **Occurrences:** 2
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `you`
- **Occurrences:** 2
- **Context:** `instructions="You are a research assistant. Provide concise, factual information."`
- **See:** [agent.py docs](./agent_docs.md)

### `your`
- **Occurrences:** 1
- **Context:** `print("Check the OpenAI Traces dashboard to see your custom workflow visualizations")`
- **See:** [agent.py docs](./agent_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [agent.py docs](./agent_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [agent.py docs](./agent_docs.md)

