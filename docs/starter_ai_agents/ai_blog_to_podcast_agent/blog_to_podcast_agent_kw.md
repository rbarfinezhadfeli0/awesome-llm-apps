# blog_to_podcast_agent.py - Keywords

**File:** `starter_ai_agents/ai_blog_to_podcast_agent/blog_to_podcast_agent.py`

**Total Keywords:** 154


## A

### `API`
- **Occurrences:** 6
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Agent`
- **Occurrences:** 8
- **Context:** `from agno.agent import Agent`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `agent`
- **Occurrences:** 8
- **Context:** `from agno.agent import Agent`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `agno`
- **Occurrences:** 4
- **Context:** `from agno.agent import Agent`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `agno.agent`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `agno.models.openai`
- **Occurrences:** 1
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `agno.run.agent`
- **Occurrences:** 1
- **Context:** `from agno.run.agent import RunOutput`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `agno.tools.firecrawl`
- **Occurrences:** 1
- **Context:** `from agno.tools.firecrawl import FirecrawlTools`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `if st.button("🎙️ Generate Podcast", disabled=not all([openai_key, elevenlabs_key, firecrawl_key])):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `api`
- **Occurrences:** 6
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `api_key`
- **Occurrences:** 1
- **Context:** `client = ElevenLabs(api_key=elevenlabs_key)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `append`
- **Occurrences:** 1
- **Context:** `audio_chunks.append(chunk)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `audio`
- **Occurrences:** 7
- **Context:** `# Initialize ElevenLabs client and generate audio`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `audio_bytes`
- **Occurrences:** 3
- **Context:** `audio_bytes = b"".join(audio_chunks)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `audio_chunks`
- **Occurrences:** 3
- **Context:** `audio_chunks = []`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `audio_generator`
- **Occurrences:** 2
- **Context:** `audio_generator = client.text_to_speech.convert(`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## B

### `Blog`
- **Occurrences:** 9
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Button`
- **Occurrences:** 3
- **Context:** `# Generate Button`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `blog`
- **Occurrences:** 9
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `button`
- **Occurrences:** 3
- **Context:** `# Generate Button`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## C

### `Collect`
- **Occurrences:** 1
- **Context:** `# Collect audio chunks if it's a generator`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Create`
- **Occurrences:** 2
- **Context:** `# Create agent for scraping and summarization`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `capture`
- **Occurrences:** 1
- **Context:** `"The summary should be conversational and capture the main points."`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `characters`
- **Occurrences:** 1
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `chunk`
- **Occurrences:** 3
- **Context:** `for chunk in audio_generator:`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `chunks`
- **Occurrences:** 1
- **Context:** `# Collect audio chunks if it's a generator`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `client`
- **Occurrences:** 3
- **Context:** `# Initialize ElevenLabs client and generate audio`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `collect`
- **Occurrences:** 1
- **Context:** `# Collect audio chunks if it's a generator`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `concise`
- **Occurrences:** 1
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `summary = response.content if hasattr(response, 'content') else str(response)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `conversational`
- **Occurrences:** 1
- **Context:** `"The summary should be conversational and capture the main points."`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `convert`
- **Occurrences:** 2
- **Context:** `# Generate audio using text_to_speech.convert`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `create`
- **Occurrences:** 2
- **Context:** `# Create agent for scraping and summarization`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## D

### `Display`
- **Occurrences:** 1
- **Context:** `# Display audio`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Download`
- **Occurrences:** 2
- **Context:** `# Download button`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `disabled`
- **Occurrences:** 1
- **Context:** `if st.button("🎙️ Generate Podcast", disabled=not all([openai_key, elevenlabs_key, firecrawl_key])):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `display`
- **Occurrences:** 1
- **Context:** `# Display audio`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `download`
- **Occurrences:** 2
- **Context:** `# Download button`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `download_button`
- **Occurrences:** 1
- **Context:** `st.download_button(`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## E

### `ElevenLabs`
- **Occurrences:** 5
- **Context:** `from elevenlabs import ElevenLabs`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Enter`
- **Occurrences:** 2
- **Context:** `url = st.text_input("Enter Blog URL:", "")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Error`
- **Occurrences:** 3
- **Context:** `st.error("Failed to generate summary")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `eleven_multilingual_v2`
- **Occurrences:** 1
- **Context:** `model_id="eleven_multilingual_v2"`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `elevenlabs`
- **Occurrences:** 5
- **Context:** `from elevenlabs import ElevenLabs`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `elevenlabs_key`
- **Occurrences:** 3
- **Context:** `elevenlabs_key = st.sidebar.text_input("ElevenLabs API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `engaging`
- **Occurrences:** 1
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `enter`
- **Occurrences:** 2
- **Context:** `url = st.text_input("Enter Blog URL:", "")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `environ`
- **Occurrences:** 2
- **Context:** `os.environ["OPENAI_API_KEY"] = openai_key`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `error`
- **Occurrences:** 3
- **Context:** `st.error("Failed to generate summary")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `exception`
- **Occurrences:** 1
- **Context:** `except Exception as e:`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `expander`
- **Occurrences:** 1
- **Context:** `with st.expander("📄 Podcast Summary"):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## F

### `Failed`
- **Occurrences:** 1
- **Context:** `st.error("Failed to generate summary")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Firecrawl`
- **Occurrences:** 2
- **Context:** `from agno.tools.firecrawl import FirecrawlTools`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `FirecrawlTools`
- **Occurrences:** 2
- **Context:** `from agno.tools.firecrawl import FirecrawlTools`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `st.error("Failed to generate summary")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `firecrawl`
- **Occurrences:** 2
- **Context:** `from agno.tools.firecrawl import FirecrawlTools`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `firecrawl_api_key`
- **Occurrences:** 1
- **Context:** `os.environ["FIRECRAWL_API_KEY"] = firecrawl_key`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `firecrawl_key`
- **Occurrences:** 3
- **Context:** `firecrawl_key = st.sidebar.text_input("Firecrawl API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `firecrawltools`
- **Occurrences:** 2
- **Context:** `from agno.tools.firecrawl import FirecrawlTools`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `st.audio(audio_bytes, format="audio/mp3")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## G

### `Generate`
- **Occurrences:** 5
- **Context:** `# Generate Button`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Get`
- **Occurrences:** 1
- **Context:** `# Get summary`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `generate`
- **Occurrences:** 5
- **Context:** `# Generate Button`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `generated`
- **Occurrences:** 1
- **Context:** `st.success("Podcast generated! 🎧")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `generating`
- **Occurrences:** 1
- **Context:** `with st.spinner("Scraping blog and generating podcast..."):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `generator`
- **Occurrences:** 1
- **Context:** `# Collect audio chunks if it's a generator`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `get`
- **Occurrences:** 1
- **Context:** `# Get summary`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `gpt`
- **Occurrences:** 1
- **Context:** `model=OpenAIChat(id="gpt-4o"),`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## H

### `hasattr`
- **Occurrences:** 1
- **Context:** `summary = response.content if hasattr(response, 'content') else str(response)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `header`
- **Occurrences:** 1
- **Context:** `st.sidebar.header("🔑 API Keys")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## I

### `Initialize`
- **Occurrences:** 1
- **Context:** `# Initialize ElevenLabs client and generate audio`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Input`
- **Occurrences:** 2
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `initialize`
- **Occurrences:** 1
- **Context:** `# Initialize ElevenLabs client and generate audio`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `input`
- **Occurrences:** 2
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `instructions`
- **Occurrences:** 1
- **Context:** `instructions=[`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## J

### `JBFqnCBsd6RMkjVDRZzb`
- **Occurrences:** 1
- **Context:** `voice_id="JBFqnCBsd6RMkjVDRZzb",`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `jbfqncbsd6rmkjvdrzzb`
- **Occurrences:** 1
- **Context:** `voice_id="JBFqnCBsd6RMkjVDRZzb",`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `join`
- **Occurrences:** 1
- **Context:** `audio_bytes = b"".join(audio_chunks)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## K

### `Key`
- **Occurrences:** 3
- **Context:** `openai_key = st.sidebar.text_input("OpenAI API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Keys`
- **Occurrences:** 3
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `key`
- **Occurrences:** 3
- **Context:** `openai_key = st.sidebar.text_input("OpenAI API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `keys`
- **Occurrences:** 3
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## M

### `main`
- **Occurrences:** 1
- **Context:** `"The summary should be conversational and capture the main points."`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `max`
- **Occurrences:** 1
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `model`
- **Occurrences:** 1
- **Context:** `model=OpenAIChat(id="gpt-4o"),`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `model_id`
- **Occurrences:** 1
- **Context:** `model_id="eleven_multilingual_v2"`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `models`
- **Occurrences:** 1
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `mp3`
- **Occurrences:** 3
- **Context:** `st.audio(audio_bytes, format="audio/mp3")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## N

### `name`
- **Occurrences:** 1
- **Context:** `name="Blog Summarizer",`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `not`
- **Occurrences:** 2
- **Context:** `if st.button("🎙️ Generate Podcast", disabled=not all([openai_key, elevenlabs_key, firecrawl_key])):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## O

### `OpenAI`
- **Occurrences:** 2
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `OpenAIChat`
- **Occurrences:** 2
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `openai`
- **Occurrences:** 2
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `openai_api_key`
- **Occurrences:** 1
- **Context:** `os.environ["OPENAI_API_KEY"] = openai_key`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `openai_key`
- **Occurrences:** 3
- **Context:** `openai_key = st.sidebar.text_input("OpenAI API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `openaichat`
- **Occurrences:** 2
- **Context:** `from agno.models.openai import OpenAIChat`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## P

### `Please`
- **Occurrences:** 1
- **Context:** `st.warning("Please enter a blog URL")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Podcast`
- **Occurrences:** 10
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `page_icon`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `page_title`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `password`
- **Occurrences:** 3
- **Context:** `openai_key = st.sidebar.text_input("OpenAI API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `please`
- **Occurrences:** 1
- **Context:** `st.warning("Please enter a blog URL")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `podcast`
- **Occurrences:** 10
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `points`
- **Occurrences:** 1
- **Context:** `"The summary should be conversational and capture the main points."`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## R

### `RunOutput`
- **Occurrences:** 2
- **Context:** `from agno.run.agent import RunOutput`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Runtime`
- **Occurrences:** 1
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `response`
- **Occurrences:** 4
- **Context:** `response: RunOutput = agent.run(f"Scrape and summarize this blog for a podcast: {url}")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `run`
- **Occurrences:** 2
- **Context:** `from agno.run.agent import RunOutput`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `runoutput`
- **Occurrences:** 2
- **Context:** `from agno.run.agent import RunOutput`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `runtime`
- **Occurrences:** 1
- **Context:** `# API Keys (Runtime Input)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## S

### `Scrape`
- **Occurrences:** 2
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Scraping`
- **Occurrences:** 2
- **Context:** `with st.spinner("Scraping blog and generating podcast..."):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Set`
- **Occurrences:** 1
- **Context:** `# Set API keys`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Setup`
- **Occurrences:** 1
- **Context:** `# Streamlit Setup`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Show`
- **Occurrences:** 1
- **Context:** `# Show summary`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Streamlit`
- **Occurrences:** 2
- **Context:** `import streamlit as st`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Summarizer`
- **Occurrences:** 1
- **Context:** `name="Blog Summarizer",`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `Summary`
- **Occurrences:** 10
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `scrape`
- **Occurrences:** 2
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `scraping`
- **Occurrences:** 2
- **Context:** `with st.spinner("Scraping blog and generating podcast..."):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `# Set API keys`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `set_page_config`
- **Occurrences:** 1
- **Context:** `st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `setup`
- **Occurrences:** 1
- **Context:** `# Streamlit Setup`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `should`
- **Occurrences:** 1
- **Context:** `"The summary should be conversational and capture the main points."`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `show`
- **Occurrences:** 1
- **Context:** `# Show summary`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `sidebar`
- **Occurrences:** 4
- **Context:** `st.sidebar.header("🔑 API Keys")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `spinner`
- **Occurrences:** 1
- **Context:** `with st.spinner("Scraping blog and generating podcast..."):`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `str`
- **Occurrences:** 1
- **Context:** `summary = response.content if hasattr(response, 'content') else str(response)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `streamlit`
- **Occurrences:** 2
- **Context:** `import streamlit as st`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `if not url.strip():`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `st.success("Podcast generated! 🎧")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `suitable`
- **Occurrences:** 1
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `summarization`
- **Occurrences:** 1
- **Context:** `# Create agent for scraping and summarization`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `summarize`
- **Occurrences:** 1
- **Context:** `response: RunOutput = agent.run(f"Scrape and summarize this blog for a podcast: {url}")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `summarizer`
- **Occurrences:** 1
- **Context:** `name="Blog Summarizer",`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `summary`
- **Occurrences:** 10
- **Context:** `"Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a pod...`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## T

### `text`
- **Occurrences:** 1
- **Context:** `text=summary,`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `text_input`
- **Occurrences:** 4
- **Context:** `openai_key = st.sidebar.text_input("OpenAI API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `text_to_speech`
- **Occurrences:** 2
- **Context:** `# Generate audio using text_to_speech.convert`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `response: RunOutput = agent.run(f"Scrape and summarize this blog for a podcast: {url}")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `title`
- **Occurrences:** 1
- **Context:** `st.title("📰 ➡️ 🎙️ Blog to Podcast Agent")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `tools`
- **Occurrences:** 2
- **Context:** `from agno.tools.firecrawl import FirecrawlTools`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `type`
- **Occurrences:** 3
- **Context:** `openai_key = st.sidebar.text_input("OpenAI API Key", type="password")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## U

### `URL`
- **Occurrences:** 7
- **Context:** `# Blog URL Input`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `url`
- **Occurrences:** 7
- **Context:** `# Blog URL Input`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `# Generate audio using text_to_speech.convert`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `uuid`
- **Occurrences:** 1
- **Context:** `from uuid import uuid4`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `uuid4`
- **Occurrences:** 1
- **Context:** `from uuid import uuid4`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## V

### `voice_id`
- **Occurrences:** 1
- **Context:** `voice_id="JBFqnCBsd6RMkjVDRZzb",`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)


## W

### `warning`
- **Occurrences:** 1
- **Context:** `st.warning("Please enter a blog URL")`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

### `write`
- **Occurrences:** 1
- **Context:** `st.write(summary)`
- **See:** [blog_to_podcast_agent.py docs](./blog_to_podcast_agent_docs.md)

