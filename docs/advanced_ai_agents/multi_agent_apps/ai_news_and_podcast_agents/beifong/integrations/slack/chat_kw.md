# chat.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/integrations/slack/chat.py`

**Total Keywords:** 500


## A

### `API`
- **Occurrences:** 9
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `Add`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `Adjust`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `All`
- **Occurrences:** 4
- **Context:** `"text": f"*{podcast_title}*\n\nYour podcast has been successfully created with all assets! 🎊",`
- **See:** [chat.py docs](./chat_docs.md)

### `App`
- **Occurrences:** 23
- **Context:** `from slack_bolt import App`
- **See:** [chat.py docs](./chat_docs.md)

### `Approve`
- **Occurrences:** 4
- **Context:** `"text": {"type": "plain_text", "text": "✅ Approve Script"},`
- **See:** [chat.py docs](./chat_docs.md)

### `Approved`
- **Occurrences:** 13
- **Context:** `"text": "*✅ Script Approved*\n_Script has been approved and banner generation is starting._",`
- **See:** [chat.py docs](./chat_docs.md)

### `Audio`
- **Occurrences:** 21
- **Context:** `full_audio_url = f"{API_BASE_URL}/audio/{audio_url}" if audio_url else None`
- **See:** [chat.py docs](./chat_docs.md)

### `about`
- **Occurrences:** 1
- **Context:** `text="🎙️ *Welcome to AI Podcast Studio!*\n\nI'll help you create a professional podcast from your tr...`
- **See:** [chat.py docs](./chat_docs.md)

### `above`
- **Occurrences:** 2
- **Context:** `"All download links and assets were provided in the completion message above. "`
- **See:** [chat.py docs](./chat_docs.md)

### `accessory`
- **Occurrences:** 2
- **Context:** `"accessory": {`
- **See:** [chat.py docs](./chat_docs.md)

### `ack`
- **Occurrences:** 16
- **Context:** `def handle_source_selection(ack, body, logger):`
- **See:** [chat.py docs](./chat_docs.md)

### `across`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)

### `action`
- **Occurrences:** 8
- **Context:** `@app.action("source_selection")`
- **See:** [chat.py docs](./chat_docs.md)

### `action_elements`
- **Occurrences:** 8
- **Context:** `action_elements = []`
- **See:** [chat.py docs](./chat_docs.md)

### `action_id`
- **Occurrences:** 10
- **Context:** `"action_id": "source_selection",`
- **See:** [chat.py docs](./chat_docs.md)

### `actions`
- **Occurrences:** 12
- **Context:** `"type": "actions",`
- **See:** [chat.py docs](./chat_docs.md)

### `active_session`
- **Occurrences:** 3
- **Context:** `active_session = active_sessions[session_id]`
- **See:** [chat.py docs](./chat_docs.md)

### `active_sessions`
- **Occurrences:** 8
- **Context:** `active_sessions: Dict[str, Dict] = {}`
- **See:** [chat.py docs](./chat_docs.md)

