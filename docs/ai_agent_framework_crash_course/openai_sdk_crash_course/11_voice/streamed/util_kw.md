# util.py - Keywords

**File:** `ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/streamed/util.py`

**Total Keywords:** 206


## A

### `Add`
- **Occurrences:** 2
- **Context:** `"""Add audio data to be played immediately."""`
- **See:** [util.py docs](./util_docs.md)

### `Args`
- **Occurrences:** 4
- **Context:** `Args:`
- **See:** [util.py docs](./util_docs.md)

### `Audio`
- **Occurrences:** 34
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)

### `AudioPlayer`
- **Occurrences:** 1
- **Context:** `class AudioPlayer:`
- **See:** [util.py docs](./util_docs.md)

### `add`
- **Occurrences:** 2
- **Context:** `"""Add audio data to be played immediately."""`
- **See:** [util.py docs](./util_docs.md)

### `add_audio`
- **Occurrences:** 1
- **Context:** `def add_audio(self, audio_data: np.ndarray):`
- **See:** [util.py docs](./util_docs.md)

### `append`
- **Occurrences:** 1
- **Context:** `self._audio_queue.append(audio_chunk)`
- **See:** [util.py docs](./util_docs.md)

### `args`
- **Occurrences:** 4
- **Context:** `Args:`
- **See:** [util.py docs](./util_docs.md)

### `array`
- **Occurrences:** 6
- **Context:** `Recorded audio as numpy array`
- **See:** [util.py docs](./util_docs.md)

### `astype`
- **Occurrences:** 4
- **Context:** `audio_chunk = indata.copy().flatten().astype(self.dtype)`
- **See:** [util.py docs](./util_docs.md)

### `audio`
- **Occurrences:** 34
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)

### `audio_chunk`
- **Occurrences:** 2
- **Context:** `audio_chunk = indata.copy().flatten().astype(self.dtype)`
- **See:** [util.py docs](./util_docs.md)

### `audio_data`
- **Occurrences:** 11
- **Context:** `def add_audio(self, audio_data: np.ndarray):`
- **See:** [util.py docs](./util_docs.md)

### `audioplayer`
- **Occurrences:** 1
- **Context:** `class AudioPlayer:`
- **See:** [util.py docs](./util_docs.md)

### `available`
- **Occurrences:** 2
- **Context:** `"""Get the next available audio chunk."""`
- **See:** [util.py docs](./util_docs.md)


## B

### `blocksize`
- **Occurrences:** 1
- **Context:** `blocksize=self.chunk_size,`
- **See:** [util.py docs](./util_docs.md)

### `bool`
- **Occurrences:** 1
- **Context:** `def has_audio(self) -> bool:`
- **See:** [util.py docs](./util_docs.md)

### `buffer`
- **Occurrences:** 2
- **Context:** `Create a buffer of silence for the specified duration.`
- **See:** [util.py docs](./util_docs.md)


## C

### `Callback`
- **Occurrences:** 2
- **Context:** `callback=self._audio_callback`
- **See:** [util.py docs](./util_docs.md)

### `Check`
- **Occurrences:** 1
- **Context:** `"""Check if there's audio data available."""`
- **See:** [util.py docs](./util_docs.md)

### `Context`
- **Occurrences:** 4
- **Context:** `"""Context manager entry - start the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `Convert`
- **Occurrences:** 3
- **Context:** `# Convert to the correct format and add to queue`
- **See:** [util.py docs](./util_docs.md)

### `Create`
- **Occurrences:** 1
- **Context:** `Create a buffer of silence for the specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `Ctrl`
- **Occurrences:** 1
- **Context:** `print(f"🎤 Recording audio for {duration} seconds... Press Ctrl+C to stop early.")`
- **See:** [util.py docs](./util_docs.md)

### `callback`
- **Occurrences:** 2
- **Context:** `callback=self._audio_callback`
- **See:** [util.py docs](./util_docs.md)

### `captured`
- **Occurrences:** 1
- **Context:** `# Return empty array if no recording was captured`
- **See:** [util.py docs](./util_docs.md)

### `captures`
- **Occurrences:** 1
- **Context:** `"""A streaming audio recorder that captures audio in real-time."""`
- **See:** [util.py docs](./util_docs.md)

### `channels`
- **Occurrences:** 16
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `"""Check if there's audio data available."""`
- **See:** [util.py docs](./util_docs.md)

