# audio_generate_agent.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/agents/audio_generate_agent.py`

**Total Keywords:** 364


## A

### `ALEX`
- **Occurrences:** 2
- **Context:** `speaker_map = {"ALEX": 1, "MORGAN": 2}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `API`
- **Occurrences:** 3
- **Context:** `print(f"OpenAI TTS API error: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Added`
- **Occurrences:** 2
- **Context:** `print("Added intro music")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Agent`
- **Occurrences:** 7
- **Context:** `from agno.agent import Agent`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `All`
- **Occurrences:** 1
- **Context:** `print(f"All audio processing methods failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Audio`
- **Occurrences:** 34
- **Context:** `PODCAST_AUDIO_FOLDER = os.path.join(PODCASTS_FOLDER, "audio")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `AudioSegment`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `abs`
- **Occurrences:** 1
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `abspath`
- **Occurrences:** 1
- **Context:** `output_path = os.path.abspath(output_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `print(f"Could not add intro/outro music: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `added`
- **Occurrences:** 2
- **Context:** `print("Added intro music")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `again`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `agent`
- **Occurrences:** 7
- **Context:** `from agno.agent import Agent`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `agno`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `agno.agent`
- **Occurrences:** 1
- **Context:** `from agno.agent import Agent`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `alex`
- **Occurrences:** 2
- **Context:** `speaker_map = {"ALEX": 1, "MORGAN": 2}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `print(f"All audio processing methods failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `alloy`
- **Occurrences:** 3
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `api`
- **Occurrences:** 3
- **Context:** `print(f"OpenAI TTS API error: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `api_key`
- **Occurrences:** 4
- **Context:** `api_key = load_api_key("OPENAI_API_KEY")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `append`
- **Occurrences:** 4
- **Context:** `combined_segments.append(segment)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `astype`
- **Occurrences:** 1
- **Context:** `samples = samples.astype(np.float32) / max_possible_value`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio`
- **Occurrences:** 34
- **Context:** `PODCAST_AUDIO_FOLDER = os.path.join(PODCASTS_FOLDER, "audio")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_data`
- **Occurrences:** 4
- **Context:** `audio_data = response.content`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_dir`
- **Occurrences:** 2
- **Context:** `audio_dir = PODCAST_AUDIO_FOLDER`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_filename`
- **Occurrences:** 2
- **Context:** `audio_filename = f"podcast_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_generate_agent_run`
- **Occurrences:** 1
- **Context:** `def audio_generate_agent_run(agent: Agent) -> str:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_np`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_path`
- **Occurrences:** 2
- **Context:** `audio_path = os.path.join(audio_dir, audio_filename)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_segment`
- **Occurrences:** 5
- **Context:** `audio_segment = AudioSegment.from_mp3(temp_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_segments`
- **Occurrences:** 4
- **Context:** `def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate:...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audio_url`
- **Occurrences:** 3
- **Context:** `audio_url = f"{os.path.basename(full_audio_path)}"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `audiosegment`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `available`
- **Occurrences:** 3
- **Context:** `print("Pydub not available, falling back to soundfile")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `axis`
- **Occurrences:** 3
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## B

### `back`
- **Occurrences:** 1
- **Context:** `print("Pydub not available, falling back to soundfile")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `background`
- **Occurrences:** 1
- **Context:** `print("Continuing without background music")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `basename`
- **Occurrences:** 1
- **Context:** `audio_url = f"{os.path.basename(full_audio_path)}"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `below`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `bytes`
- **Occurrences:** 1
- **Context:** `print(f"Received {len(audio_data)} bytes from OpenAI TTS")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## C

### `Cannot`
- **Occurrences:** 4
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Combined`
- **Occurrences:** 6
- **Context:** `combined = np.concatenate(combined_segments)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Combining`
- **Occurrences:** 1
- **Context:** `print(f"Combining {len(generated_segments)} audio segments")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Continuing`
- **Occurrences:** 1
- **Context:** `print("Continuing without background music")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Could`
- **Occurrences:** 2
- **Context:** `print("Could not determine sample rate")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `can`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `cannot`
- **Occurrences:** 4
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `capitalize`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `channels`
- **Occurrences:** 3
- **Context:** `channels = audio_segment.channels`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `click`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `client`
- **Occurrences:** 7
- **Context:** `client: OpenAI,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `close`
- **Occurrences:** 1
- **Context:** `temp_file.close()`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `code`
- **Occurrences:** 2
- **Context:** `selected_language = session_state.get("selected_language", {"code": "en", "name": "English"})`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `combine_audio_segments`
- **Occurrences:** 2
- **Context:** `def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate:...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `combined`
- **Occurrences:** 6
- **Context:** `combined = np.concatenate(combined_segments)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `combined_segments`
- **Occurrences:** 4
- **Context:** `combined_segments = []`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `combining`
- **Occurrences:** 1
- **Context:** `print(f"Combining {len(generated_segments)} audio segments")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `complete`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `concatenate`
- **Occurrences:** 3
- **Context:** `combined = np.concatenate(combined_segments)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `audio_data = response.content`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `continuing`
- **Occurrences:** 1
- **Context:** `print("Continuing without background music")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `copy`
- **Occurrences:** 1
- **Context:** `voice_map = DEFAULT_VOICE_MAP.copy()`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `could`
- **Occurrences:** 2
- **Context:** `print("Could not determine sample rate")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `create`
- **Occurrences:** 2
- **Context:** `response = client.audio.speech.create(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `create_podcast`
- **Occurrences:** 2
- **Context:** `def create_podcast(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `create_silence_audio`
- **Occurrences:** 2
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `created`
- **Occurrences:** 1
- **Context:** `print(f"Audio file created: {output_path} ({file_size / 1024:.1f} KB)")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## D

### `Dict`
- **Occurrences:** 6
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `datetime`
- **Occurrences:** 3
- **Context:** `from datetime import datetime`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `def`
- **Occurrences:** 8
- **Context:** `def resample_audio_scipy(audio, original_sr, target_sr):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `default_voice_map`
- **Occurrences:** 3
- **Context:** `DEFAULT_VOICE_MAP = {1: "alloy", 2: "nova"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `definition`
- **Occurrences:** 1
- **Context:** `print(f"Using high-definition TTS model for English: {model_to_use}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `temp_file = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `determine`
- **Occurrences:** 1
- **Context:** `print("Could not determine sample rate")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `dialog`
- **Occurrences:** 5
- **Context:** `for dialog in section.get("dialog", []):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `dict`
- **Occurrences:** 6
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `dirname`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `dtype`
- **Occurrences:** 3
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## E

### `Empty`
- **Occurrences:** 3
- **Context:** `print("Empty text provided, skipping TTS generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `English`
- **Occurrences:** 3
- **Context:** `print(f"Using high-definition TTS model for English: {model_to_use}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Error`
- **Occurrences:** 3
- **Context:** `print(f"OpenAI TTS API error: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Exception`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `echo`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif sampling_rate_detected != segment_rate:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `empty`
- **Occurrences:** 3
- **Context:** `print("Empty text provided, skipping TTS generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `encountered`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `engine`
- **Occurrences:** 4
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `english`
- **Occurrences:** 3
- **Context:** `print(f"Using high-definition TTS model for English: {model_to_use}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `entries`
- **Occurrences:** 8
- **Context:** `if hasattr(script, "entries"):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `entry`
- **Occurrences:** 8
- **Context:** `for i, entry in enumerate(entries):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `entry_text`
- **Occurrences:** 3
- **Context:** `entry_text = entry.text`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `enumerate`
- **Occurrences:** 2
- **Context:** `for i, segment in enumerate(audio_segments):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `error`
- **Occurrences:** 3
- **Context:** `print(f"OpenAI TTS API error: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `error_msg`
- **Occurrences:** 17
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `except`
- **Occurrences:** 12
- **Context:** `except ImportError:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `exception`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `exist_ok`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `exists`
- **Occurrences:** 4
- **Context:** `if os.path.exists(temp_path):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `expected`
- **Occurrences:** 1
- **Context:** `error_msg = "Cannot generate audio: Script is not in the expected format."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `export`
- **Occurrences:** 1
- **Context:** `sound.export(wav_path, format="wav")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## F

### `Failed`
- **Occurrences:** 10
- **Context:** `print(f"Pydub processing failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `fable`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `failed`
- **Occurrences:** 10
- **Context:** `print(f"Pydub processing failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `falling`
- **Occurrences:** 1
- **Context:** `print("Pydub not available, falling back to soundfile")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `file`
- **Occurrences:** 4
- **Context:** `print(f"Failed to write audio file: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `file_size`
- **Occurrences:** 2
- **Context:** `file_size = os.path.getsize(output_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `finally`
- **Occurrences:** 1
- **Context:** `finally:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `first`
- **Occurrences:** 1
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `float`
- **Occurrences:** 4
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `float32`
- **Occurrences:** 4
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `format`
- **Occurrences:** 2
- **Context:** `sound.export(wav_path, format="wav")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `found`
- **Occurrences:** 3
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `frame_rate`
- **Occurrences:** 3
- **Context:** `frame_rate = audio_segment.frame_rate`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `from_mp3`
- **Occurrences:** 2
- **Context:** `audio_segment = AudioSegment.from_mp3(temp_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `full_audio`
- **Occurrences:** 7
- **Context:** `full_audio = combine_audio_segments(generated_segments, silence_duration, sampling_rate_detected)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `full_audio_path`
- **Occurrences:** 4
- **Context:** `full_audio_path = create_podcast(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## G

### `Generate`
- **Occurrences:** 8
- **Context:** `print(f"Failed to generate audio for entry {i + 1}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Generating`
- **Occurrences:** 4
- **Context:** `print(f"Generating TTS for speaker {speaker_id} using voice '{voice}'")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Great`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `generate`
- **Occurrences:** 8
- **Context:** `print(f"Failed to generate audio for entry {i + 1}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `generated`
- **Occurrences:** 3
- **Context:** `print("No audio segments were generated")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `generated_script`
- **Occurrences:** 1
- **Context:** `script_data = session_state.get("generated_script", {})`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `generated_segments`
- **Occurrences:** 5
- **Context:** `generated_segments = []`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `generating`
- **Occurrences:** 4
- **Context:** `print(f"Generating TTS for speaker {speaker_id} using voice '{voice}'")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `generation`
- **Occurrences:** 3
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `get`
- **Occurrences:** 11
- **Context:** `voice = voice_map.get(speaker_id)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `get_array_of_samples`
- **Occurrences:** 1
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `get_session`
- **Occurrences:** 1
- **Context:** `session = SessionService.get_session(session_id)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `getsize`
- **Occurrences:** 1
- **Context:** `file_size = os.path.getsize(output_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `good`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `gpt`
- **Occurrences:** 1
- **Context:** `TTS_MODEL = "gpt-4o-mini-tts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `great`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## H

### `hasattr`
- **Occurrences:** 2
- **Context:** `if hasattr(script, "entries"):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `high`
- **Occurrences:** 1
- **Context:** `print(f"Using high-definition TTS model for English: {model_to_use}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## I

### `ImportError`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Invalid`
- **Occurrences:** 1
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `importerror`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `initialize`
- **Occurrences:** 1
- **Context:** `print(f"Failed to initialize OpenAI client: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `initialized`
- **Occurrences:** 1
- **Context:** `print("OpenAI client initialized")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `input=text,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `instance`
- **Occurrences:** 1
- **Context:** `agent: The agent instance`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `int`
- **Occurrences:** 9
- **Context:** `num_samples = int(len(audio) * resampling_ratio)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `internal_session_service`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `intro`
- **Occurrences:** 3
- **Context:** `print(f"Loaded intro music: {len(intro_music) / intro_sr:.1f} seconds")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `intro_audio`
- **Occurrences:** 2
- **Context:** `INTRO_MUSIC_FILE = os.path.join(PODCAST_MUSIC_FOLDER, "intro_audio.mp3")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `intro_music`
- **Occurrences:** 8
- **Context:** `intro_music, intro_sr = sf.read(INTRO_MUSIC_FILE)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `intro_music_file`
- **Occurrences:** 3
- **Context:** `INTRO_MUSIC_FILE = os.path.join(PODCAST_MUSIC_FOLDER, "intro_audio.mp3")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `intro_sr`
- **Occurrences:** 4
- **Context:** `intro_music, intro_sr = sf.read(INTRO_MUSIC_FILE)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `invalid`
- **Occurrences:** 1
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `isinstance`
- **Occurrences:** 3
- **Context:** `if not script_data or (isinstance(script_data, dict) and not script_data.get("sections")):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `iter`
- **Occurrences:** 1
- **Context:** `voice = next(iter(voice_map.values()), "alloy")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## J

### `join`
- **Occurrences:** 5
- **Context:** `PODCAST_AUDIO_FOLDER = os.path.join(PODCASTS_FOLDER, "audio")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## K

### `key`
- **Occurrences:** 2
- **Context:** `print("No OpenAI API key provided")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `know`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## L

### `Librosa`
- **Occurrences:** 3
- **Context:** `import librosa`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `List`
- **Occurrences:** 2
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Loaded`
- **Occurrences:** 2
- **Context:** `print(f"Loaded intro music: {len(intro_music) / intro_sr:.1f} seconds")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `language`
- **Occurrences:** 1
- **Context:** `print(f"Generating podcast audio using {tts_engine} TTS engine in {language_name} language")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `language_code`
- **Occurrences:** 5
- **Context:** `language_code: str = "en",`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `language_name`
- **Occurrences:** 3
- **Context:** `language_name = selected_language.get("name", "English")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `len`
- **Occurrences:** 8
- **Context:** `num_samples = int(len(audio) * resampling_ratio)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `let`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `librosa`
- **Occurrences:** 3
- **Context:** `import librosa`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `listen`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `load_api_key`
- **Occurrences:** 3
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `loaded`
- **Occurrences:** 2
- **Context:** `print(f"Loaded intro music: {len(intro_music) / intro_sr:.1f} seconds")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `if tts_engine.lower() != "openai":`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## M

### `MORGAN`
- **Occurrences:** 1
- **Context:** `speaker_map = {"ALEX": 1, "MORGAN": 2}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `makedirs`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `mapping`
- **Occurrences:** 1
- **Context:** `print(f"No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `max`
- **Occurrences:** 1
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `max_amp`
- **Occurrences:** 3
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `max_possible_value`
- **Occurrences:** 2
- **Context:** `max_possible_value = float(2 ** (8 * sample_width - 1))`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `mean`
- **Occurrences:** 3
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `message`
- **Occurrences:** 1
- **Context:** `A message with the result of audio generation`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `methods`
- **Occurrences:** 1
- **Context:** `print(f"All audio processing methods failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `mini`
- **Occurrences:** 1
- **Context:** `TTS_MODEL = "gpt-4o-mini-tts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `mismatch`
- **Occurrences:** 1
- **Context:** `print(f"Sample rate mismatch: {sampling_rate_detected} vs {segment_rate}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `model`
- **Occurrences:** 8
- **Context:** `model: str = TTS_MODEL,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `model_to_use`
- **Occurrences:** 4
- **Context:** `model_to_use = model`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `morgan`
- **Occurrences:** 1
- **Context:** `speaker_map = {"ALEX": 1, "MORGAN": 2}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `mp3`
- **Occurrences:** 5
- **Context:** `INTRO_MUSIC_FILE = os.path.join(PODCAST_MUSIC_FOLDER, "intro_audio.mp3")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `music`
- **Occurrences:** 6
- **Context:** `print(f"Loaded intro music: {len(intro_music) / intro_sr:.1f} seconds")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `musics`
- **Occurrences:** 1
- **Context:** `PODCAST_MUSIC_FOLDER = os.path.join('static', "musics")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## N

### `NamedTemporaryFile`
- **Occurrences:** 1
- **Context:** `temp_file = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `name`
- **Occurrences:** 3
- **Context:** `temp_path = temp_file.name`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `namedtemporaryfile`
- **Occurrences:** 1
- **Context:** `temp_file = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `ndarray`
- **Occurrences:** 5
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `ndim`
- **Occurrences:** 2
- **Context:** `if intro_music.ndim == 2:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `voice = next(iter(voice_map.values()), "alloy")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `not`
- **Occurrences:** 17
- **Context:** `if not audio_segments:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `nova`
- **Occurrences:** 2
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `audio_filename = f"podcast_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `num_samples`
- **Occurrences:** 2
- **Context:** `num_samples = int(len(audio) * resampling_ratio)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## O

### `Only`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `OpenAI`
- **Occurrences:** 16
- **Context:** `from openai import OpenAI`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Optional`
- **Occurrences:** 4
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `only`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `onyx`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `open`
- **Occurrences:** 1
- **Context:** `with open(temp_path, "wb") as f:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `openai`
- **Occurrences:** 16
- **Context:** `from openai import OpenAI`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `openai_api_key`
- **Occurrences:** 2
- **Context:** `api_key = load_api_key("OPENAI_API_KEY")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `openai_voices`
- **Occurrences:** 3
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `optional`
- **Occurrences:** 4
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `orig_sr`
- **Occurrences:** 3
- **Context:** `def resample_audio(audio, orig_sr, target_sr):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `original_sr`
- **Occurrences:** 3
- **Context:** `def resample_audio_scipy(audio, original_sr, target_sr):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `output_path`
- **Occurrences:** 12
- **Context:** `output_path: str,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `outro`
- **Occurrences:** 3
- **Context:** `print(f"Loaded outro music: {len(outro_music) / outro_sr:.1f} seconds")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `outro_music`
- **Occurrences:** 8
- **Context:** `outro_music, outro_sr = sf.read(OUTRO_MUSIC_FILE)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `outro_music_file`
- **Occurrences:** 3
- **Context:** `OUTRO_MUSIC_FILE = os.path.join(PODCAST_MUSIC_FOLDER, "intro_audio.mp3")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `outro_sr`
- **Occurrences:** 4
- **Context:** `outro_music, outro_sr = sf.read(OUTRO_MUSIC_FILE)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## P

### `Please`
- **Occurrences:** 2
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Podcast`
- **Occurrences:** 11
- **Context:** `Generate an audio file for the podcast using the selected TTS engine.`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Processing`
- **Occurrences:** 4
- **Context:** `print(f"Pydub processing failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Pydub`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `path`
- **Occurrences:** 13
- **Context:** `PODCAST_AUDIO_FOLDER = os.path.join(PODCASTS_FOLDER, "audio")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `player`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `please`
- **Occurrences:** 2
- **Context:** `error_msg = "Cannot generate audio: No podcast script data found. Please generate a script first."`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcast`
- **Occurrences:** 11
- **Context:** `Generate an audio file for the podcast using the selected TTS engine.`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcast_`
- **Occurrences:** 1
- **Context:** `audio_filename = f"podcast_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcast_audio_folder`
- **Occurrences:** 2
- **Context:** `PODCAST_AUDIO_FOLDER = os.path.join(PODCASTS_FOLDER, "audio")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcast_music_folder`
- **Occurrences:** 3
- **Context:** `PODCAST_MUSIC_FOLDER = os.path.join('static', "musics")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcast_title`
- **Occurrences:** 3
- **Context:** `podcast_title = script_data.get("title", "Your Podcast")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcasts`
- **Occurrences:** 1
- **Context:** `PODCASTS_FOLDER = "podcasts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `podcasts_folder`
- **Occurrences:** 2
- **Context:** `PODCASTS_FOLDER = "podcasts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `print`
- **Occurrences:** 47
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `print_exc`
- **Occurrences:** 1
- **Context:** `traceback.print_exc()`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `proceed`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `process`
- **Occurrences:** 1
- **Context:** `print(f"Failed to process audio with soundfile: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `process_audio_file`
- **Occurrences:** 2
- **Context:** `def process_audio_file(temp_path: str) -> Optional[Tuple[np.ndarray, int]]:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `processing`
- **Occurrences:** 4
- **Context:** `print(f"Pydub processing failed: {e}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `provided`
- **Occurrences:** 2
- **Context:** `print("Empty text provided, skipping TTS generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `pydub`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## R

### `Received`
- **Occurrences:** 1
- **Context:** `print(f"Received {len(audio_data)} bytes from OpenAI TTS")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Requested`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Resampled`
- **Occurrences:** 3
- **Context:** `resampled = signal.resample(audio, num_samples)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Resampling`
- **Occurrences:** 3
- **Context:** `print("Librosa not available for resampling")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `rate`
- **Occurrences:** 4
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `read`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `received`
- **Occurrences:** 1
- **Context:** `print(f"Received {len(audio_data)} bytes from OpenAI TTS")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `requested`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `resample`
- **Occurrences:** 2
- **Context:** `resampled = signal.resample(audio, num_samples)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `resample_audio`
- **Occurrences:** 2
- **Context:** `def resample_audio(audio, orig_sr, target_sr):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `resample_audio_scipy`
- **Occurrences:** 3
- **Context:** `def resample_audio_scipy(audio, original_sr, target_sr):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `resampled`
- **Occurrences:** 3
- **Context:** `resampled = signal.resample(audio, num_samples)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `resampling`
- **Occurrences:** 3
- **Context:** `print("Librosa not available for resampling")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `resampling_ratio`
- **Occurrences:** 2
- **Context:** `resampling_ratio = target_sr / original_sr`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `reshape`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `response`
- **Occurrences:** 3
- **Context:** `response = client.audio.speech.create(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `response_format`
- **Occurrences:** 1
- **Context:** `response_format="mp3",`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `result`
- **Occurrences:** 4
- **Context:** `result = text_to_speech_openai(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `returned`
- **Occurrences:** 1
- **Context:** `print("OpenAI TTS returned empty response")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## S

### `Sample`
- **Occurrences:** 3
- **Context:** `print(f"Using sample rate: {sampling_rate_detected} Hz")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Script`
- **Occurrences:** 10
- **Context:** `script: Any,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `SessionService`
- **Occurrences:** 3
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Sounds`
- **Occurrences:** 2
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Speaker`
- **Occurrences:** 11
- **Context:** `print(f"No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Successfully`
- **Occurrences:** 1
- **Context:** `print(f"Successfully generated podcast audio: {full_audio_path}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sample`
- **Occurrences:** 3
- **Context:** `print(f"Using sample rate: {sampling_rate_detected} Hz")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sample_width`
- **Occurrences:** 3
- **Context:** `sample_width = audio_segment.sample_width`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `samplerate`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `samples`
- **Occurrences:** 6
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sampling`
- **Occurrences:** 1
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sampling_rate`
- **Occurrences:** 6
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sampling_rate_detected`
- **Occurrences:** 16
- **Context:** `sampling_rate_detected = None`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `save_session`
- **Occurrences:** 1
- **Context:** `SessionService.save_session(session_id, session_state)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `scipy`
- **Occurrences:** 1
- **Context:** `from scipy import signal`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `script`
- **Occurrences:** 10
- **Context:** `script: Any,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `script_data`
- **Occurrences:** 9
- **Context:** `script_data = session_state.get("generated_script", {})`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `script_entries`
- **Occurrences:** 4
- **Context:** `script_entries = []`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `seconds`
- **Occurrences:** 2
- **Context:** `print(f"Loaded intro music: {len(intro_music) / intro_sr:.1f} seconds")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `section`
- **Occurrences:** 2
- **Context:** `for section in script_data.get("sections", []):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sections`
- **Occurrences:** 3
- **Context:** `if not script_data or (isinstance(script_data, dict) and not script_data.get("sections")):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `segment`
- **Occurrences:** 2
- **Context:** `for i, segment in enumerate(audio_segments):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `segment_audio`
- **Occurrences:** 4
- **Context:** `segment_audio, segment_rate = result`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `segment_rate`
- **Occurrences:** 6
- **Context:** `segment_audio, segment_rate = result`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `segments`
- **Occurrences:** 2
- **Context:** `print("No audio segments were generated")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `selected`
- **Occurrences:** 1
- **Context:** `Generate an audio file for the podcast using the selected TTS engine.`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `selected_language`
- **Occurrences:** 4
- **Context:** `selected_language = session_state.get("selected_language", {"code": "en", "name": "English"})`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `services`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `services.internal_session_service`
- **Occurrences:** 1
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `session`
- **Occurrences:** 2
- **Context:** `session = SessionService.get_session(session_id)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `session_id`
- **Occurrences:** 4
- **Context:** `session_id = agent.session_id`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `session_state`
- **Occurrences:** 7
- **Context:** `session_state = session["state"]`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sessionservice`
- **Occurrences:** 3
- **Context:** `from services.internal_session_service import SessionService`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `shimmer`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `show_audio_for_confirmation`
- **Occurrences:** 1
- **Context:** `session_state["show_audio_for_confirmation"] = True`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `signal`
- **Occurrences:** 2
- **Context:** `from scipy import signal`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `silence`
- **Occurrences:** 3
- **Context:** `print(f"Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `silence_duration`
- **Occurrences:** 6
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `if full_audio.size == 0:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `skipping`
- **Occurrences:** 1
- **Context:** `print("Empty text provided, skipping TTS generation")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sound`
- **Occurrences:** 2
- **Context:** `sound = AudioSegment.from_mp3(temp_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `soundfile`
- **Occurrences:** 3
- **Context:** `import soundfile as sf`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `sounds`
- **Occurrences:** 2
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `speaker`
- **Occurrences:** 11
- **Context:** `print(f"No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `speaker_id`
- **Occurrences:** 11
- **Context:** `speaker_id: int,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `speaker_map`
- **Occurrences:** 3
- **Context:** `speaker_map = {"ALEX": 1, "MORGAN": 2}`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `speech`
- **Occurrences:** 1
- **Context:** `response = client.audio.speech.create(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `stage`
- **Occurrences:** 1
- **Context:** `session_state["stage"] = "audio"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `standalone`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `state`
- **Occurrences:** 1
- **Context:** `session_state = session["state"]`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## T

### `TTS`
- **Occurrences:** 13
- **Context:** `TTS_MODEL = "gpt-4o-mini-tts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Tuple`
- **Occurrences:** 3
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `target_sr`
- **Occurrences:** 6
- **Context:** `def resample_audio_scipy(audio, original_sr, target_sr):`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `temp_file`
- **Occurrences:** 3
- **Context:** `temp_file = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `temp_path`
- **Occurrences:** 10
- **Context:** `def process_audio_file(temp_path: str) -> Optional[Tuple[np.ndarray, int]]:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `tempfile`
- **Occurrences:** 2
- **Context:** `import tempfile`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `text`
- **Occurrences:** 12
- **Context:** `text: str,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `text_to_speech_openai`
- **Occurrences:** 2
- **Context:** `def text_to_speech_openai(`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `think`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `this`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `title`
- **Occurrences:** 1
- **Context:** `podcast_title = script_data.get("title", "Your Podcast")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `traceback`
- **Occurrences:** 2
- **Context:** `import traceback`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `try`
- **Occurrences:** 12
- **Context:** `try:`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `tts`
- **Occurrences:** 13
- **Context:** `TTS_MODEL = "gpt-4o-mini-tts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `tts_engine`
- **Occurrences:** 10
- **Context:** `tts_engine: str = "openai",`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `tts_model`
- **Occurrences:** 3
- **Context:** `TTS_MODEL = "gpt-4o-mini-tts"`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `tuple`
- **Occurrences:** 3
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Any, Dict, List, Optional, Tuple`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## U

### `Using`
- **Occurrences:** 7
- **Context:** `print(f"No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `unlink`
- **Occurrences:** 2
- **Context:** `os.unlink(wav_path)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `using`
- **Occurrences:** 7
- **Context:** `print(f"No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `utils.load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## V

### `values`
- **Occurrences:** 1
- **Context:** `voice = next(iter(voice_map.values()), "alloy")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `version`
- **Occurrences:** 1
- **Context:** `print(f"Only OpenAI TTS engine is available in this standalone version. Requested: {tts_engine}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `voice`
- **Occurrences:** 10
- **Context:** `voice = voice_map.get(speaker_id)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `voice_map`
- **Occurrences:** 10
- **Context:** `voice_map: Dict[int, str] = None,`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `voices`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## W

### `What`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Writing`
- **Occurrences:** 1
- **Context:** `print(f"Writing audio to {output_path}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `wav`
- **Occurrences:** 3
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `wav_path`
- **Occurrences:** 4
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `were`
- **Occurrences:** 1
- **Context:** `print("No audio segments were generated")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `what`
- **Occurrences:** 1
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `while`
- **Occurrences:** 1
- **Context:** `return f"I encountered an error while generating the podcast audio: {str(e)}. Please try again or le...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `without`
- **Occurrences:** 2
- **Context:** `print("Continuing without background music")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `write`
- **Occurrences:** 3
- **Context:** `f.write(audio_data)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `writing`
- **Occurrences:** 1
- **Context:** `print(f"Writing audio to {output_path}")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## Y

### `You`
- **Occurrences:** 3
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `Your`
- **Occurrences:** 4
- **Context:** `podcast_title = script_data.get("title", "Your Podcast")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `you`
- **Occurrences:** 3
- **Context:** `return f"I've generated the audio for your '{podcast_title}' podcast using {tts_engine.capitalize()}...`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

### `your`
- **Occurrences:** 4
- **Context:** `podcast_title = script_data.get("title", "Your Podcast")`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)


## Z

### `zeros`
- **Occurrences:** 3
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [audio_generate_agent.py docs](./audio_generate_agent_docs.md)

