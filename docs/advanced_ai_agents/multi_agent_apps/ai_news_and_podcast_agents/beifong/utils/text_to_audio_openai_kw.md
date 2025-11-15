# text_to_audio_openai.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/text_to_audio_openai.py`

**Total Keywords:** 223


## A

### `API`
- **Occurrences:** 2
- **Context:** `print(f"ERROR: OpenAI TTS API error: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `All`
- **Occurrences:** 1
- **Context:** `print(f"ERROR: All audio processing methods failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Audio`
- **Occurrences:** 11
- **Context:** `response = client.audio.speech.create(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `AudioSegment`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `abs`
- **Occurrences:** 1
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `abspath`
- **Occurrences:** 1
- **Context:** `output_path = os.path.abspath(output_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `all`
- **Occurrences:** 1
- **Context:** `print(f"ERROR: All audio processing methods failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `alloy`
- **Occurrences:** 3
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `api`
- **Occurrences:** 2
- **Context:** `print(f"ERROR: OpenAI TTS API error: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `api_key`
- **Occurrences:** 6
- **Context:** `api_key: str = None,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `append`
- **Occurrences:** 3
- **Context:** `combined_segments.append(segment)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `astype`
- **Occurrences:** 1
- **Context:** `samples = samples.astype(np.float32) / max_possible_value`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `audio`
- **Occurrences:** 11
- **Context:** `response = client.audio.speech.create(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `audio_data`
- **Occurrences:** 4
- **Context:** `audio_data = response.content`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `audio_np`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `audio_segment`
- **Occurrences:** 5
- **Context:** `audio_segment = AudioSegment.from_mp3(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `audio_segments`
- **Occurrences:** 4
- **Context:** `def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate:...`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `audiosegment`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `available`
- **Occurrences:** 2
- **Context:** `print("WARNING: Pydub not available, falling back to soundfile")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `axis`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## B

### `back`
- **Occurrences:** 1
- **Context:** `print("WARNING: Pydub not available, falling back to soundfile")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `bytes`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Received {len(audio_data)} bytes from OpenAI TTS")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## C

### `Combined`
- **Occurrences:** 6
- **Context:** `combined = np.concatenate(combined_segments)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Combining`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Combining {len(generated_segments)} audio segments")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Could`
- **Occurrences:** 1
- **Context:** `print("ERROR: Could not determine sample rate")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `channels`
- **Occurrences:** 3
- **Context:** `channels = audio_segment.channels`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `client`
- **Occurrences:** 7
- **Context:** `client: OpenAI,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `combine_audio_segments`
- **Occurrences:** 2
- **Context:** `def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate:...`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `combined`
- **Occurrences:** 6
- **Context:** `combined = np.concatenate(combined_segments)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `combined_segments`
- **Occurrences:** 4
- **Context:** `combined_segments = []`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `combining`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Combining {len(generated_segments)} audio segments")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `concatenate`
- **Occurrences:** 1
- **Context:** `combined = np.concatenate(combined_segments)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `content`
- **Occurrences:** 1
- **Context:** `audio_data = response.content`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `copy`
- **Occurrences:** 1
- **Context:** `voice_map = DEFAULT_VOICE_MAP.copy()`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `could`
- **Occurrences:** 1
- **Context:** `print("ERROR: Could not determine sample rate")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `create`
- **Occurrences:** 2
- **Context:** `response = client.audio.speech.create(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `create_podcast`
- **Occurrences:** 1
- **Context:** `def create_podcast(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `create_silence_audio`
- **Occurrences:** 2
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `created`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Audio file created: {output_path} ({file_size / 1024:.1f} KB)")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## D

### `Dict`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `def`
- **Occurrences:** 4
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `default_voice_map`
- **Occurrences:** 3
- **Context:** `DEFAULT_VOICE_MAP = {1: "alloy", 2: "nova"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `definition`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Using high-definition TTS model for English: {model_to_use}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `determine`
- **Occurrences:** 1
- **Context:** `print("ERROR: Could not determine sample rate")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `dict`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `dirname`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `dtype`
- **Occurrences:** 3
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## E

### `ERROR`
- **Occurrences:** 14
- **Context:** `print("ERROR: OpenAI TTS returned empty response")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Empty`
- **Occurrences:** 3
- **Context:** `print("WARNING: Empty text provided, skipping TTS generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `English`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Using high-definition TTS model for English: {model_to_use}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Exception`
- **Occurrences:** 7
- **Context:** `except Exception as e:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `echo`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif sampling_rate_detected != segment_rate:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `empty`
- **Occurrences:** 3
- **Context:** `print("WARNING: Empty text provided, skipping TTS generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `english`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Using high-definition TTS model for English: {model_to_use}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `entries`
- **Occurrences:** 7
- **Context:** `entries = script.entries if hasattr(script, "entries") else script`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `entry`
- **Occurrences:** 8
- **Context:** `for i, entry in enumerate(entries):`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `entry_text`
- **Occurrences:** 3
- **Context:** `entry_text = entry.text`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `enumerate`
- **Occurrences:** 2
- **Context:** `for i, segment in enumerate(audio_segments):`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `error`
- **Occurrences:** 14
- **Context:** `print("ERROR: OpenAI TTS returned empty response")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `except`
- **Occurrences:** 9
- **Context:** `except ImportError:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `exception`
- **Occurrences:** 7
- **Context:** `except Exception as e:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `exist_ok`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `exists`
- **Occurrences:** 2
- **Context:** `if os.path.exists(temp_path):`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `export`
- **Occurrences:** 1
- **Context:** `sound.export(wav_path, format="wav")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## F

### `Failed`
- **Occurrences:** 8
- **Context:** `print(f"ERROR: Pydub processing failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `fable`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `failed`
- **Occurrences:** 8
- **Context:** `print(f"ERROR: Pydub processing failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `falling`
- **Occurrences:** 1
- **Context:** `print("WARNING: Pydub not available, falling back to soundfile")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `file`
- **Occurrences:** 3
- **Context:** `print(f"ERROR: Failed to write audio file: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `file_size`
- **Occurrences:** 2
- **Context:** `file_size = os.path.getsize(output_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `float`
- **Occurrences:** 4
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `float32`
- **Occurrences:** 4
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `sound.export(wav_path, format="wav")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `frame_rate`
- **Occurrences:** 3
- **Context:** `frame_rate = audio_segment.frame_rate`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `from_mp3`
- **Occurrences:** 2
- **Context:** `audio_segment = AudioSegment.from_mp3(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `full_audio`
- **Occurrences:** 3
- **Context:** `full_audio = combine_audio_segments(generated_segments, silence_duration, sampling_rate_detected)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## G

### `Generating`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Generating TTS for speaker {speaker_id} using voice '{voice}'")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `generate`
- **Occurrences:** 1
- **Context:** `print(f"WARNING: Failed to generate audio for entry {i + 1}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `generated`
- **Occurrences:** 1
- **Context:** `print("ERROR: No audio segments were generated")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `generated_segments`
- **Occurrences:** 5
- **Context:** `generated_segments = []`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `generating`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Generating TTS for speaker {speaker_id} using voice '{voice}'")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `generation`
- **Occurrences:** 2
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `get`
- **Occurrences:** 1
- **Context:** `voice = voice_map.get(speaker_id)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `get_array_of_samples`
- **Occurrences:** 1
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `getsize`
- **Occurrences:** 1
- **Context:** `file_size = os.path.getsize(output_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `gpt`
- **Occurrences:** 1
- **Context:** `TEXT_TO_SPEECH_MODEL = "gpt-4o-mini-tts"`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## H

### `hasattr`
- **Occurrences:** 2
- **Context:** `entries = script.entries if hasattr(script, "entries") else script`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `high`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Using high-definition TTS model for English: {model_to_use}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## I

### `INFO`
- **Occurrences:** 11
- **Context:** `print(f"INFO: Generating TTS for speaker {speaker_id} using voice '{voice}'")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `ImportError`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Invalid`
- **Occurrences:** 1
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `importerror`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `info`
- **Occurrences:** 11
- **Context:** `print(f"INFO: Generating TTS for speaker {speaker_id} using voice '{voice}'")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `initialize`
- **Occurrences:** 1
- **Context:** `print(f"ERROR: Failed to initialize OpenAI client: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `initialized`
- **Occurrences:** 1
- **Context:** `print("INFO: OpenAI client initialized")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `input=text,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `invalid`
- **Occurrences:** 1
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `iter`
- **Occurrences:** 1
- **Context:** `voice = next(iter(voice_map.values()), "alloy")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## K

### `key`
- **Occurrences:** 1
- **Context:** `print("ERROR: No OpenAI API key provided")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## L

### `Librosa`
- **Occurrences:** 3
- **Context:** `import librosa`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `List`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `lang_code`
- **Occurrences:** 2
- **Context:** `lang_code: str = "en",`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `len`
- **Occurrences:** 5
- **Context:** `if i < len(audio_segments) - 1:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `librosa`
- **Occurrences:** 3
- **Context:** `import librosa`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `load_api_key`
- **Occurrences:** 2
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## M

### `makedirs`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `mapping`
- **Occurrences:** 1
- **Context:** `print(f"WARNING: No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `max`
- **Occurrences:** 1
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `max_amp`
- **Occurrences:** 3
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `max_possible_value`
- **Occurrences:** 2
- **Context:** `max_possible_value = float(2 ** (8 * sample_width - 1))`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `mean`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `methods`
- **Occurrences:** 1
- **Context:** `print(f"ERROR: All audio processing methods failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `mini`
- **Occurrences:** 1
- **Context:** `TEXT_TO_SPEECH_MODEL = "gpt-4o-mini-tts"`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `mismatch`
- **Occurrences:** 1
- **Context:** `print(f"WARNING: Sample rate mismatch: {sampling_rate_detected} vs {segment_rate}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `model`
- **Occurrences:** 8
- **Context:** `model: str = TEXT_TO_SPEECH_MODEL,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `model_to_use`
- **Occurrences:** 4
- **Context:** `model_to_use = model`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `mp3`
- **Occurrences:** 3
- **Context:** `response_format="mp3",`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## N

### `NamedTemporaryFile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `name`
- **Occurrences:** 1
- **Context:** `temp_path = temp_file.name`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `namedtemporaryfile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `ndarray`
- **Occurrences:** 4
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `voice = next(iter(voice_map.values()), "alloy")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `not`
- **Occurrences:** 10
- **Context:** `if not audio_segments:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `nova`
- **Occurrences:** 2
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## O

### `OpenAI`
- **Occurrences:** 10
- **Context:** `from openai import OpenAI`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Optional`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `onyx`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `openai`
- **Occurrences:** 10
- **Context:** `from openai import OpenAI`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `openai_voices`
- **Occurrences:** 3
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `optional`
- **Occurrences:** 3
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `orig_sr`
- **Occurrences:** 1
- **Context:** `segment_audio = librosa.resample(segment_audio, orig_sr=segment_rate, target_sr=sampling_rate_detect...`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `output_path`
- **Occurrences:** 11
- **Context:** `output_path: str,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## P

### `Processing`
- **Occurrences:** 4
- **Context:** `print(f"ERROR: Pydub processing failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Pydub`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `path`
- **Occurrences:** 5
- **Context:** `if os.path.exists(temp_path):`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `print`
- **Occurrences:** 31
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `print_exc`
- **Occurrences:** 1
- **Context:** `traceback.print_exc()`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `process`
- **Occurrences:** 1
- **Context:** `print(f"ERROR: Failed to process audio with soundfile: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `processing`
- **Occurrences:** 4
- **Context:** `print(f"ERROR: Pydub processing failed: {e}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `provided`
- **Occurrences:** 2
- **Context:** `print("WARNING: Empty text provided, skipping TTS generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `pydub`
- **Occurrences:** 4
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## R

### `Received`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Received {len(audio_data)} bytes from OpenAI TTS")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Resampled`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Resampled to {sampling_rate_detected} Hz")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Resampling`
- **Occurrences:** 2
- **Context:** `print(f"WARNING: Librosa not available for resampling, using {segment_rate} Hz")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `rate`
- **Occurrences:** 4
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `read`
- **Occurrences:** 2
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `received`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Received {len(audio_data)} bytes from OpenAI TTS")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `resample`
- **Occurrences:** 1
- **Context:** `segment_audio = librosa.resample(segment_audio, orig_sr=segment_rate, target_sr=sampling_rate_detect...`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `resampled`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Resampled to {sampling_rate_detected} Hz")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `resampling`
- **Occurrences:** 2
- **Context:** `print(f"WARNING: Librosa not available for resampling, using {segment_rate} Hz")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `reshape`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `response`
- **Occurrences:** 3
- **Context:** `response = client.audio.speech.create(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `response_format`
- **Occurrences:** 1
- **Context:** `response_format="mp3",`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `result`
- **Occurrences:** 3
- **Context:** `result = text_to_speech_openai(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `returned`
- **Occurrences:** 1
- **Context:** `print("ERROR: OpenAI TTS returned empty response")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## S

### `Sample`
- **Occurrences:** 3
- **Context:** `print(f"INFO: Using sample rate: {sampling_rate_detected} Hz")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Speaker`
- **Occurrences:** 6
- **Context:** `print(f"WARNING: No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `sample`
- **Occurrences:** 3
- **Context:** `print(f"INFO: Using sample rate: {sampling_rate_detected} Hz")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `sample_width`
- **Occurrences:** 3
- **Context:** `sample_width = audio_segment.sample_width`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `samplerate`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `samples`
- **Occurrences:** 6
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `sampling`
- **Occurrences:** 1
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `sampling_rate`
- **Occurrences:** 7
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `sampling_rate_detected`
- **Occurrences:** 12
- **Context:** `sampling_rate_detected = None`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `script`
- **Occurrences:** 5
- **Context:** `script: Any,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `segment`
- **Occurrences:** 2
- **Context:** `for i, segment in enumerate(audio_segments):`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `segment_audio`
- **Occurrences:** 4
- **Context:** `segment_audio, segment_rate = result`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `segment_rate`
- **Occurrences:** 7
- **Context:** `segment_audio, segment_rate = result`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `segments`
- **Occurrences:** 2
- **Context:** `print("ERROR: No audio segments were generated")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `shimmer`
- **Occurrences:** 1
- **Context:** `OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `silence`
- **Occurrences:** 3
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `silence_duration`
- **Occurrences:** 6
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `if full_audio.size == 0:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `skipping`
- **Occurrences:** 1
- **Context:** `print("WARNING: Empty text provided, skipping TTS generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `sound`
- **Occurrences:** 2
- **Context:** `sound = AudioSegment.from_mp3(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `soundfile`
- **Occurrences:** 3
- **Context:** `import soundfile as sf`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `speaker`
- **Occurrences:** 6
- **Context:** `print(f"WARNING: No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `speaker_id`
- **Occurrences:** 11
- **Context:** `speaker_id: int,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `speech`
- **Occurrences:** 1
- **Context:** `response = client.audio.speech.create(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `str`
- **Occurrences:** 9
- **Context:** `text: str,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `if not text.strip():`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `suffix`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## T

### `TTS`
- **Occurrences:** 9
- **Context:** `TEXT_TO_SPEECH_MODEL = "gpt-4o-mini-tts"`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Tuple`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `target_sr`
- **Occurrences:** 1
- **Context:** `segment_audio = librosa.resample(segment_audio, orig_sr=segment_rate, target_sr=sampling_rate_detect...`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `temp_file`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `temp_path`
- **Occurrences:** 10
- **Context:** `temp_path = temp_file.name`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `tempfile`
- **Occurrences:** 2
- **Context:** `import tempfile`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `text`
- **Occurrences:** 7
- **Context:** `text: str,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `text_to_speech_model`
- **Occurrences:** 3
- **Context:** `TEXT_TO_SPEECH_MODEL = "gpt-4o-mini-tts"`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `text_to_speech_openai`
- **Occurrences:** 2
- **Context:** `def text_to_speech_openai(`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `traceback`
- **Occurrences:** 2
- **Context:** `import traceback`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `try`
- **Occurrences:** 7
- **Context:** `try:`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `tts`
- **Occurrences:** 9
- **Context:** `TEXT_TO_SPEECH_MODEL = "gpt-4o-mini-tts"`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `tuple`
- **Occurrences:** 2
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Optional, Tuple, Dict, Any`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## U

### `Using`
- **Occurrences:** 5
- **Context:** `print(f"WARNING: No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `unlink`
- **Occurrences:** 5
- **Context:** `os.unlink(temp_path)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `using`
- **Occurrences:** 5
- **Context:** `print(f"WARNING: No voice mapping for speaker {speaker_id}, using {voice}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `utils.load_api_keys`
- **Occurrences:** 1
- **Context:** `from utils.load_api_keys import load_api_key`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## V

### `values`
- **Occurrences:** 1
- **Context:** `voice = next(iter(voice_map.values()), "alloy")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `voice`
- **Occurrences:** 10
- **Context:** `voice = voice_map.get(speaker_id)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `voice_map`
- **Occurrences:** 10
- **Context:** `voice_map: Dict[int, str] = None,`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## W

### `WARNING`
- **Occurrences:** 7
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `Writing`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Writing audio to {output_path}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `warning`
- **Occurrences:** 7
- **Context:** `print(f"WARNING: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `wav`
- **Occurrences:** 2
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `wav_path`
- **Occurrences:** 4
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `were`
- **Occurrences:** 1
- **Context:** `print("ERROR: No audio segments were generated")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `write`
- **Occurrences:** 3
- **Context:** `temp_file.write(audio_data)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

### `writing`
- **Occurrences:** 1
- **Context:** `print(f"INFO: Writing audio to {output_path}")`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)


## Z

### `zeros`
- **Occurrences:** 3
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_openai.py docs](./text_to_audio_openai_docs.md)