### `chunk`
- **Occurrences:** 1
- **Context:** `"""Get the next available audio chunk."""`
- **See:** [util.py docs](./util_docs.md)

### `chunk_size`
- **Occurrences:** 4
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16, chunk_size: int = 10...`
- **See:** [util.py docs](./util_docs.md)

### `class`
- **Occurrences:** 2
- **Context:** `class AudioPlayer:`
- **See:** [util.py docs](./util_docs.md)

### `close`
- **Occurrences:** 4
- **Context:** `"""Context manager exit - stop and close the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `complete`
- **Occurrences:** 1
- **Context:** `# Wait for recording to complete`
- **See:** [util.py docs](./util_docs.md)

### `completed`
- **Occurrences:** 1
- **Context:** `print("✅ Recording completed!")`
- **See:** [util.py docs](./util_docs.md)

### `context`
- **Occurrences:** 4
- **Context:** `"""Context manager entry - start the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `convert`
- **Occurrences:** 3
- **Context:** `# Convert to the correct format and add to queue`
- **See:** [util.py docs](./util_docs.md)

### `copy`
- **Occurrences:** 1
- **Context:** `audio_chunk = indata.copy().flatten().astype(self.dtype)`
- **See:** [util.py docs](./util_docs.md)

### `correct`
- **Occurrences:** 1
- **Context:** `# Convert to the correct format and add to queue`
- **See:** [util.py docs](./util_docs.md)

### `create`
- **Occurrences:** 1
- **Context:** `Create a buffer of silence for the specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `create_silence`
- **Occurrences:** 1
- **Context:** `def create_silence(duration: float = 1.0, sample_rate: int = 24000, dtype=np.int16) -> np.ndarray:`
- **See:** [util.py docs](./util_docs.md)

### `ctrl`
- **Occurrences:** 1
- **Context:** `print(f"🎤 Recording audio for {duration} seconds... Press Ctrl+C to stop early.")`
- **See:** [util.py docs](./util_docs.md)


## D

### `Duration`
- **Occurrences:** 11
- **Context:** `duration: float = 5.0,`
- **See:** [util.py docs](./util_docs.md)

### `data`
- **Occurrences:** 9
- **Context:** `"""Add audio data to be played immediately."""`
- **See:** [util.py docs](./util_docs.md)

### `def`
- **Occurrences:** 16
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `different`
- **Occurrences:** 1
- **Context:** `sample_rate: Target sample rate (will resample if different)`
- **See:** [util.py docs](./util_docs.md)

### `dtype`
- **Occurrences:** 33
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `duration`
- **Occurrences:** 11
- **Context:** `duration: float = 5.0,`
- **See:** [util.py docs](./util_docs.md)


## E

### `Event`
- **Occurrences:** 2
- **Context:** `self._stop_event = threading.Event()`
- **See:** [util.py docs](./util_docs.md)

### `Exception`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [util.py docs](./util_docs.md)

### `early`
- **Occurrences:** 1
- **Context:** `print(f"🎤 Recording audio for {duration} seconds... Press Ctrl+C to stop early.")`
- **See:** [util.py docs](./util_docs.md)

### `empty`
- **Occurrences:** 1
- **Context:** `# Return empty array if no recording was captured`
- **See:** [util.py docs](./util_docs.md)

### `end`
- **Occurrences:** 1
- **Context:** `filename: Output filename (should end with .wav)`
- **See:** [util.py docs](./util_docs.md)