### `adapter`
- **Occurrences:** 1
- **Context:** `from slack_bolt.adapter.socket_mode import SocketModeHandler`
- **See:** [chat.py docs](./chat_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `adjust`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `after`
- **Occurrences:** 1
- **Context:** `full_script_text = full_script_text[:2400] + "\n\n... (script continues)\n\nFull script will be avai...`
- **See:** [chat.py docs](./chat_docs.md)

### `again`
- **Occurrences:** 7
- **Context:** `"❌ Something went wrong while processing your request. Please try again.",`
- **See:** [chat.py docs](./chat_docs.md)

### `agent`
- **Occurrences:** 3
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `aiohttp`
- **Occurrences:** 5
- **Context:** `import aiohttp`
- **See:** [chat.py docs](./chat_docs.md)

### `all`
- **Occurrences:** 4
- **Context:** `"text": f"*{podcast_title}*\n\nYour podcast has been successfully created with all assets! 🎊",`
- **See:** [chat.py docs](./chat_docs.md)

### `already`
- **Occurrences:** 1
- **Context:** `print(f"Session {session_id} already processing ({current_stage}) - prevented API call for: {user_in...`
- **See:** [chat.py docs](./chat_docs.md)

### `alt_text`
- **Occurrences:** 2
- **Context:** `blocks.append({"type": "image", "image_url": image_url, "alt_text": "Podcast Banner"})`
- **See:** [chat.py docs](./chat_docs.md)

### `amazing`
- **Occurrences:** 1
- **Context:** `"Ready to create another amazing podcast? 🎙️✨"`
- **See:** [chat.py docs](./chat_docs.md)

### `another`
- **Occurrences:** 1
- **Context:** `"Ready to create another amazing podcast? 🎙️✨"`
- **See:** [chat.py docs](./chat_docs.md)

### `any`
- **Occurrences:** 1
- **Context:** `is_asset_query = any(query in user_input.lower() for query in completion_queries)`
- **See:** [chat.py docs](./chat_docs.md)

### `api`
- **Occurrences:** 9
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `api_base_url`
- **Occurrences:** 10
- **Context:** `API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:7000")`
- **See:** [chat.py docs](./chat_docs.md)

### `api_client`
- **Occurrences:** 6
- **Context:** `api_client = PodcastAgentClient(API_BASE_URL)`
- **See:** [chat.py docs](./chat_docs.md)

### `app`
- **Occurrences:** 23
- **Context:** `from slack_bolt import App`
- **See:** [chat.py docs](./chat_docs.md)

### `app_mention`
- **Occurrences:** 1
- **Context:** `@app.event("app_mention")`
- **See:** [chat.py docs](./chat_docs.md)

### `append`
- **Occurrences:** 29
- **Context:** `source_options.append(`
- **See:** [chat.py docs](./chat_docs.md)

### `approval`
- **Occurrences:** 3
- **Context:** `full_script_text = full_script_text[:2400] + "\n\n... (script continues)\n\nFull script will be avai...`
- **See:** [chat.py docs](./chat_docs.md)

### `approval_blocks`
- **Occurrences:** 6
- **Context:** `approval_blocks = [`
- **See:** [chat.py docs](./chat_docs.md)

### `approval_message`
- **Occurrences:** 3
- **Context:** `async def process_approval_action(body, approval_message: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `approve`
- **Occurrences:** 4
- **Context:** `"text": {"type": "plain_text", "text": "✅ Approve Script"},`
- **See:** [chat.py docs](./chat_docs.md)

### `approve_audio`
- **Occurrences:** 3
- **Context:** `"action_id": "approve_audio",`
- **See:** [chat.py docs](./chat_docs.md)

### `approve_banner`
- **Occurrences:** 3
- **Context:** `"action_id": "approve_banner",`
- **See:** [chat.py docs](./chat_docs.md)

### `approve_script`
- **Occurrences:** 3
- **Context:** `"action_id": "approve_script",`
- **See:** [chat.py docs](./chat_docs.md)

### `approved`
- **Occurrences:** 13
- **Context:** `"text": "*✅ Script Approved*\n_Script has been approved and banner generation is starting._",`
- **See:** [chat.py docs](./chat_docs.md)

### `asset`
- **Occurrences:** 1
- **Context:** `completion_queries = ["download", "script", "audio", "banner", "share", "link", "asset", "file"]`
- **See:** [chat.py docs](./chat_docs.md)

### `assets`
- **Occurrences:** 4
- **Context:** `"text": f"*{podcast_title}*\n\nYour podcast has been successfully created with all assets! 🎊",`
- **See:** [chat.py docs](./chat_docs.md)

### `async`
- **Occurrences:** 22
- **Context:** `async def create_session(self, session_id=None):`
- **See:** [chat.py docs](./chat_docs.md)

### `asyncio`
- **Occurrences:** 11
- **Context:** `import asyncio`
- **See:** [chat.py docs](./chat_docs.md)


## B

### `Banner`
- **Occurrences:** 21
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `Bot`
- **Occurrences:** 1
- **Context:** `print("⚡️ Podcast Bot is running! Press Ctrl+C to stop.")`
- **See:** [chat.py docs](./chat_docs.md)

### `banner`
- **Occurrences:** 21
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `banner_images`
- **Occurrences:** 10
- **Context:** `banner_images = state_data.get("banner_images", [])`
- **See:** [chat.py docs](./chat_docs.md)

### `banner_url`
- **Occurrences:** 9
- **Context:** `elif state_data.get("show_banner_for_confirmation") and state_data.get("banner_url"):`
- **See:** [chat.py docs](./chat_docs.md)

### `banners_`
- **Occurrences:** 1
- **Context:** `"text": f"_Showing 1 of {len(banner_images)} generated banners_",`
- **See:** [chat.py docs](./chat_docs.md)

### `base_url`
- **Occurrences:** 6
- **Context:** `def __init__(self, base_url: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `been`
- **Occurrences:** 6
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `being`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Audio Approved*\n_Audio has been approved and your podcast is being finalized._",`
- **See:** [chat.py docs](./chat_docs.md)

### `best`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)

### `block_id`
- **Occurrences:** 2
- **Context:** `"block_id": "source_selection_block",`
- **See:** [chat.py docs](./chat_docs.md)

### `blocks`
- **Occurrences:** 33
- **Context:** `blocks = [`
- **See:** [chat.py docs](./chat_docs.md)

### `body`
- **Occurrences:** 44
- **Context:** `def handle_source_selection(ack, body, logger):`
- **See:** [chat.py docs](./chat_docs.md)

### `bot`
- **Occurrences:** 1
- **Context:** `print("⚡️ Podcast Bot is running! Press Ctrl+C to stop.")`
- **See:** [chat.py docs](./chat_docs.md)

### `bot_id`
- **Occurrences:** 5
- **Context:** `def clean_text(text, bot_id):`
- **See:** [chat.py docs](./chat_docs.md)

### `bot_info`
- **Occurrences:** 2
- **Context:** `bot_info = client.auth_test()`
- **See:** [chat.py docs](./chat_docs.md)

### `break`
- **Occurrences:** 3
- **Context:** `break`
- **See:** [chat.py docs](./chat_docs.md)

### `busy`
- **Occurrences:** 1
- **Context:** `error_msg = "⏱️ Request timed out. The system might be busy. Please try again in a moment."`
- **See:** [chat.py docs](./chat_docs.md)

### `but`
- **Occurrences:** 1
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `button`
- **Occurrences:** 8
- **Context:** `"type": "button",`
- **See:** [chat.py docs](./chat_docs.md)


## C

### `CREATE`
- **Occurrences:** 8
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `Change`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `Changes`
- **Occurrences:** 5
- **Context:** `"text": {"type": "plain_text", "text": "🔄 Request Changes"},`
- **See:** [chat.py docs](./chat_docs.md)

### `Choose`
- **Occurrences:** 1
- **Context:** `"placeholder": {"type": "plain_text", "text": "Choose language"},`
- **See:** [chat.py docs](./chat_docs.md)

### `Click`
- **Occurrences:** 1
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `ClientSession`
- **Occurrences:** 3
- **Context:** `async with aiohttp.ClientSession(timeout=self.timeout) as session:`
- **See:** [chat.py docs](./chat_docs.md)

### `ClientTimeout`
- **Occurrences:** 1
- **Context:** `self.timeout = aiohttp.ClientTimeout(total=30)`
- **See:** [chat.py docs](./chat_docs.md)

### `Complete`
- **Occurrences:** 8
- **Context:** `"text": f"*🎉 Podcast Complete!*\n{response_text}",`
- **See:** [chat.py docs](./chat_docs.md)

### `Confirm`
- **Occurrences:** 1
- **Context:** `"text": {"type": "plain_text", "text": "✅ Confirm Selection"},`
- **See:** [chat.py docs](./chat_docs.md)

### `Confirmed`
- **Occurrences:** 2
- **Context:** `text="✅ Selection Confirmed",`
- **See:** [chat.py docs](./chat_docs.md)

### `Connected`
- **Occurrences:** 1
- **Context:** `print(f"🎙️ Connected to API at: {API_BASE_URL}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Connection`
- **Occurrences:** 3
- **Context:** `elif "connection" in str(e).lower():`
- **See:** [chat.py docs](./chat_docs.md)

### `Could`
- **Occurrences:** 2
- **Context:** `return chunks if chunks else ["Script content could not be formatted."]`
- **See:** [chat.py docs](./chat_docs.md)

### `Crafting`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Crafting engaging dialogue and content structure"`
- **See:** [chat.py docs](./chat_docs.md)

### `Create`
- **Occurrences:** 8
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `Created`
- **Occurrences:** 2
- **Context:** `print(f"Created new session: {session_id} for thread: {thread_key}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Creating`
- **Occurrences:** 3
- **Context:** `"banner": "🎨 Creating banner images",`
- **See:** [chat.py docs](./chat_docs.md)

### `Ctrl`
- **Occurrences:** 1
- **Context:** `print("⚡️ Podcast Bot is running! Press Ctrl+C to stop.")`
- **See:** [chat.py docs](./chat_docs.md)

### `Currently`
- **Occurrences:** 4
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)

### `call`
- **Occurrences:** 2
- **Context:** `print(f"Session {session_id} is complete - prevented API call for: {user_input[:50]}...")`
- **See:** [chat.py docs](./chat_docs.md)

### `can`
- **Occurrences:** 2
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `certain`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `change`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `change_blocks`
- **Occurrences:** 2
- **Context:** `change_blocks = [`
- **See:** [chat.py docs](./chat_docs.md)

### `changes`
- **Occurrences:** 5
- **Context:** `"text": {"type": "plain_text", "text": "🔄 Request Changes"},`
- **See:** [chat.py docs](./chat_docs.md)

### `channel`
- **Occurrences:** 41
- **Context:** `return f"dm_{message['channel']}_{message['user']}"`
- **See:** [chat.py docs](./chat_docs.md)

### `channel_id`
- **Occurrences:** 26
- **Context:** `channel_id TEXT NOT NULL,`
- **See:** [chat.py docs](./chat_docs.md)

### `channel_type`
- **Occurrences:** 3
- **Context:** `channel_type = message.get("channel_type", "")`
- **See:** [chat.py docs](./chat_docs.md)

### `chat`
- **Occurrences:** 8
- **Context:** `async def chat(self, session_id: str, message: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `chat_postmessage`
- **Occurrences:** 18
- **Context:** `app.client.chat_postMessage(channel=channel_id, blocks=blocks, text=fallback_text)`
- **See:** [chat.py docs](./chat_docs.md)

### `chat_response`
- **Occurrences:** 14
- **Context:** `chat_response = await api_client.chat(session_id, message)`
- **See:** [chat.py docs](./chat_docs.md)

### `chat_update`
- **Occurrences:** 5
- **Context:** `client.chat_update(`
- **See:** [chat.py docs](./chat_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `error_msg = "🔌 Connection issue. Please check your connection and try again."`
- **See:** [chat.py docs](./chat_docs.md)

### `check_status`
- **Occurrences:** 3
- **Context:** `async def check_status(self, session_id: str, task_id=None):`
- **See:** [chat.py docs](./chat_docs.md)

### `checkboxes`
- **Occurrences:** 1
- **Context:** `"type": "checkboxes",`
- **See:** [chat.py docs](./chat_docs.md)

### `choose`
- **Occurrences:** 1
- **Context:** `"placeholder": {"type": "plain_text", "text": "Choose language"},`
- **See:** [chat.py docs](./chat_docs.md)

### `chunk`
- **Occurrences:** 5
- **Context:** `for i, chunk in enumerate(chunks):`
- **See:** [chat.py docs](./chat_docs.md)

### `chunks`
- **Occurrences:** 7
- **Context:** `chunks = [text[i : i + 3800] for i in range(0, len(text), 3800)]`
- **See:** [chat.py docs](./chat_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class PodcastAgentClient:`
- **See:** [chat.py docs](./chat_docs.md)

### `clean_text`
- **Occurrences:** 2
- **Context:** `def clean_text(text, bot_id):`
- **See:** [chat.py docs](./chat_docs.md)

### `click`
- **Occurrences:** 1
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `client`
- **Occurrences:** 32
- **Context:** `app.client.chat_postMessage(channel=channel_id, blocks=blocks, text=fallback_text)`
- **See:** [chat.py docs](./chat_docs.md)

### `clientsession`
- **Occurrences:** 3
- **Context:** `async with aiohttp.ClientSession(timeout=self.timeout) as session:`
- **See:** [chat.py docs](./chat_docs.md)

### `clienttimeout`
- **Occurrences:** 1
- **Context:** `self.timeout = aiohttp.ClientTimeout(total=30)`
- **See:** [chat.py docs](./chat_docs.md)

### `close`
- **Occurrences:** 6
- **Context:** `conn.close()`
- **See:** [chat.py docs](./chat_docs.md)

### `code`
- **Occurrences:** 4
- **Context:** `languages = state_data.get("available_languages", [{"code": "en", "name": "English"}])`
- **See:** [chat.py docs](./chat_docs.md)

### `commit`
- **Occurrences:** 3
- **Context:** `conn.commit()`
- **See:** [chat.py docs](./chat_docs.md)

### `complete`
- **Occurrences:** 8
- **Context:** `"text": f"*🎉 Podcast Complete!*\n{response_text}",`
- **See:** [chat.py docs](./chat_docs.md)

### `completed`
- **Occurrences:** 2
- **Context:** `response_text = status_response.get("response", "Task completed!")`
- **See:** [chat.py docs](./chat_docs.md)

### `completion`
- **Occurrences:** 1
- **Context:** `"All download links and assets were provided in the completion message above. "`
- **See:** [chat.py docs](./chat_docs.md)


## D

### `DEFAULT`
- **Occurrences:** 3
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [chat.py docs](./chat_docs.md)

### `Dict`
- **Occurrences:** 16
- **Context:** `from typing import Dict, List`
- **See:** [chat.py docs](./chat_docs.md)

### `Download`
- **Occurrences:** 6
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `data`
- **Occurrences:** 2
- **Context:** `print(f"Error converting script data to string: {e}")`
- **See:** [chat.py docs](./chat_docs.md)

### `datetime`
- **Occurrences:** 12
- **Context:** `from datetime import datetime`
- **See:** [chat.py docs](./chat_docs.md)

### `db.config`
- **Occurrences:** 1
- **Context:** `from db.config import get_slack_sessions_db_path`
- **See:** [chat.py docs](./chat_docs.md)

### `db_path`
- **Occurrences:** 6
- **Context:** `DB_PATH = get_slack_sessions_db_path()`
- **See:** [chat.py docs](./chat_docs.md)

### `def`
- **Occurrences:** 49
- **Context:** `def send_error_message(thread_key: str, error_message: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `default`
- **Occurrences:** 3
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [chat.py docs](./chat_docs.md)

### `del`
- **Occurrences:** 1
- **Context:** `del active_sessions[session_id]`
- **See:** [chat.py docs](./chat_docs.md)

### `describe`
- **Occurrences:** 1
- **Context:** `"text": "*🔄 Changes Requested*\n_Please describe what changes you'd like to make to the script._",`
- **See:** [chat.py docs](./chat_docs.md)

### `designs`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Generating professional banner designs"`
- **See:** [chat.py docs](./chat_docs.md)

### `detail`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `dialog`
- **Occurrences:** 11
- **Context:** `if section.get("dialog"):`
- **See:** [chat.py docs](./chat_docs.md)

### `dialog_count`
- **Occurrences:** 3
- **Context:** `dialog_count = 0`
- **See:** [chat.py docs](./chat_docs.md)

### `dialog_text`
- **Occurrences:** 4
- **Context:** `dialog_text = f"*{speaker}:* {text}\n\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `dialogue`
- **Occurrences:** 3
- **Context:** `header_text = f"*📝 Script Review*\n{response_text}\n\n*{title}*\nGenerated {section_count} sections ...`
- **See:** [chat.py docs](./chat_docs.md)

### `dict`
- **Occurrences:** 16
- **Context:** `from typing import Dict, List`
- **See:** [chat.py docs](./chat_docs.md)

### `display`
- **Occurrences:** 1
- **Context:** `return ["Error: Could not format script data for display."]`
- **See:** [chat.py docs](./chat_docs.md)

### `dm_`
- **Occurrences:** 13
- **Context:** `return f"dm_{message['channel']}_{message['user']}"`
- **See:** [chat.py docs](./chat_docs.md)

### `domain`
- **Occurrences:** 1
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [chat.py docs](./chat_docs.md)

### `download`
- **Occurrences:** 6
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `download_audio`
- **Occurrences:** 1
- **Context:** `"action_id": "download_audio",`
- **See:** [chat.py docs](./chat_docs.md)

### `download_final_audio`
- **Occurrences:** 1
- **Context:** `"action_id": "download_final_audio",`
- **See:** [chat.py docs](./chat_docs.md)

### `dumps`
- **Occurrences:** 1
- **Context:** `json_data = json.dumps(state_data)`
- **See:** [chat.py docs](./chat_docs.md)


## E

### `EXISTS`
- **Occurrences:** 2
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `Each`
- **Occurrences:** 1
- **Context:** `"• Each podcast needs a fresh conversation\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `English`
- **Occurrences:** 3
- **Context:** `languages = state_data.get("available_languages", [{"code": "en", "name": "English"}])`
- **See:** [chat.py docs](./chat_docs.md)

### `Error`
- **Occurrences:** 29
- **Context:** `print(f"Error for {thread_key}: {error_message}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Exception`
- **Occurrences:** 22
- **Context:** `except Exception as e:`
- **See:** [chat.py docs](./chat_docs.md)

### `each`
- **Occurrences:** 1
- **Context:** `"• Each podcast needs a fresh conversation\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `elapsed`
- **Occurrences:** 1
- **Context:** `f"🔄 Still processing {process_type}... ({poll_count * 3}s elapsed)",`
- **See:** [chat.py docs](./chat_docs.md)

### `elapsed_minutes`
- **Occurrences:** 2
- **Context:** `elapsed_minutes = (datetime.now() - start_time).total_seconds() / 60`
- **See:** [chat.py docs](./chat_docs.md)

### `elements`
- **Occurrences:** 13
- **Context:** `"elements": [`
- **See:** [chat.py docs](./chat_docs.md)

### `elif`
- **Occurrences:** 12
- **Context:** `elif state_data.get("show_script_for_confirmation") and state_data.get("generated_script"):`
- **See:** [chat.py docs](./chat_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `error_msg = "❌ Sorry, I encountered an error processing your request. Please try again."`
- **See:** [chat.py docs](./chat_docs.md)

### `engaging`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Crafting engaging dialogue and content structure"`
- **See:** [chat.py docs](./chat_docs.md)

### `english`
- **Occurrences:** 3
- **Context:** `languages = state_data.get("available_languages", [{"code": "en", "name": "English"}])`
- **See:** [chat.py docs](./chat_docs.md)

### `enumerate`
- **Occurrences:** 7
- **Context:** `for i, source in enumerate(sources[:10]):`
- **See:** [chat.py docs](./chat_docs.md)

### `environ`
- **Occurrences:** 3
- **Context:** `app = App(token=os.environ["SLACK_BOT_TOKEN"])`
- **See:** [chat.py docs](./chat_docs.md)

### `error`
- **Occurrences:** 29
- **Context:** `print(f"Error for {thread_key}: {error_message}")`
- **See:** [chat.py docs](./chat_docs.md)

### `error_message`
- **Occurrences:** 3
- **Context:** `def send_error_message(thread_key: str, error_message: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `error_msg`
- **Occurrences:** 5
- **Context:** `error_msg = "⏱️ Request timed out. The system might be busy. Please try again in a moment."`
- **See:** [chat.py docs](./chat_docs.md)

### `event`
- **Occurrences:** 6
- **Context:** `@app.event("app_mention")`
- **See:** [chat.py docs](./chat_docs.md)

### `example`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `except`
- **Occurrences:** 24
- **Context:** `except:`
- **See:** [chat.py docs](./chat_docs.md)

### `exception`
- **Occurrences:** 22
- **Context:** `except Exception as e:`
- **See:** [chat.py docs](./chat_docs.md)

### `exchanges`
- **Occurrences:** 1
- **Context:** `header_text = f"*📝 Script Review*\n{response_text}\n\n*{title}*\nGenerated {section_count} sections ...`
- **See:** [chat.py docs](./chat_docs.md)

### `execute`
- **Occurrences:** 6
- **Context:** `cursor.execute("""`
- **See:** [chat.py docs](./chat_docs.md)

### `executor`
- **Occurrences:** 10
- **Context:** `executor = ThreadPoolExecutor(max_workers=10)`
- **See:** [chat.py docs](./chat_docs.md)

### `existing`
- **Occurrences:** 1
- **Context:** `print(f"Replacing existing poll for session: {session_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `exists`
- **Occurrences:** 2
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `extend`
- **Occurrences:** 1
- **Context:** `blocks.extend(`
- **See:** [chat.py docs](./chat_docs.md)


## F

### `Finalizing`
- **Occurrences:** 2
- **Context:** `"text": f"_Approved at {datetime.now().strftime('%H:%M')} • Finalizing podcast..._",`
- **See:** [chat.py docs](./chat_docs.md)

### `Finding`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)

### `Found`
- **Occurrences:** 5
- **Context:** `"text": f"Found *{len(sources)}* sources. Select the ones you'd like to use for your podcast:",`
- **See:** [chat.py docs](./chat_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `"Interactive elements failed to load. Please continue with text responses.",`
- **See:** [chat.py docs](./chat_docs.md)

### `fallback_text`
- **Occurrences:** 3
- **Context:** `async def send_slack_blocks(thread_key: str, blocks: list, fallback_text: str = "Interactive element...`
- **See:** [chat.py docs](./chat_docs.md)

### `fetchone`
- **Occurrences:** 2
- **Context:** `result = cursor.fetchone()`
- **See:** [chat.py docs](./chat_docs.md)

### `file`
- **Occurrences:** 1
- **Context:** `completion_queries = ["download", "script", "audio", "banner", "share", "link", "asset", "file"]`
- **See:** [chat.py docs](./chat_docs.md)

### `final`
- **Occurrences:** 1
- **Context:** `asyncio.run(process_approval_action(body, "The audio sounds great! I'm happy with the final podcast....`
- **See:** [chat.py docs](./chat_docs.md)

### `finalized`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Audio Approved*\n_Audio has been approved and your podcast is being finalized._",`
- **See:** [chat.py docs](./chat_docs.md)

### `finalizing`
- **Occurrences:** 2
- **Context:** `"text": f"_Approved at {datetime.now().strftime('%H:%M')} • Finalizing podcast..._",`
- **See:** [chat.py docs](./chat_docs.md)

### `finally`
- **Occurrences:** 2
- **Context:** `finally:`
- **See:** [chat.py docs](./chat_docs.md)

### `find`
- **Occurrences:** 1
- **Context:** `"Please scroll up to find:\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `finding`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)

### `finished`
- **Occurrences:** 1
- **Context:** `"This podcast session has finished successfully. To create a new podcast:\n\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `first`
- **Occurrences:** 1
- **Context:** `"text": f"_Showing first 10 sources. {len(sources) - 10} more available._",`
- **See:** [chat.py docs](./chat_docs.md)

### `flow`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `return ["Error: Could not format script data for display."]`
- **See:** [chat.py docs](./chat_docs.md)

### `format_script_for_slack`
- **Occurrences:** 2
- **Context:** `def format_script_for_slack(script_data) -> List[str]:`
- **See:** [chat.py docs](./chat_docs.md)

### `format_script_for_slack_snippet`
- **Occurrences:** 2
- **Context:** `def format_script_for_slack_snippet(script_data) -> str:`
- **See:** [chat.py docs](./chat_docs.md)

### `formatted`
- **Occurrences:** 1
- **Context:** `return chunks if chunks else ["Script content could not be formatted."]`
- **See:** [chat.py docs](./chat_docs.md)

### `forward`
- **Occurrences:** 1
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `found`
- **Occurrences:** 5
- **Context:** `"text": f"Found *{len(sources)}* sources. Select the ones you'd like to use for your podcast:",`
- **See:** [chat.py docs](./chat_docs.md)

### `fresh`
- **Occurrences:** 2
- **Context:** `"To create a **new podcast**, please start a fresh chat with me. 🎙️"`
- **See:** [chat.py docs](./chat_docs.md)

### `full`
- **Occurrences:** 1
- **Context:** `"scraping": "📰 Gathering full content from sources",`
- **See:** [chat.py docs](./chat_docs.md)

### `full_audio_url`
- **Occurrences:** 6
- **Context:** `full_audio_url = f"{API_BASE_URL}/audio/{audio_url}" if audio_url else None`
- **See:** [chat.py docs](./chat_docs.md)

### `full_banner_url`
- **Occurrences:** 5
- **Context:** `full_banner_url = None`
- **See:** [chat.py docs](./chat_docs.md)

### `full_script_text`
- **Occurrences:** 5
- **Context:** `full_script_text = format_script_for_slack_snippet(script)`
- **See:** [chat.py docs](./chat_docs.md)

### `future`
- **Occurrences:** 5
- **Context:** `future = executor.submit(run)`
- **See:** [chat.py docs](./chat_docs.md)

### `futures`
- **Occurrences:** 1
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [chat.py docs](./chat_docs.md)


## G

### `Gathering`
- **Occurrences:** 1
- **Context:** `"scraping": "📰 Gathering full content from sources",`
- **See:** [chat.py docs](./chat_docs.md)

### `Generating`
- **Occurrences:** 5
- **Context:** `text="🔄 Script approved! Generating banner images...",`
- **See:** [chat.py docs](./chat_docs.md)

### `Great`
- **Occurrences:** 2
- **Context:** `"text": {"type": "plain_text", "text": "✅ Sounds Great!"},`
- **See:** [chat.py docs](./chat_docs.md)

### `gathering`
- **Occurrences:** 1
- **Context:** `"scraping": "📰 Gathering full content from sources",`
- **See:** [chat.py docs](./chat_docs.md)

### `generated`
- **Occurrences:** 2
- **Context:** `"text": f"_Showing 1 of {len(banner_images)} generated banners_",`
- **See:** [chat.py docs](./chat_docs.md)

### `generated_script`
- **Occurrences:** 4
- **Context:** `elif state_data.get("show_script_for_confirmation") and state_data.get("generated_script"):`
- **See:** [chat.py docs](./chat_docs.md)

### `generating`
- **Occurrences:** 5
- **Context:** `text="🔄 Script approved! Generating banner images...",`
- **See:** [chat.py docs](./chat_docs.md)

### `generation`
- **Occurrences:** 5
- **Context:** `"text": f"_Confirmed at {datetime.now().strftime('%H:%M')} • Processing script generation..._",`
- **See:** [chat.py docs](./chat_docs.md)

### `get`
- **Occurrences:** 74
- **Context:** `API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:7000")`
- **See:** [chat.py docs](./chat_docs.md)

### `get_or_create_session`
- **Occurrences:** 2
- **Context:** `async def get_or_create_session(thread_key: str, channel_id: str, user_id: str = None):`
- **See:** [chat.py docs](./chat_docs.md)

### `get_session_info`
- **Occurrences:** 8
- **Context:** `def get_session_info(thread_key: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `get_session_state`
- **Occurrences:** 3
- **Context:** `def get_session_state(session_id: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `get_slack_sessions_db_path`
- **Occurrences:** 2
- **Context:** `from db.config import get_slack_sessions_db_path`
- **See:** [chat.py docs](./chat_docs.md)

### `get_thread_key`
- **Occurrences:** 2
- **Context:** `def get_thread_key(message, is_dm=False):`
- **See:** [chat.py docs](./chat_docs.md)

### `good`
- **Occurrences:** 2
- **Context:** `asyncio.run(process_approval_action(body, "I approve this script. It looks good!"))`
- **See:** [chat.py docs](./chat_docs.md)

### `great`
- **Occurrences:** 2
- **Context:** `"text": {"type": "plain_text", "text": "✅ Sounds Great!"},`
- **See:** [chat.py docs](./chat_docs.md)


## H

### `handle_app_mention`
- **Occurrences:** 1
- **Context:** `def handle_app_mention(event, say, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_approve_audio`
- **Occurrences:** 1
- **Context:** `def handle_approve_audio(ack, body, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_approve_banner`
- **Occurrences:** 1
- **Context:** `def handle_approve_banner(ack, body, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_approve_script`
- **Occurrences:** 1
- **Context:** `def handle_approve_script(ack, body, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_async`
- **Occurrences:** 4
- **Context:** `def handle_async():`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_confirm_sources`
- **Occurrences:** 1
- **Context:** `def handle_confirm_sources(ack, body, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_language_selection`
- **Occurrences:** 1
- **Context:** `def handle_language_selection(ack, body, logger):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_message`
- **Occurrences:** 1
- **Context:** `def handle_message(message, say, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_new_podcast`
- **Occurrences:** 1
- **Context:** `def handle_new_podcast(ack, body, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_request_script_changes`
- **Occurrences:** 1
- **Context:** `def handle_request_script_changes(ack, body, client):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_source_selection`
- **Occurrences:** 1
- **Context:** `def handle_source_selection(ack, body, logger):`
- **See:** [chat.py docs](./chat_docs.md)

### `handle_user_message`
- **Occurrences:** 3
- **Context:** `asyncio.run(handle_user_message(thread_key, user_input, say, channel_id, user_id, is_mention=True))`
- **See:** [chat.py docs](./chat_docs.md)

### `handler`
- **Occurrences:** 2
- **Context:** `handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])`
- **See:** [chat.py docs](./chat_docs.md)

### `handling`
- **Occurrences:** 1
- **Context:** `print(f"Error handling message: {e}")`
- **See:** [chat.py docs](./chat_docs.md)

### `happy`
- **Occurrences:** 1
- **Context:** `asyncio.run(process_approval_action(body, "The audio sounds great! I'm happy with the final podcast....`
- **See:** [chat.py docs](./chat_docs.md)

### `has`
- **Occurrences:** 7
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `have`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Selection Confirmed*\n_Your preferences have been saved and processing has started._",`
- **See:** [chat.py docs](./chat_docs.md)

### `header_text`
- **Occurrences:** 2
- **Context:** `header_text = f"*📝 Script Review*\n{response_text}\n\n*{title}*\nGenerated {section_count} sections ...`
- **See:** [chat.py docs](./chat_docs.md)

### `help`
- **Occurrences:** 1
- **Context:** `text="🎙️ *Welcome to AI Podcast Studio!*\n\nI'll help you create a professional podcast from your tr...`
- **See:** [chat.py docs](./chat_docs.md)

### `high`
- **Occurrences:** 2
- **Context:** `f"_Please wait while I complete this step. This can take several minutes for high-quality results._"`
- **See:** [chat.py docs](./chat_docs.md)

### `http`
- **Occurrences:** 1
- **Context:** `API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:7000")`
- **See:** [chat.py docs](./chat_docs.md)

### `https`
- **Occurrences:** 2
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)


## I

### `INSERT`
- **Occurrences:** 2
- **Context:** `"INSERT OR REPLACE INTO thread_sessions (thread_key, session_id, channel_id, user_id, updated_at) VA...`
- **See:** [chat.py docs](./chat_docs.md)

### `INTO`
- **Occurrences:** 2
- **Context:** `"INSERT OR REPLACE INTO thread_sessions (thread_key, session_id, channel_id, user_id, updated_at) VA...`
- **See:** [chat.py docs](./chat_docs.md)

### `Interactive`
- **Occurrences:** 4
- **Context:** `async def send_slack_blocks(thread_key: str, blocks: list, fallback_text: str = "Interactive element...`
- **See:** [chat.py docs](./chat_docs.md)

### `idx`
- **Occurrences:** 2
- **Context:** `for i, (idx, title) in enumerate(zip(selected_sources, selected_source_titles)):`
- **See:** [chat.py docs](./chat_docs.md)

### `image`
- **Occurrences:** 4
- **Context:** `blocks.append({"type": "image", "image_url": image_url, "alt_text": "Podcast Banner"})`
- **See:** [chat.py docs](./chat_docs.md)

### `image_url`
- **Occurrences:** 7
- **Context:** `image_url = None`
- **See:** [chat.py docs](./chat_docs.md)

### `images`
- **Occurrences:** 5
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `info`
- **Occurrences:** 2
- **Context:** `print(f"No session info found for thread: {thread_key}")`
- **See:** [chat.py docs](./chat_docs.md)

### `init_db`
- **Occurrences:** 2
- **Context:** `def init_db():`
- **See:** [chat.py docs](./chat_docs.md)

### `initial_option`
- **Occurrences:** 1
- **Context:** `"initial_option": language_options[0] if language_options else None,`
- **See:** [chat.py docs](./chat_docs.md)

### `initial_options`
- **Occurrences:** 1
- **Context:** `"initial_options": source_options,`
- **See:** [chat.py docs](./chat_docs.md)

### `insert`
- **Occurrences:** 2
- **Context:** `"INSERT OR REPLACE INTO thread_sessions (thread_key, session_id, channel_id, user_id, updated_at) VA...`
- **See:** [chat.py docs](./chat_docs.md)

### `int`
- **Occurrences:** 2
- **Context:** `selected_sources = [int(opt["value"]) for opt in source_data["selected_options"]]`
- **See:** [chat.py docs](./chat_docs.md)

### `interactive`
- **Occurrences:** 4
- **Context:** `async def send_slack_blocks(thread_key: str, blocks: list, fallback_text: str = "Interactive element...`
- **See:** [chat.py docs](./chat_docs.md)

### `into`
- **Occurrences:** 2
- **Context:** `"INSERT OR REPLACE INTO thread_sessions (thread_key, session_id, channel_id, user_id, updated_at) VA...`
- **See:** [chat.py docs](./chat_docs.md)

### `is_asset_query`
- **Occurrences:** 2
- **Context:** `is_asset_query = any(query in user_input.lower() for query in completion_queries)`
- **See:** [chat.py docs](./chat_docs.md)

### `is_dm`
- **Occurrences:** 12
- **Context:** `def get_thread_key(message, is_dm=False):`
- **See:** [chat.py docs](./chat_docs.md)

### `is_mention`
- **Occurrences:** 7
- **Context:** `asyncio.run(handle_user_message(thread_key, user_input, say, channel_id, user_id, is_mention=True))`
- **See:** [chat.py docs](./chat_docs.md)

### `is_processing`
- **Occurrences:** 4
- **Context:** `if not status_response.get("is_processing", True):`
- **See:** [chat.py docs](./chat_docs.md)

### `isinstance`
- **Occurrences:** 11
- **Context:** `if isinstance(state_data, str):`
- **See:** [chat.py docs](./chat_docs.md)

### `isoformat`
- **Occurrences:** 2
- **Context:** `(thread_key, session_id, channel_id, user_id, datetime.now().isoformat()),`
- **See:** [chat.py docs](./chat_docs.md)

### `issue`
- **Occurrences:** 1
- **Context:** `error_msg = "🔌 Connection issue. Please check your connection and try again."`
- **See:** [chat.py docs](./chat_docs.md)


## J

### `JSONDecodeError`
- **Occurrences:** 1
- **Context:** `except (json.JSONDecodeError, TypeError):`
- **See:** [chat.py docs](./chat_docs.md)

### `join`
- **Occurrences:** 2
- **Context:** `return "\n".join(lines)`
- **See:** [chat.py docs](./chat_docs.md)

### `json`
- **Occurrences:** 12
- **Context:** `import json`
- **See:** [chat.py docs](./chat_docs.md)

### `json_data`
- **Occurrences:** 3
- **Context:** `json_data = state_data`
- **See:** [chat.py docs](./chat_docs.md)

### `jsondecodeerror`
- **Occurrences:** 1
- **Context:** `except (json.JSONDecodeError, TypeError):`
- **See:** [chat.py docs](./chat_docs.md)


## K

### `KEY`
- **Occurrences:** 2
- **Context:** `thread_key TEXT PRIMARY KEY,`
- **See:** [chat.py docs](./chat_docs.md)

### `key`
- **Occurrences:** 2
- **Context:** `thread_key TEXT PRIMARY KEY,`
- **See:** [chat.py docs](./chat_docs.md)


## L

### `Language`
- **Occurrences:** 3
- **Context:** `"text": {"type": "mrkdwn", "text": "*Select Language:*"},`
- **See:** [chat.py docs](./chat_docs.md)

### `List`
- **Occurrences:** 3
- **Context:** `from typing import Dict, List`
- **See:** [chat.py docs](./chat_docs.md)

### `Looking`
- **Occurrences:** 1
- **Context:** `"💡 *Looking for your podcast assets?*\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `lang`
- **Occurrences:** 6
- **Context:** `for lang in languages:`
- **See:** [chat.py docs](./chat_docs.md)

### `lang_data`
- **Occurrences:** 4
- **Context:** `lang_data = values["language_selection_block"]["language_selection"]`
- **See:** [chat.py docs](./chat_docs.md)

### `language`
- **Occurrences:** 3
- **Context:** `"text": {"type": "mrkdwn", "text": "*Select Language:*"},`
- **See:** [chat.py docs](./chat_docs.md)

### `language_name`
- **Occurrences:** 6
- **Context:** `language_name = next(`
- **See:** [chat.py docs](./chat_docs.md)

### `language_options`
- **Occurrences:** 5
- **Context:** `language_options = []`
- **See:** [chat.py docs](./chat_docs.md)

### `language_selection`
- **Occurrences:** 4
- **Context:** `"action_id": "language_selection",`
- **See:** [chat.py docs](./chat_docs.md)

### `language_selection_block`
- **Occurrences:** 4
- **Context:** `"block_id": "language_selection_block",`
- **See:** [chat.py docs](./chat_docs.md)

### `languages`
- **Occurrences:** 4
- **Context:** `languages = state_data.get("available_languages", [{"code": "en", "name": "English"}])`
- **See:** [chat.py docs](./chat_docs.md)

### `len`
- **Occurrences:** 26
- **Context:** `if len(title) > 70:`
- **See:** [chat.py docs](./chat_docs.md)

### `like`
- **Occurrences:** 4
- **Context:** `"text": f"Found *{len(sources)}* sources. Select the ones you'd like to use for your podcast:",`
- **See:** [chat.py docs](./chat_docs.md)

### `lines`
- **Occurrences:** 15
- **Context:** `lines = []`
- **See:** [chat.py docs](./chat_docs.md)

### `link`
- **Occurrences:** 3
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `links`
- **Occurrences:** 1
- **Context:** `"All download links and assets were provided in the completion message above. "`
- **See:** [chat.py docs](./chat_docs.md)

### `list`
- **Occurrences:** 3
- **Context:** `from typing import Dict, List`
- **See:** [chat.py docs](./chat_docs.md)

### `listen`
- **Occurrences:** 1
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `"Interactive elements failed to load. Please continue with text responses.",`
- **See:** [chat.py docs](./chat_docs.md)

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [chat.py docs](./chat_docs.md)

### `loaded`
- **Occurrences:** 1
- **Context:** `async def send_slack_blocks(thread_key: str, blocks: list, fallback_text: str = "Interactive element...`
- **See:** [chat.py docs](./chat_docs.md)

### `loads`
- **Occurrences:** 3
- **Context:** `return json.loads(result[0])`
- **See:** [chat.py docs](./chat_docs.md)

### `local`
- **Occurrences:** 3
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `localhost`
- **Occurrences:** 1
- **Context:** `API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:7000")`
- **See:** [chat.py docs](./chat_docs.md)

### `logger`
- **Occurrences:** 2
- **Context:** `def handle_source_selection(ack, body, logger):`
- **See:** [chat.py docs](./chat_docs.md)

### `looking`
- **Occurrences:** 1
- **Context:** `"💡 *Looking for your podcast assets?*\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `looks`
- **Occurrences:** 2
- **Context:** `asyncio.run(process_approval_action(body, "I approve this script. It looks good!"))`
- **See:** [chat.py docs](./chat_docs.md)

### `loop`
- **Occurrences:** 4
- **Context:** `loop = asyncio.new_event_loop()`
- **See:** [chat.py docs](./chat_docs.md)

### `lower`
- **Occurrences:** 3
- **Context:** `is_asset_query = any(query in user_input.lower() for query in completion_queries)`
- **See:** [chat.py docs](./chat_docs.md)


## M

### `Modify`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `make`
- **Occurrences:** 2
- **Context:** `"text": "*🔄 Changes Requested*\n_Please describe what changes you'd like to make to the script._",`
- **See:** [chat.py docs](./chat_docs.md)

### `max_polls`
- **Occurrences:** 2
- **Context:** `max_polls = 60`
- **See:** [chat.py docs](./chat_docs.md)

### `max_workers`
- **Occurrences:** 1
- **Context:** `executor = ThreadPoolExecutor(max_workers=10)`
- **See:** [chat.py docs](./chat_docs.md)

### `may`
- **Occurrences:** 1
- **Context:** `processing_msg = "🔄 Processing your request... This may take a moment."`
- **See:** [chat.py docs](./chat_docs.md)

### `message`
- **Occurrences:** 40
- **Context:** `async def chat(self, session_id: str, message: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `might`
- **Occurrences:** 1
- **Context:** `error_msg = "⏱️ Request timed out. The system might be busy. Please try again in a moment."`
- **See:** [chat.py docs](./chat_docs.md)

### `minutes`
- **Occurrences:** 2
- **Context:** `f"⏱️ Running for {elapsed_minutes:.1f} minutes\n\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `modify`
- **Occurrences:** 1
- **Context:** `text="What specific changes would you like me to make to the script? For example:\n• Adjust the tone...`
- **See:** [chat.py docs](./chat_docs.md)

### `moment`
- **Occurrences:** 2
- **Context:** `processing_msg = "🔄 Processing your request... This may take a moment."`
- **See:** [chat.py docs](./chat_docs.md)

### `more`
- **Occurrences:** 3
- **Context:** `"text": f"_Showing first 10 sources. {len(sources) - 10} more available._",`
- **See:** [chat.py docs](./chat_docs.md)

### `mrkdwn`
- **Occurrences:** 24
- **Context:** `"type": "mrkdwn",`
- **See:** [chat.py docs](./chat_docs.md)

### `multiple`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)


## N

### `NOT`
- **Occurrences:** 35
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `New`
- **Occurrences:** 10
- **Context:** `print(f"Created new session: {session_id} for thread: {thread_key}")`
- **See:** [chat.py docs](./chat_docs.md)

### `n_audio`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Audio Approved*\n_Audio has been approved and your podcast is being finalized._",`
- **See:** [chat.py docs](./chat_docs.md)

### `n_banner`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Banner Approved*\n_Banner has been approved and audio generation is starting._",`
- **See:** [chat.py docs](./chat_docs.md)

### `n_generating`
- **Occurrences:** 1
- **Context:** `text=f"🔄 Processing your selection: {message}\n\n_Generating podcast script..._",`
- **See:** [chat.py docs](./chat_docs.md)

### `n_note`
- **Occurrences:** 1
- **Context:** `"text": "Your podcast audio has been generated! 🎧\n\n_Note: Click the download link to listen to you...`
- **See:** [chat.py docs](./chat_docs.md)

### `n_please`
- **Occurrences:** 1
- **Context:** `"text": "*🔄 Changes Requested*\n_Please describe what changes you'd like to make to the script._",`
- **See:** [chat.py docs](./chat_docs.md)

### `n_script`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Script Approved*\n_Script has been approved and banner generation is starting._",`
- **See:** [chat.py docs](./chat_docs.md)

### `n_your`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Selection Confirmed*\n_Your preferences have been saved and processing has started._",`
- **See:** [chat.py docs](./chat_docs.md)

### `name`
- **Occurrences:** 4
- **Context:** `languages = state_data.get("available_languages", [{"code": "en", "name": "English"}])`
- **See:** [chat.py docs](./chat_docs.md)

### `narration`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Creating high-quality voice narration"`
- **See:** [chat.py docs](./chat_docs.md)

### `needs`
- **Occurrences:** 1
- **Context:** `"• Each podcast needs a fresh conversation\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `new`
- **Occurrences:** 10
- **Context:** `print(f"Created new session: {session_id} for thread: {thread_key}")`
- **See:** [chat.py docs](./chat_docs.md)

### `new_`
- **Occurrences:** 1
- **Context:** `new_thread_key = f"new_{channel_id}_{user_id}_{int(time.time())}"`
- **See:** [chat.py docs](./chat_docs.md)

### `new_event_loop`
- **Occurrences:** 1
- **Context:** `loop = asyncio.new_event_loop()`
- **See:** [chat.py docs](./chat_docs.md)

### `new_podcast`
- **Occurrences:** 2
- **Context:** `"action_id": "new_podcast",`
- **See:** [chat.py docs](./chat_docs.md)

### `new_thread_key`
- **Occurrences:** 2
- **Context:** `new_thread_key = f"new_{channel_id}_{user_id}_{int(time.time())}"`
- **See:** [chat.py docs](./chat_docs.md)

### `next`
- **Occurrences:** 3
- **Context:** `language_name = next(`
- **See:** [chat.py docs](./chat_docs.md)

### `nfull`
- **Occurrences:** 1
- **Context:** `full_script_text = full_script_text[:2400] + "\n\n... (script continues)\n\nFull script will be avai...`
- **See:** [chat.py docs](./chat_docs.md)

### `ngenerated`
- **Occurrences:** 1
- **Context:** `header_text = f"*📝 Script Review*\n{response_text}\n\n*{title}*\nGenerated {section_count} sections ...`
- **See:** [chat.py docs](./chat_docs.md)

### `ngrok`
- **Occurrences:** 2
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `not`
- **Occurrences:** 35
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `now`
- **Occurrences:** 10
- **Context:** `(thread_key, session_id, channel_id, user_id, datetime.now().isoformat()),`
- **See:** [chat.py docs](./chat_docs.md)

### `nyour`
- **Occurrences:** 1
- **Context:** `"text": f"*{podcast_title}*\n\nYour podcast has been successfully created with all assets! 🎊",`
- **See:** [chat.py docs](./chat_docs.md)


## O

### `old_thread_key`
- **Occurrences:** 1
- **Context:** `old_thread_key = body["actions"][0]["value"]`
- **See:** [chat.py docs](./chat_docs.md)

### `ones`
- **Occurrences:** 1
- **Context:** `"text": f"Found *{len(sources)}* sources. Select the ones you'd like to use for your podcast:",`
- **See:** [chat.py docs](./chat_docs.md)

### `opt`
- **Occurrences:** 2
- **Context:** `selected_sources = [int(opt["value"]) for opt in source_data["selected_options"]]`
- **See:** [chat.py docs](./chat_docs.md)

### `options`
- **Occurrences:** 2
- **Context:** `"options": source_options,`
- **See:** [chat.py docs](./chat_docs.md)

### `out`
- **Occurrences:** 1
- **Context:** `error_msg = "⏱️ Request timed out. The system might be busy. Please try again in a moment."`
- **See:** [chat.py docs](./chat_docs.md)


## P

### `PODCAST`
- **Occurrences:** 44
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `PRIMARY`
- **Occurrences:** 7
- **Context:** `thread_key TEXT PRIMARY KEY,`
- **See:** [chat.py docs](./chat_docs.md)

### `Please`
- **Occurrences:** 12
- **Context:** `"❌ Something went wrong while processing your request. Please try again.",`
- **See:** [chat.py docs](./chat_docs.md)

### `Podcast`
- **Occurrences:** 44
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `PodcastAgentClient`
- **Occurrences:** 2
- **Context:** `class PodcastAgentClient:`
- **See:** [chat.py docs](./chat_docs.md)

### `Polling`
- **Occurrences:** 2
- **Context:** `print(f"Starting polling for session: {session_id}, task: {task_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Press`
- **Occurrences:** 1
- **Context:** `print("⚡️ Podcast Bot is running! Press Ctrl+C to stop.")`
- **See:** [chat.py docs](./chat_docs.md)

### `Processing`
- **Occurrences:** 19
- **Context:** `f"🔄 Still processing {process_type}... ({poll_count * 3}s elapsed)",`
- **See:** [chat.py docs](./chat_docs.md)

### `parsed_data`
- **Occurrences:** 3
- **Context:** `parsed_data = json.loads(script_data)`
- **See:** [chat.py docs](./chat_docs.md)

### `parsing`
- **Occurrences:** 1
- **Context:** `print(f"Error parsing session state: {e}")`
- **See:** [chat.py docs](./chat_docs.md)

### `pass`
- **Occurrences:** 1
- **Context:** `pass`
- **See:** [chat.py docs](./chat_docs.md)

### `payload`
- **Occurrences:** 7
- **Context:** `payload = {"session_id": session_id} if session_id else {}`
- **See:** [chat.py docs](./chat_docs.md)

### `placeholder`
- **Occurrences:** 1
- **Context:** `"placeholder": {"type": "plain_text", "text": "Choose language"},`
- **See:** [chat.py docs](./chat_docs.md)

### `plain_text`
- **Occurrences:** 11
- **Context:** `"text": {"type": "plain_text", "text": f"{i + 1}. {title}"},`
- **See:** [chat.py docs](./chat_docs.md)

### `platforms`
- **Occurrences:** 1
- **Context:** `progress_message += "\n\n💡 *Currently:* Finding the best sources across multiple platforms"`
- **See:** [chat.py docs](./chat_docs.md)

### `please`
- **Occurrences:** 12
- **Context:** `"❌ Something went wrong while processing your request. Please try again.",`
- **See:** [chat.py docs](./chat_docs.md)

### `podcast`
- **Occurrences:** 44
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `podcast_generated`
- **Occurrences:** 2
- **Context:** `elif state_data.get("podcast_generated"):`
- **See:** [chat.py docs](./chat_docs.md)

### `podcast_id`
- **Occurrences:** 3
- **Context:** `podcast_id = session_state.get("podcast_id", "")`
- **See:** [chat.py docs](./chat_docs.md)

### `podcast_img`
- **Occurrences:** 4
- **Context:** `image_url = f"{API_BASE_URL}/podcast_img/{banner_images[0]}"`
- **See:** [chat.py docs](./chat_docs.md)

### `podcast_info`
- **Occurrences:** 1
- **Context:** `podcast_title = state_data.get("podcast_info", {}).get("topic", "Your Podcast")`
- **See:** [chat.py docs](./chat_docs.md)

### `podcast_title`
- **Occurrences:** 8
- **Context:** `podcast_title = script.get("title") if isinstance(script, dict) else None`
- **See:** [chat.py docs](./chat_docs.md)

### `podcastagentclient`
- **Occurrences:** 2
- **Context:** `class PodcastAgentClient:`
- **See:** [chat.py docs](./chat_docs.md)

### `poll`
- **Occurrences:** 1
- **Context:** `print(f"Replacing existing poll for session: {session_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `poll_count`
- **Occurrences:** 6
- **Context:** `poll_count = 0`
- **See:** [chat.py docs](./chat_docs.md)

### `poll_for_completion`
- **Occurrences:** 2
- **Context:** `async def poll_for_completion(session_id: str, thread_key: str, task_id=None):`
- **See:** [chat.py docs](./chat_docs.md)

### `polling`
- **Occurrences:** 2
- **Context:** `print(f"Starting polling for session: {session_id}, task: {task_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `port`
- **Occurrences:** 1
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `post`
- **Occurrences:** 3
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `preferences`
- **Occurrences:** 1
- **Context:** `"text": "*✅ Selection Confirmed*\n_Your preferences have been saved and processing has started._",`
- **See:** [chat.py docs](./chat_docs.md)

### `press`
- **Occurrences:** 1
- **Context:** `print("⚡️ Podcast Bot is running! Press Ctrl+C to stop.")`
- **See:** [chat.py docs](./chat_docs.md)

### `prevented`
- **Occurrences:** 2
- **Context:** `print(f"Session {session_id} is complete - prevented API call for: {user_input[:50]}...")`
- **See:** [chat.py docs](./chat_docs.md)

### `primary`
- **Occurrences:** 7
- **Context:** `thread_key TEXT PRIMARY KEY,`
- **See:** [chat.py docs](./chat_docs.md)

### `print`
- **Occurrences:** 37
- **Context:** `print(f"Error for {thread_key}: {error_message}")`
- **See:** [chat.py docs](./chat_docs.md)

### `process_approval`
- **Occurrences:** 6
- **Context:** `def process_approval():`
- **See:** [chat.py docs](./chat_docs.md)

### `process_approval_action`
- **Occurrences:** 4
- **Context:** `asyncio.run(process_approval_action(body, "I approve this script. It looks good!"))`
- **See:** [chat.py docs](./chat_docs.md)

### `process_confirmation`
- **Occurrences:** 2
- **Context:** `def process_confirmation():`
- **See:** [chat.py docs](./chat_docs.md)

### `process_request`
- **Occurrences:** 2
- **Context:** `def process_request():`
- **See:** [chat.py docs](./chat_docs.md)

### `process_source_confirmation`
- **Occurrences:** 2
- **Context:** `asyncio.run(process_source_confirmation(thread_key, message))`
- **See:** [chat.py docs](./chat_docs.md)

### `process_type`
- **Occurrences:** 6
- **Context:** `process_type = status_response.get("process_type", "request")`
- **See:** [chat.py docs](./chat_docs.md)

### `processed`
- **Occurrences:** 1
- **Context:** `response_text = chat_response.get("response", "Selection processed!")`
- **See:** [chat.py docs](./chat_docs.md)

### `processing`
- **Occurrences:** 19
- **Context:** `f"🔄 Still processing {process_type}... ({poll_count * 3}s elapsed)",`
- **See:** [chat.py docs](./chat_docs.md)

### `processing_msg`
- **Occurrences:** 3
- **Context:** `processing_msg = "🔄 Processing your request... This may take a moment."`
- **See:** [chat.py docs](./chat_docs.md)

### `professional`
- **Occurrences:** 2
- **Context:** `text="🎙️ *Welcome to AI Podcast Studio!*\n\nI'll help you create a professional podcast from your tr...`
- **See:** [chat.py docs](./chat_docs.md)

### `progress_message`
- **Occurrences:** 7
- **Context:** `progress_message = (`
- **See:** [chat.py docs](./chat_docs.md)

### `proper`
- **Occurrences:** 1
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `"All download links and assets were provided in the completion message above. "`
- **See:** [chat.py docs](./chat_docs.md)


## Q

### `quality`
- **Occurrences:** 2
- **Context:** `f"_Please wait while I complete this step. This can take several minutes for high-quality results._"`
- **See:** [chat.py docs](./chat_docs.md)

### `query`
- **Occurrences:** 2
- **Context:** `is_asset_query = any(query in user_input.lower() for query in completion_queries)`
- **See:** [chat.py docs](./chat_docs.md)


## R

### `REPLACE`
- **Occurrences:** 3
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `Ready`
- **Occurrences:** 1
- **Context:** `"Ready to create another amazing podcast? 🎙️✨"`
- **See:** [chat.py docs](./chat_docs.md)

### `Replacing`
- **Occurrences:** 1
- **Context:** `print(f"Replacing existing poll for session: {session_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Request`
- **Occurrences:** 7
- **Context:** `process_type = status_response.get("process_type", "request")`
- **See:** [chat.py docs](./chat_docs.md)

### `Requested`
- **Occurrences:** 2
- **Context:** `"text": "*🔄 Changes Requested*\n_Please describe what changes you'd like to make to the script._",`
- **See:** [chat.py docs](./chat_docs.md)

### `Review`
- **Occurrences:** 6
- **Context:** `header_text = f"*📝 Script Review*\n{response_text}\n\n*{title}*\nGenerated {section_count} sections ...`
- **See:** [chat.py docs](./chat_docs.md)

### `Running`
- **Occurrences:** 2
- **Context:** `f"⏱️ Running for {elapsed_minutes:.1f} minutes\n\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `raise`
- **Occurrences:** 3
- **Context:** `raise`
- **See:** [chat.py docs](./chat_docs.md)

### `raise_for_status`
- **Occurrences:** 3
- **Context:** `resp.raise_for_status()`
- **See:** [chat.py docs](./chat_docs.md)

### `range`
- **Occurrences:** 4
- **Context:** `chunks = [text[i : i + 3800] for i in range(0, len(text), 3800)]`
- **See:** [chat.py docs](./chat_docs.md)

### `ready`
- **Occurrences:** 1
- **Context:** `"Ready to create another amazing podcast? 🎙️✨"`
- **See:** [chat.py docs](./chat_docs.md)

### `relevant`
- **Occurrences:** 1
- **Context:** `"search": "🔍 Searching for relevant sources",`
- **See:** [chat.py docs](./chat_docs.md)

### `remain`
- **Occurrences:** 1
- **Context:** `"• Your completed podcast assets remain available above\n\n"`
- **See:** [chat.py docs](./chat_docs.md)

### `remaining`
- **Occurrences:** 2
- **Context:** `remaining = len(selected_sources) - 3`
- **See:** [chat.py docs](./chat_docs.md)

### `replace`
- **Occurrences:** 3
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `replacing`
- **Occurrences:** 1
- **Context:** `print(f"Replacing existing poll for session: {session_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `request`
- **Occurrences:** 7
- **Context:** `process_type = status_response.get("process_type", "request")`
- **See:** [chat.py docs](./chat_docs.md)

### `request_script_changes`
- **Occurrences:** 3
- **Context:** `"action_id": "request_script_changes",`
- **See:** [chat.py docs](./chat_docs.md)

### `requested`
- **Occurrences:** 2
- **Context:** `"text": "*🔄 Changes Requested*\n_Please describe what changes you'd like to make to the script._",`
- **See:** [chat.py docs](./chat_docs.md)

### `resp`
- **Occurrences:** 9
- **Context:** `async with session.post(f"{self.base_url}/api/podcast-agent/session", json=payload) as resp:`
- **See:** [chat.py docs](./chat_docs.md)

### `response`
- **Occurrences:** 7
- **Context:** `response = await api_client.create_session(thread_key)`
- **See:** [chat.py docs](./chat_docs.md)


## S

### `SECTION`
- **Occurrences:** 34
- **Context:** `"type": "section",`
- **See:** [chat.py docs](./chat_docs.md)

### `SELECT`
- **Occurrences:** 5
- **Context:** `"SELECT session_id, channel_id, user_id FROM thread_sessions WHERE thread_key = ?",`
- **See:** [chat.py docs](./chat_docs.md)

### `SPEAKER`
- **Occurrences:** 9
- **Context:** `speaker = dialog.get("speaker", "SPEAKER")`
- **See:** [chat.py docs](./chat_docs.md)

### `Script`
- **Occurrences:** 43
- **Context:** `title = script_data.get("title", "Podcast Script")`
- **See:** [chat.py docs](./chat_docs.md)

### `Searching`
- **Occurrences:** 1
- **Context:** `"search": "🔍 Searching for relevant sources",`
- **See:** [chat.py docs](./chat_docs.md)

### `Section`
- **Occurrences:** 34
- **Context:** `"type": "section",`
- **See:** [chat.py docs](./chat_docs.md)

### `Select`
- **Occurrences:** 5
- **Context:** `"SELECT session_id, channel_id, user_id FROM thread_sessions WHERE thread_key = ?",`
- **See:** [chat.py docs](./chat_docs.md)

### `Selected`
- **Occurrences:** 3
- **Context:** `message = f"I've selected sources {', '.join(source_indices)} and I want the podcast in {language_na...`
- **See:** [chat.py docs](./chat_docs.md)

### `Selection`
- **Occurrences:** 9
- **Context:** `"text": f"*📋 Source Selection*\n{response_text}",`
- **See:** [chat.py docs](./chat_docs.md)

### `Sent`
- **Occurrences:** 2
- **Context:** `print(f"Sent interactive blocks to {thread_key}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Session`
- **Occurrences:** 19
- **Context:** `async with aiohttp.ClientSession(timeout=self.timeout) as session:`
- **See:** [chat.py docs](./chat_docs.md)

### `Slack`
- **Occurrences:** 3
- **Context:** `# local url works but banner images won't work in slack unless it's https with proper domain`
- **See:** [chat.py docs](./chat_docs.md)

### `SocketModeHandler`
- **Occurrences:** 2
- **Context:** `from slack_bolt.adapter.socket_mode import SocketModeHandler`
- **See:** [chat.py docs](./chat_docs.md)

### `Something`
- **Occurrences:** 1
- **Context:** `"❌ Something went wrong while processing your request. Please try again.",`
- **See:** [chat.py docs](./chat_docs.md)

### `Sorry`
- **Occurrences:** 1
- **Context:** `error_msg = "❌ Sorry, I encountered an error processing your request. Please try again."`
- **See:** [chat.py docs](./chat_docs.md)

### `Sounds`
- **Occurrences:** 2
- **Context:** `"text": {"type": "plain_text", "text": "✅ Sounds Great!"},`
- **See:** [chat.py docs](./chat_docs.md)

### `Source`
- **Occurrences:** 10
- **Context:** `for i, source in enumerate(sources[:10]):`
- **See:** [chat.py docs](./chat_docs.md)

### `Sources`
- **Occurrences:** 22
- **Context:** `sources = state_data.get("search_results", [])`
- **See:** [chat.py docs](./chat_docs.md)

### `Speaker`
- **Occurrences:** 9
- **Context:** `speaker = dialog.get("speaker", "SPEAKER")`
- **See:** [chat.py docs](./chat_docs.md)

### `Start`
- **Occurrences:** 4
- **Context:** `text="❌ Session not found. Please start a new conversation.",`
- **See:** [chat.py docs](./chat_docs.md)

### `Started`
- **Occurrences:** 2
- **Context:** `"text": "*✅ Selection Confirmed*\n_Your preferences have been saved and processing has started._",`
- **See:** [chat.py docs](./chat_docs.md)

### `Starting`
- **Occurrences:** 5
- **Context:** `print(f"Starting polling for session: {session_id}, task: {task_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `Still`
- **Occurrences:** 2
- **Context:** `f"🔄 Still processing {process_type}... ({poll_count * 3}s elapsed)",`
- **See:** [chat.py docs](./chat_docs.md)

### `Studio`
- **Occurrences:** 1
- **Context:** `text="🎙️ *Welcome to AI Podcast Studio!*\n\nI'll help you create a professional podcast from your tr...`
- **See:** [chat.py docs](./chat_docs.md)


## T

### `TABLE`
- **Occurrences:** 2
- **Context:** `CREATE TABLE IF NOT EXISTS thread_sessions (`
- **See:** [chat.py docs](./chat_docs.md)

### `TEXT`
- **Occurrences:** 135
- **Context:** `thread_key TEXT PRIMARY KEY,`
- **See:** [chat.py docs](./chat_docs.md)

### `TIMESTAMP`
- **Occurrences:** 3
- **Context:** `created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,`
- **See:** [chat.py docs](./chat_docs.md)

### `Task`
- **Occurrences:** 2
- **Context:** `print(f"Starting polling for session: {session_id}, task: {task_id}")`
- **See:** [chat.py docs](./chat_docs.md)

### `This`
- **Occurrences:** 7
- **Context:** `# you can use ngrok to port forward local url to https and replace this local url with ngrok url`
- **See:** [chat.py docs](./chat_docs.md)

### `ThreadPoolExecutor`
- **Occurrences:** 2
- **Context:** `from concurrent.futures import ThreadPoolExecutor`
- **See:** [chat.py docs](./chat_docs.md)

### `TypeError`
- **Occurrences:** 1
- **Context:** `except (json.JSONDecodeError, TypeError):`
- **See:** [chat.py docs](./chat_docs.md)


## U

### `Unknown`
- **Occurrences:** 3
- **Context:** `section_type = section.get("type", "Unknown").upper()`
- **See:** [chat.py docs](./chat_docs.md)

### `Updated`
- **Occurrences:** 1
- **Context:** `print(f"Updated interactive message to confirmation state for {thread_key}")`
- **See:** [chat.py docs](./chat_docs.md)


## V

### `VALUES`
- **Occurrences:** 11
- **Context:** `"INSERT OR REPLACE INTO thread_sessions (thread_key, session_id, channel_id, user_id, updated_at) VA...`
- **See:** [chat.py docs](./chat_docs.md)


## W

### `WHERE`
- **Occurrences:** 2
- **Context:** `"SELECT session_id, channel_id, user_id FROM thread_sessions WHERE thread_key = ?",`
- **See:** [chat.py docs](./chat_docs.md)

### `Welcome`
- **Occurrences:** 1
- **Context:** `text="🎙️ *Welcome to AI Podcast Studio!*\n\nI'll help you create a professional podcast from your tr...`
- **See:** [chat.py docs](./chat_docs.md)

### `What`
- **Occurrences:** 3
- **Context:** `"text": "*🔄 Changes Requested*\n_Please describe what changes you'd like to make to the script._",`
- **See:** [chat.py docs](./chat_docs.md)


## Y

### `Your`
- **Occurrences:** 19
- **Context:** `"❌ Something went wrong while processing your request. Please try again.",`
- **See:** [chat.py docs](./chat_docs.md)


## _

### `__init__`
- **Occurrences:** 1
- **Context:** `def __init__(self, base_url: str):`
- **See:** [chat.py docs](./chat_docs.md)

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [chat.py docs](./chat_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [chat.py docs](./chat_docs.md)

### `_approved`
- **Occurrences:** 3
- **Context:** `"text": f"_Approved at {datetime.now().strftime('%H:%M')} • Processing banner generation..._",`
- **See:** [chat.py docs](./chat_docs.md)

### `_confirmed`
- **Occurrences:** 1
- **Context:** `"text": f"_Confirmed at {datetime.now().strftime('%H:%M')} • Processing script generation..._",`
- **See:** [chat.py docs](./chat_docs.md)

### `_please`
- **Occurrences:** 1
- **Context:** `f"_Please wait while I complete this step. This can take several minutes for high-quality results._"`
- **See:** [chat.py docs](./chat_docs.md)

### `_showing`
- **Occurrences:** 2
- **Context:** `"text": f"_Showing first 10 sources. {len(sources) - 10} more available._",`
- **See:** [chat.py docs](./chat_docs.md)

