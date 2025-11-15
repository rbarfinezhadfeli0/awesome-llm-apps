# text_to_audio_elevenslab.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/text_to_audio_elevenslab.py`

**Total Keywords:** 182


## A

### `API`
- **Occurrences:** 3
- **Context:** `print(f"Error during ElevenLabs API call: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Adam`
- **Occurrences:** 2
- **Context:** `voice_map={1: "Rachel", 2: "Adam"},`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Any`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `AudioSegment`
- **Occurrences:** 3
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `abs`
- **Occurrences:** 1
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `abspath`
- **Occurrences:** 1
- **Context:** `output_path = os.path.abspath(output_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `adam`
- **Occurrences:** 2
- **Context:** `voice_map={1: "Rachel", 2: "Adam"},`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `api`
- **Occurrences:** 3
- **Context:** `print(f"Error during ElevenLabs API call: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `api_key`
- **Occurrences:** 4
- **Context:** `api_key: str = None,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `append`
- **Occurrences:** 4
- **Context:** `combined_with_silence.append(segment)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `astype`
- **Occurrences:** 1
- **Context:** `samples = samples.astype(np.float32) / max_possible_value`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio`
- **Occurrences:** 2
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio_chunks`
- **Occurrences:** 4
- **Context:** `audio_chunks = []`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio_data`
- **Occurrences:** 4
- **Context:** `def write_to_disk(output_path: str, audio_data: np.ndarray, sampling_rate: int) -> None:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio_generator`
- **Occurrences:** 2
- **Context:** `audio_generator = client.generate(`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio_np`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio_segment`
- **Occurrences:** 5
- **Context:** `audio_segment = AudioSegment.from_mp3(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audio_segments`
- **Occurrences:** 6
- **Context:** `def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate:...`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `audiosegment`
- **Occurrences:** 3
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `available`
- **Occurrences:** 1
- **Context:** `print(f"API connection successful. Found {len(voices)} available voices.")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `axis`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## C

### `Cannot`
- **Occurrences:** 1
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Could`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not retrieve voices: {voice_error}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `call`
- **Occurrences:** 1
- **Context:** `print(f"Error during ElevenLabs API call: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `cannot`
- **Occurrences:** 1
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `channels`
- **Occurrences:** 3
- **Context:** `channels = audio_segment.channels`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `chunk`
- **Occurrences:** 3
- **Context:** `for chunk in audio_generator:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `client`
- **Occurrences:** 8
- **Context:** `from elevenlabs.client import ElevenLabs`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `combine_audio_segments`
- **Occurrences:** 2
- **Context:** `def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate:...`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `combined`
- **Occurrences:** 6
- **Context:** `combined = np.concatenate(audio_segments) if audio_segments else np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `combined_with_silence`
- **Occurrences:** 4
- **Context:** `combined_with_silence = []`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `concatenate`
- **Occurrences:** 2
- **Context:** `combined = np.concatenate(audio_segments) if audio_segments else np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `connection`
- **Occurrences:** 1
- **Context:** `print(f"API connection successful. Found {len(voices)} available voices.")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `could`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not retrieve voices: {voice_error}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `create_podcast`
- **Occurrences:** 1
- **Context:** `def create_podcast(`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `create_silence_audio`
- **Occurrences:** 2
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## D

### `def`
- **Occurrences:** 5
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `determined_sampling_rate`
- **Occurrences:** 9
- **Context:** `determined_sampling_rate = -1`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `voice_map: dict = {1: "Rachel", 2: "Adam"},`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `dirname`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `dtype`
- **Occurrences:** 4
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `during`
- **Occurrences:** 1
- **Context:** `print(f"Error during ElevenLabs API call: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## E

### `ElevenLabs`
- **Occurrences:** 6
- **Context:** `from elevenlabs.client import ElevenLabs`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Error`
- **Occurrences:** 4
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Exception`
- **Occurrences:** 8
- **Context:** `except Exception as e:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `eleven_multilingual_v2`
- **Occurrences:** 2
- **Context:** `TEXT_TO_SPEECH_MODEL = "eleven_multilingual_v2"`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `elevenlabs`
- **Occurrences:** 6
- **Context:** `from elevenlabs.client import ElevenLabs`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `elevenlabs.client`
- **Occurrences:** 1
- **Context:** `from elevenlabs.client import ElevenLabs`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `elevenlabs_model`
- **Occurrences:** 2
- **Context:** `elevenlabs_model: str = "eleven_multilingual_v2",`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif determined_sampling_rate != segment_rate:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `entries`
- **Occurrences:** 4
- **Context:** `entries = script.entries if hasattr(script, "entries") else script`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `entry`
- **Occurrences:** 6
- **Context:** `for i, entry in enumerate(entries):`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `entry_text`
- **Occurrences:** 3
- **Context:** `entry_text = entry.text`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `enumerate`
- **Occurrences:** 2
- **Context:** `for i, segment in enumerate(audio_segments):`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `error`
- **Occurrences:** 4
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `except`
- **Occurrences:** 10
- **Context:** `except Exception as e:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `exception`
- **Occurrences:** 8
- **Context:** `except Exception as e:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `exist_ok`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `exists`
- **Occurrences:** 2
- **Context:** `if os.path.exists(temp_path):`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `export`
- **Occurrences:** 1
- **Context:** `sound.export(wav_path, format="wav")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## F

### `Failed`
- **Occurrences:** 2
- **Context:** `print(f"Pydub processing failed: {pydub_error}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Fatal`
- **Occurrences:** 1
- **Context:** `print(f"Fatal Error: Failed to initialize ElevenLabs client: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Found`
- **Occurrences:** 2
- **Context:** `print(f"No voice found for speaker_id {speaker_id}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `failed`
- **Occurrences:** 2
- **Context:** `print(f"Pydub processing failed: {pydub_error}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `fatal`
- **Occurrences:** 1
- **Context:** `print(f"Fatal Error: Failed to initialize ElevenLabs client: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `file`
- **Occurrences:** 2
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `float`
- **Occurrences:** 4
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `float32`
- **Occurrences:** 5
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `sound.export(wav_path, format="wav")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `found`
- **Occurrences:** 2
- **Context:** `print(f"No voice found for speaker_id {speaker_id}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `frame_rate`
- **Occurrences:** 3
- **Context:** `frame_rate = audio_segment.frame_rate`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `from_mp3`
- **Occurrences:** 2
- **Context:** `audio_segment = AudioSegment.from_mp3(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `full_audio`
- **Occurrences:** 3
- **Context:** `full_audio = combine_audio_segments(generated_segments, silence_duration, determined_sampling_rate)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## G

### `generate`
- **Occurrences:** 1
- **Context:** `audio_generator = client.generate(`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `generated_segments`
- **Occurrences:** 4
- **Context:** `generated_segments = []`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `generation`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `get`
- **Occurrences:** 1
- **Context:** `voice_name_or_id = voice_map.get(speaker_id)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `get_all`
- **Occurrences:** 1
- **Context:** `voices = client.voices.get_all()`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `get_array_of_samples`
- **Occurrences:** 1
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## H

### `hardcoded`
- **Occurrences:** 1
- **Context:** `print("Warning: Using hardcoded API key")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `hasattr`
- **Occurrences:** 2
- **Context:** `entries = script.entries if hasattr(script, "entries") else script`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## I

### `ImportError`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `Invalid`
- **Occurrences:** 2
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `importerror`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `initialize`
- **Occurrences:** 1
- **Context:** `print(f"Fatal Error: Failed to initialize ElevenLabs client: {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `int`
- **Occurrences:** 7
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `invalid`
- **Occurrences:** 2
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `audio_data = b"".join(audio_chunks)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## K

### `key`
- **Occurrences:** 1
- **Context:** `print("Warning: Using hardcoded API key")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## L

### `List`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `lang_code`
- **Occurrences:** 1
- **Context:** `lang_code: str = "en",`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `len`
- **Occurrences:** 2
- **Context:** `if i < len(audio_segments) - 1:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `librosa`
- **Occurrences:** 2
- **Context:** `import librosa`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## M

### `makedirs`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `max`
- **Occurrences:** 1
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `max_amp`
- **Occurrences:** 3
- **Context:** `max_amp = np.max(np.abs(combined))`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `max_possible_value`
- **Occurrences:** 2
- **Context:** `max_possible_value = float(2 ** (8 * sample_width - 1))`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `mean`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `model`
- **Occurrences:** 1
- **Context:** `model=model_id,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `model_id`
- **Occurrences:** 3
- **Context:** `model_id: str = TEXT_TO_SPEECH_MODEL,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `mp3`
- **Occurrences:** 2
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## N

### `NamedTemporaryFile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `name`
- **Occurrences:** 1
- **Context:** `temp_path = temp_file.name`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `namedtemporaryfile`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `ndarray`
- **Occurrences:** 5
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `not`
- **Occurrences:** 7
- **Context:** `if not audio_segments:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## O

### `Optional`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `optional`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `orig_sr`
- **Occurrences:** 1
- **Context:** `orig_sr=segment_rate,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `output_path`
- **Occurrences:** 10
- **Context:** `def write_to_disk(output_path: str, audio_data: np.ndarray, sampling_rate: int) -> None:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## P

### `Pydub`
- **Occurrences:** 2
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `pass`
- **Occurrences:** 2
- **Context:** `pass`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `path`
- **Occurrences:** 4
- **Context:** `if os.path.exists(temp_path):`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `print`
- **Occurrences:** 10
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `print_exc`
- **Occurrences:** 1
- **Context:** `traceback.print_exc()`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `processing`
- **Occurrences:** 1
- **Context:** `print(f"Pydub processing failed: {pydub_error}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `pydub`
- **Occurrences:** 2
- **Context:** `from pydub import AudioSegment`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `pydub_available`
- **Occurrences:** 4
- **Context:** `pydub_available = True`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `pydub_error`
- **Occurrences:** 2
- **Context:** `except Exception as pydub_error:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## R

### `Rachel`
- **Occurrences:** 2
- **Context:** `voice_map={1: "Rachel", 2: "Adam"},`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `rachel`
- **Occurrences:** 2
- **Context:** `voice_map={1: "Rachel", 2: "Adam"},`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `rate`
- **Occurrences:** 2
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `read`
- **Occurrences:** 2
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `resample`
- **Occurrences:** 1
- **Context:** `segment_audio = librosa.resample(`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `reshape`
- **Occurrences:** 1
- **Context:** `samples = samples.reshape(-1, 2).mean(axis=1)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `result`
- **Occurrences:** 3
- **Context:** `result = text_to_speech_elevenlabs(`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `retrieve`
- **Occurrences:** 1
- **Context:** `print(f"Warning: Could not retrieve voices: {voice_error}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## S

### `sample_width`
- **Occurrences:** 3
- **Context:** `sample_width = audio_segment.sample_width`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `samplerate`
- **Occurrences:** 4
- **Context:** `audio_np, samplerate = sf.read(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `samples`
- **Occurrences:** 6
- **Context:** `samples = np.array(audio_segment.get_array_of_samples())`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `sampling`
- **Occurrences:** 2
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `sampling_rate`
- **Occurrences:** 12
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `script`
- **Occurrences:** 4
- **Context:** `script: Any,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `segment`
- **Occurrences:** 2
- **Context:** `for i, segment in enumerate(audio_segments):`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `segment_audio`
- **Occurrences:** 4
- **Context:** `segment_audio, segment_rate = result`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `segment_rate`
- **Occurrences:** 5
- **Context:** `segment_audio, segment_rate = result`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `silence`
- **Occurrences:** 3
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `silence_duration`
- **Occurrences:** 6
- **Context:** `def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `size`
- **Occurrences:** 1
- **Context:** `if full_audio.size == 0:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `sound`
- **Occurrences:** 2
- **Context:** `sound = AudioSegment.from_mp3(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `soundfile`
- **Occurrences:** 1
- **Context:** `import soundfile as sf`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `speaker`
- **Occurrences:** 3
- **Context:** `if hasattr(entry, "speaker"):`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `speaker_id`
- **Occurrences:** 8
- **Context:** `speaker_id: int,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `str`
- **Occurrences:** 8
- **Context:** `def write_to_disk(output_path: str, audio_data: np.ndarray, sampling_rate: int) -> None:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `stream`
- **Occurrences:** 1
- **Context:** `stream=True,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `if not text.strip():`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `successful`
- **Occurrences:** 1
- **Context:** `print(f"API connection successful. Found {len(voices)} available voices.")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `suffix`
- **Occurrences:** 1
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## T

### `Tuple`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `target_sr`
- **Occurrences:** 1
- **Context:** `target_sr=determined_sampling_rate,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `temp_file`
- **Occurrences:** 3
- **Context:** `with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `temp_path`
- **Occurrences:** 10
- **Context:** `temp_path = temp_file.name`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `tempfile`
- **Occurrences:** 2
- **Context:** `import tempfile`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `text`
- **Occurrences:** 7
- **Context:** `text: str,`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `text_to_speech_elevenlabs`
- **Occurrences:** 2
- **Context:** `def text_to_speech_elevenlabs(`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `text_to_speech_model`
- **Occurrences:** 2
- **Context:** `TEXT_TO_SPEECH_MODEL = "eleven_multilingual_v2"`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `traceback`
- **Occurrences:** 2
- **Context:** `import traceback`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `try`
- **Occurrences:** 9
- **Context:** `try:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `tuple`
- **Occurrences:** 2
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Tuple, Optional, Any`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## U

### `Using`
- **Occurrences:** 1
- **Context:** `print("Warning: Using hardcoded API key")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `unlink`
- **Occurrences:** 5
- **Context:** `os.unlink(temp_path)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `print("Warning: Using hardcoded API key")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## V

### `voice`
- **Occurrences:** 2
- **Context:** `print(f"No voice found for speaker_id {speaker_id}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `voice_error`
- **Occurrences:** 2
- **Context:** `except Exception as voice_error:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `voice_map`
- **Occurrences:** 5
- **Context:** `voice_map={1: "Rachel", 2: "Adam"},`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `voice_name_or_id`
- **Occurrences:** 3
- **Context:** `voice_name_or_id = voice_map.get(speaker_id)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `voices`
- **Occurrences:** 5
- **Context:** `voices = client.voices.get_all()`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## W

### `Warning`
- **Occurrences:** 3
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `warning`
- **Occurrences:** 3
- **Context:** `print(f"Warning: Invalid sampling rate ({sampling_rate}) for silence generation")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `wav`
- **Occurrences:** 2
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `wav_path`
- **Occurrences:** 4
- **Context:** `wav_path = temp_path.replace(".mp3", ".wav")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `write`
- **Occurrences:** 3
- **Context:** `print(f"Error: Cannot write audio file with invalid sampling rate ({sampling_rate})")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `write_to_disk`
- **Occurrences:** 2
- **Context:** `def write_to_disk(output_path: str, audio_data: np.ndarray, sampling_rate: int) -> None:`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

### `writing`
- **Occurrences:** 1
- **Context:** `print(f"Error writing audio file '{output_path}': {e}")`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)


## Z

### `zeros`
- **Occurrences:** 4
- **Context:** `return np.zeros(0, dtype=np.float32)`
- **See:** [text_to_audio_elevenslab.py docs](./text_to_audio_elevenslab_docs.md)