### `entry`
- **Occurrences:** 2
- **Context:** `"""Context manager entry - start the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `print(f"[error] Failed to play audio: {e}")`
- **See:** [util.py docs](./util_docs.md)

### `event`
- **Occurrences:** 2
- **Context:** `self._stop_event = threading.Event()`
- **See:** [util.py docs](./util_docs.md)

### `exc_tb`
- **Occurrences:** 2
- **Context:** `def __exit__(self, exc_type, exc_val, exc_tb):`
- **See:** [util.py docs](./util_docs.md)

### `exc_type`
- **Occurrences:** 2
- **Context:** `def __exit__(self, exc_type, exc_val, exc_tb):`
- **See:** [util.py docs](./util_docs.md)

### `exc_val`
- **Occurrences:** 2
- **Context:** `def __exit__(self, exc_type, exc_val, exc_tb):`
- **See:** [util.py docs](./util_docs.md)

### `except`
- **Occurrences:** 7
- **Context:** `except Exception as e:`
- **See:** [util.py docs](./util_docs.md)

### `exception`
- **Occurrences:** 4
- **Context:** `except Exception as e:`
- **See:** [util.py docs](./util_docs.md)

### `exit`
- **Occurrences:** 2
- **Context:** `"""Context manager exit - stop and close the audio stream."""`
- **See:** [util.py docs](./util_docs.md)


## F

### `Failed`
- **Occurrences:** 4
- **Context:** `print(f"[error] Failed to play audio: {e}")`
- **See:** [util.py docs](./util_docs.md)

### `failed`
- **Occurrences:** 4
- **Context:** `print(f"[error] Failed to play audio: {e}")`
- **See:** [util.py docs](./util_docs.md)

### `file`
- **Occurrences:** 2
- **Context:** `Save audio data to a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `filename`
- **Occurrences:** 9
- **Context:** `def save_audio(audio_data: np.ndarray, filename: str, sample_rate: int = 24000):`
- **See:** [util.py docs](./util_docs.md)

### `flatten`
- **Occurrences:** 2
- **Context:** `audio_chunk = indata.copy().flatten().astype(self.dtype)`
- **See:** [util.py docs](./util_docs.md)

### `float`
- **Occurrences:** 2
- **Context:** `duration: float = 5.0,`
- **See:** [util.py docs](./util_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `# Convert to the correct format and add to queue`
- **See:** [util.py docs](./util_docs.md)

### `frames`
- **Occurrences:** 1
- **Context:** `def _audio_callback(self, indata, frames, time, status):`
- **See:** [util.py docs](./util_docs.md)

### `function`
- **Occurrences:** 1
- **Context:** `"""Callback function for audio input stream."""`
- **See:** [util.py docs](./util_docs.md)


## G

### `Get`
- **Occurrences:** 1
- **Context:** `"""Get the next available audio chunk."""`
- **See:** [util.py docs](./util_docs.md)

### `get`
- **Occurrences:** 1
- **Context:** `"""Get the next available audio chunk."""`
- **See:** [util.py docs](./util_docs.md)

### `get_audio_chunk`
- **Occurrences:** 1
- **Context:** `def get_audio_chunk(self) -> Optional[np.ndarray]:`
- **See:** [util.py docs](./util_docs.md)


## H

### `has_audio`
- **Occurrences:** 1
- **Context:** `def has_audio(self) -> bool:`
- **See:** [util.py docs](./util_docs.md)


## I

### `ImportError`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [util.py docs](./util_docs.md)

### `Input`
- **Occurrences:** 3
- **Context:** `"""Callback function for audio input stream."""`
- **See:** [util.py docs](./util_docs.md)

### `InputStream`
- **Occurrences:** 2
- **Context:** `self.stream: Optional[sd.InputStream] = None`
- **See:** [util.py docs](./util_docs.md)

### `Install`
- **Occurrences:** 4
- **Context:** `print("❌ soundfile package required for saving audio. Install with: pip install soundfile")`
- **See:** [util.py docs](./util_docs.md)

### `immediately`
- **Occurrences:** 1
- **Context:** `"""Add audio data to be played immediately."""`
- **See:** [util.py docs](./util_docs.md)

### `importerror`
- **Occurrences:** 2
- **Context:** `except ImportError:`
- **See:** [util.py docs](./util_docs.md)

### `indata`
- **Occurrences:** 2
- **Context:** `def _audio_callback(self, indata, frames, time, status):`
- **See:** [util.py docs](./util_docs.md)

### `input`
- **Occurrences:** 3
- **Context:** `"""Callback function for audio input stream."""`
- **See:** [util.py docs](./util_docs.md)

### `inputstream`
- **Occurrences:** 2
- **Context:** `self.stream: Optional[sd.InputStream] = None`
- **See:** [util.py docs](./util_docs.md)

### `install`
- **Occurrences:** 4
- **Context:** `print("❌ soundfile package required for saving audio. Install with: pip install soundfile")`
- **See:** [util.py docs](./util_docs.md)

### `int`
- **Occurrences:** 13
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `int16`
- **Occurrences:** 7
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `is_set`
- **Occurrences:** 1
- **Context:** `if self.stream and not self._stop_event.is_set():`
- **See:** [util.py docs](./util_docs.md)


## K

### `KeyboardInterrupt`
- **Occurrences:** 1
- **Context:** `except KeyboardInterrupt:`
- **See:** [util.py docs](./util_docs.md)

### `keyboardinterrupt`
- **Occurrences:** 1
- **Context:** `except KeyboardInterrupt:`
- **See:** [util.py docs](./util_docs.md)


## L

### `Load`
- **Occurrences:** 2
- **Context:** `Load audio data from a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `Lock`
- **Occurrences:** 1
- **Context:** `self._lock = threading.Lock()`
- **See:** [util.py docs](./util_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `return len(self._audio_queue) > 0`
- **See:** [util.py docs](./util_docs.md)

### `librosa`
- **Occurrences:** 4
- **Context:** `import librosa`
- **See:** [util.py docs](./util_docs.md)

### `load`
- **Occurrences:** 2
- **Context:** `Load audio data from a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `load_audio`
- **Occurrences:** 1
- **Context:** `def load_audio(filename: str, sample_rate: int = 24000, dtype=np.int16) -> np.ndarray:`
- **See:** [util.py docs](./util_docs.md)

### `loading`
- **Occurrences:** 1
- **Context:** `print("❌ soundfile and librosa packages required for loading audio.")`
- **See:** [util.py docs](./util_docs.md)

### `locals`
- **Occurrences:** 1
- **Context:** `if 'recording' in locals():`
- **See:** [util.py docs](./util_docs.md)

### `lock`
- **Occurrences:** 1
- **Context:** `self._lock = threading.Lock()`
- **See:** [util.py docs](./util_docs.md)


## M

### `manager`
- **Occurrences:** 4
- **Context:** `"""Context manager entry - start the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `microphone`
- **Occurrences:** 1
- **Context:** `Record audio from the microphone for a specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `mono`
- **Occurrences:** 1
- **Context:** `# Convert to 1D array if mono`
- **See:** [util.py docs](./util_docs.md)


## N

### `Number`
- **Occurrences:** 1
- **Context:** `channels: Number of audio channels`
- **See:** [util.py docs](./util_docs.md)

### `ndarray`
- **Occurrences:** 6
- **Context:** `def add_audio(self, audio_data: np.ndarray):`
- **See:** [util.py docs](./util_docs.md)

### `necessary`
- **Occurrences:** 1
- **Context:** `# Resample if necessary`
- **See:** [util.py docs](./util_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `"""Get the next available audio chunk."""`
- **See:** [util.py docs](./util_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `if self.stream and not self._stop_event.is_set():`
- **See:** [util.py docs](./util_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `print("Say something now!")`
- **See:** [util.py docs](./util_docs.md)

### `number`
- **Occurrences:** 1
- **Context:** `channels: Number of audio channels`
- **See:** [util.py docs](./util_docs.md)

### `numpy`
- **Occurrences:** 5
- **Context:** `import numpy as np`
- **See:** [util.py docs](./util_docs.md)


## O

### `Optional`
- **Occurrences:** 4
- **Context:** `from typing import Optional`
- **See:** [util.py docs](./util_docs.md)

### `Output`
- **Occurrences:** 1
- **Context:** `filename: Output filename (should end with .wav)`
- **See:** [util.py docs](./util_docs.md)

### `OutputStream`
- **Occurrences:** 2
- **Context:** `self.stream: Optional[sd.OutputStream] = None`
- **See:** [util.py docs](./util_docs.md)

### `optional`
- **Occurrences:** 4
- **Context:** `from typing import Optional`
- **See:** [util.py docs](./util_docs.md)

### `orig_sr`
- **Occurrences:** 1
- **Context:** `audio_data = librosa.resample(audio_data, orig_sr=original_sr, target_sr=sample_rate)`
- **See:** [util.py docs](./util_docs.md)

### `original_sr`
- **Occurrences:** 3
- **Context:** `audio_data, original_sr = sf.read(filename)`
- **See:** [util.py docs](./util_docs.md)

### `output`
- **Occurrences:** 1
- **Context:** `filename: Output filename (should end with .wav)`
- **See:** [util.py docs](./util_docs.md)

### `outputstream`
- **Occurrences:** 2
- **Context:** `self.stream: Optional[sd.OutputStream] = None`
- **See:** [util.py docs](./util_docs.md)


## P

### `Press`
- **Occurrences:** 1
- **Context:** `print(f"🎤 Recording audio for {duration} seconds... Press Ctrl+C to stop early.")`
- **See:** [util.py docs](./util_docs.md)

### `package`
- **Occurrences:** 1
- **Context:** `print("❌ soundfile package required for saving audio. Install with: pip install soundfile")`
- **See:** [util.py docs](./util_docs.md)

### `packages`
- **Occurrences:** 1
- **Context:** `print("❌ soundfile and librosa packages required for loading audio.")`
- **See:** [util.py docs](./util_docs.md)

### `pip`
- **Occurrences:** 2
- **Context:** `print("❌ soundfile package required for saving audio. Install with: pip install soundfile")`
- **See:** [util.py docs](./util_docs.md)

### `play`
- **Occurrences:** 1
- **Context:** `print(f"[error] Failed to play audio: {e}")`
- **See:** [util.py docs](./util_docs.md)

### `playback`
- **Occurrences:** 1
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)

### `played`
- **Occurrences:** 1
- **Context:** `"""Add audio data to be played immediately."""`
- **See:** [util.py docs](./util_docs.md)

### `player`
- **Occurrences:** 2
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)

### `pop`
- **Occurrences:** 1
- **Context:** `return self._audio_queue.pop(0)`
- **See:** [util.py docs](./util_docs.md)

### `press`
- **Occurrences:** 1
- **Context:** `print(f"🎤 Recording audio for {duration} seconds... Press Ctrl+C to stop early.")`
- **See:** [util.py docs](./util_docs.md)

### `print`
- **Occurrences:** 13
- **Context:** `print(f"[error] Failed to play audio: {e}")`
- **See:** [util.py docs](./util_docs.md)


## Q

### `queue`
- **Occurrences:** 1
- **Context:** `# Convert to the correct format and add to queue`
- **See:** [util.py docs](./util_docs.md)


## R

### `Record`
- **Occurrences:** 2
- **Context:** `Record audio from the microphone for a specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `Recorded`
- **Occurrences:** 1
- **Context:** `Recorded audio as numpy array`
- **See:** [util.py docs](./util_docs.md)

### `Recording`
- **Occurrences:** 13
- **Context:** `duration: Recording duration in seconds`
- **See:** [util.py docs](./util_docs.md)

### `Resample`
- **Occurrences:** 3
- **Context:** `sample_rate: Target sample rate (will resample if different)`
- **See:** [util.py docs](./util_docs.md)

### `Returns`
- **Occurrences:** 3
- **Context:** `Returns:`
- **See:** [util.py docs](./util_docs.md)

### `rate`
- **Occurrences:** 4
- **Context:** `sample_rate: Audio sample rate (Hz)`
- **See:** [util.py docs](./util_docs.md)

### `read`
- **Occurrences:** 1
- **Context:** `audio_data, original_sr = sf.read(filename)`
- **See:** [util.py docs](./util_docs.md)

### `real`
- **Occurrences:** 2
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)

### `rec`
- **Occurrences:** 1
- **Context:** `recording = sd.rec(`
- **See:** [util.py docs](./util_docs.md)

### `record`
- **Occurrences:** 2
- **Context:** `Record audio from the microphone for a specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `record_audio`
- **Occurrences:** 1
- **Context:** `def record_audio(`
- **See:** [util.py docs](./util_docs.md)

### `recorded`
- **Occurrences:** 1
- **Context:** `Recorded audio as numpy array`
- **See:** [util.py docs](./util_docs.md)

### `recorder`
- **Occurrences:** 2
- **Context:** `"""A streaming audio recorder that captures audio in real-time."""`
- **See:** [util.py docs](./util_docs.md)

### `recording`
- **Occurrences:** 13
- **Context:** `duration: Recording duration in seconds`
- **See:** [util.py docs](./util_docs.md)

### `required`
- **Occurrences:** 2
- **Context:** `print("❌ soundfile package required for saving audio. Install with: pip install soundfile")`
- **See:** [util.py docs](./util_docs.md)

### `resample`
- **Occurrences:** 3
- **Context:** `sample_rate: Target sample rate (will resample if different)`
- **See:** [util.py docs](./util_docs.md)

### `returns`
- **Occurrences:** 3
- **Context:** `Returns:`
- **See:** [util.py docs](./util_docs.md)


## S

### `Save`
- **Occurrences:** 2
- **Context:** `Save audio data to a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `Say`
- **Occurrences:** 1
- **Context:** `print("Say something now!")`
- **See:** [util.py docs](./util_docs.md)

### `Silence`
- **Occurrences:** 3
- **Context:** `Create a buffer of silence for the specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `Stop`
- **Occurrences:** 10
- **Context:** `"""Context manager exit - stop and close the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `StreamedAudioRecorder`
- **Occurrences:** 1
- **Context:** `class StreamedAudioRecorder:`
- **See:** [util.py docs](./util_docs.md)

### `sample`
- **Occurrences:** 4
- **Context:** `sample_rate: Audio sample rate (Hz)`
- **See:** [util.py docs](./util_docs.md)

### `sample_rate`
- **Occurrences:** 27
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `samplerate`
- **Occurrences:** 3
- **Context:** `samplerate=self.sample_rate,`
- **See:** [util.py docs](./util_docs.md)

### `save`
- **Occurrences:** 2
- **Context:** `Save audio data to a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `save_audio`
- **Occurrences:** 1
- **Context:** `def save_audio(audio_data: np.ndarray, filename: str, sample_rate: int = 24000):`
- **See:** [util.py docs](./util_docs.md)

### `saved`
- **Occurrences:** 1
- **Context:** `print(f"✅ Audio saved to {filename}")`
- **See:** [util.py docs](./util_docs.md)

### `saving`
- **Occurrences:** 1
- **Context:** `print("❌ soundfile package required for saving audio. Install with: pip install soundfile")`
- **See:** [util.py docs](./util_docs.md)

### `say`
- **Occurrences:** 1
- **Context:** `print("Say something now!")`
- **See:** [util.py docs](./util_docs.md)

### `seconds`
- **Occurrences:** 3
- **Context:** `duration: Recording duration in seconds`
- **See:** [util.py docs](./util_docs.md)

### `self`
- **Occurrences:** 59
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `set`
- **Occurrences:** 3
- **Context:** `self._stop_event.set()`
- **See:** [util.py docs](./util_docs.md)

### `should`
- **Occurrences:** 1
- **Context:** `filename: Output filename (should end with .wav)`
- **See:** [util.py docs](./util_docs.md)

### `silence`
- **Occurrences:** 3
- **Context:** `Create a buffer of silence for the specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `simple`
- **Occurrences:** 1
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)

### `something`
- **Occurrences:** 1
- **Context:** `print("Say something now!")`
- **See:** [util.py docs](./util_docs.md)

### `sounddevice`
- **Occurrences:** 2
- **Context:** `import sounddevice as sd`
- **See:** [util.py docs](./util_docs.md)

### `soundfile`
- **Occurrences:** 6
- **Context:** `import soundfile as sf`
- **See:** [util.py docs](./util_docs.md)

### `specified`
- **Occurrences:** 2
- **Context:** `Record audio from the microphone for a specified duration.`
- **See:** [util.py docs](./util_docs.md)

### `start`
- **Occurrences:** 4
- **Context:** `"""Context manager entry - start the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `status`
- **Occurrences:** 4
- **Context:** `def _audio_callback(self, indata, frames, time, status):`
- **See:** [util.py docs](./util_docs.md)

### `stop`
- **Occurrences:** 10
- **Context:** `"""Context manager exit - stop and close the audio stream."""`
- **See:** [util.py docs](./util_docs.md)

### `stopped`
- **Occurrences:** 1
- **Context:** `print("\n⏹️ Recording stopped by user.")`
- **See:** [util.py docs](./util_docs.md)

### `str`
- **Occurrences:** 2
- **Context:** `def save_audio(audio_data: np.ndarray, filename: str, sample_rate: int = 24000):`
- **See:** [util.py docs](./util_docs.md)

### `stream`
- **Occurrences:** 19
- **Context:** `self.stream: Optional[sd.OutputStream] = None`
- **See:** [util.py docs](./util_docs.md)

### `streamedaudiorecorder`
- **Occurrences:** 1
- **Context:** `class StreamedAudioRecorder:`
- **See:** [util.py docs](./util_docs.md)

### `streaming`
- **Occurrences:** 1
- **Context:** `"""A streaming audio recorder that captures audio in real-time."""`
- **See:** [util.py docs](./util_docs.md)


## T

### `Target`
- **Occurrences:** 3
- **Context:** `sample_rate: Target sample rate (will resample if different)`
- **See:** [util.py docs](./util_docs.md)

### `target`
- **Occurrences:** 3
- **Context:** `sample_rate: Target sample rate (will resample if different)`
- **See:** [util.py docs](./util_docs.md)

### `target_sr`
- **Occurrences:** 1
- **Context:** `audio_data = librosa.resample(audio_data, orig_sr=original_sr, target_sr=sample_rate)`
- **See:** [util.py docs](./util_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `"""A streaming audio recorder that captures audio in real-time."""`
- **See:** [util.py docs](./util_docs.md)

### `there`
- **Occurrences:** 1
- **Context:** `"""Check if there's audio data available."""`
- **See:** [util.py docs](./util_docs.md)

### `threading`
- **Occurrences:** 4
- **Context:** `import threading`
- **See:** [util.py docs](./util_docs.md)

### `time`
- **Occurrences:** 6
- **Context:** `import time`
- **See:** [util.py docs](./util_docs.md)

### `try`
- **Occurrences:** 4
- **Context:** `try:`
- **See:** [util.py docs](./util_docs.md)

### `type`
- **Occurrences:** 3
- **Context:** `dtype: Audio data type`
- **See:** [util.py docs](./util_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Optional`
- **See:** [util.py docs](./util_docs.md)


## U

### `user`
- **Occurrences:** 1
- **Context:** `print("\n⏹️ Recording stopped by user.")`
- **See:** [util.py docs](./util_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `"""A simple audio player using sounddevice for real-time audio playback."""`
- **See:** [util.py docs](./util_docs.md)


## W

### `WAV`
- **Occurrences:** 3
- **Context:** `Save audio data to a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `Wait`
- **Occurrences:** 2
- **Context:** `# Wait for recording to complete`
- **See:** [util.py docs](./util_docs.md)

### `wait`
- **Occurrences:** 2
- **Context:** `# Wait for recording to complete`
- **See:** [util.py docs](./util_docs.md)

### `warning`
- **Occurrences:** 1
- **Context:** `print(f"[warning] Audio input status: {status}")`
- **See:** [util.py docs](./util_docs.md)

### `was`
- **Occurrences:** 1
- **Context:** `# Return empty array if no recording was captured`
- **See:** [util.py docs](./util_docs.md)

### `wav`
- **Occurrences:** 3
- **Context:** `Save audio data to a WAV file.`
- **See:** [util.py docs](./util_docs.md)

### `will`
- **Occurrences:** 1
- **Context:** `sample_rate: Target sample rate (will resample if different)`
- **See:** [util.py docs](./util_docs.md)

### `write`
- **Occurrences:** 2
- **Context:** `self.stream.write(audio_data)`
- **See:** [util.py docs](./util_docs.md)


## Z

### `zeros`
- **Occurrences:** 5
- **Context:** `return np.zeros(sample_rate, dtype=dtype)`
- **See:** [util.py docs](./util_docs.md)


## _

### `__enter__`
- **Occurrences:** 2
- **Context:** `def __enter__(self):`
- **See:** [util.py docs](./util_docs.md)

### `__exit__`
- **Occurrences:** 2
- **Context:** `def __exit__(self, exc_type, exc_val, exc_tb):`
- **See:** [util.py docs](./util_docs.md)

### `__init__`
- **Occurrences:** 2
- **Context:** `def __init__(self, sample_rate: int = 24000, channels: int = 1, dtype=np.int16):`
- **See:** [util.py docs](./util_docs.md)

### `_audio_callback`
- **Occurrences:** 2
- **Context:** `callback=self._audio_callback`
- **See:** [util.py docs](./util_docs.md)

### `_audio_queue`
- **Occurrences:** 5
- **Context:** `self._audio_queue = []`
- **See:** [util.py docs](./util_docs.md)

### `_lock`
- **Occurrences:** 4
- **Context:** `self._lock = threading.Lock()`
- **See:** [util.py docs](./util_docs.md)

### `_stop_event`
- **Occurrences:** 6
- **Context:** `self._stop_event = threading.Event()`
- **See:** [util.py docs](./util_docs.md)

