# text_to_audio_kokoro.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/text_to_audio_kokoro.py`

**Total Keywords:** 98


## .

### `.translate_podcast`
- **Occurrences:** 0
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## A

### `Any`
- **Occurrences:** 3
- **Context:** `from typing import List, Any`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `abs`
- **Occurrences:** 3
- **Context:** `if np.max(np.abs(audio_chunk)) > 0:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `abspath`
- **Occurrences:** 1
- **Context:** `output_path = os.path.abspath(output_path)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `af_heart`
- **Occurrences:** 1
- **Context:** `voices = {1: "af_heart", 2: "bm_lewis"}`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `any`
- **Occurrences:** 3
- **Context:** `from typing import List, Any`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `append`
- **Occurrences:** 4
- **Context:** `audio_chunks.append(audio_chunk)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `array`
- **Occurrences:** 1
- **Context:** `audio_chunk = np.array(audio, dtype=np.float32)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `audio`
- **Occurrences:** 3
- **Context:** `for _, _, audio in pipeline(text, voice=voice, speed=1.0):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `audio_chunk`
- **Occurrences:** 6
- **Context:** `audio_chunk = np.array(audio, dtype=np.float32)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `audio_chunks`
- **Occurrences:** 4
- **Context:** `audio_chunks = []`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `audio_segments`
- **Occurrences:** 9
- **Context:** `audio_segments = []`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## B

### `bm_lewis`
- **Occurrences:** 1
- **Context:** `voices = {1: "af_heart", 2: "bm_lewis"}`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## C

### `class`
- **Occurrences:** 1
- **Context:** `class ScriptEntry:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `combine_full_segments`
- **Occurrences:** 2
- **Context:** `def combine_full_segments(audio_segments: List[np.ndarray]) -> np.ndarray:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `concatenate`
- **Occurrences:** 2
- **Context:** `return np.concatenate(audio_chunks)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `create_audio_segments`
- **Occurrences:** 2
- **Context:** `def create_audio_segments(`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `create_podcast`
- **Occurrences:** 2
- **Context:** `def create_podcast(`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `create_slience_audio`
- **Occurrences:** 3
- **Context:** `def create_slience_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## D

### `def`
- **Occurrences:** 7
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `dict`
- **Occurrences:** 2
- **Context:** `text = entry["text"] if isinstance(entry, dict) else entry.text`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `dirname`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `dtype`
- **Occurrences:** 3
- **Context:** `return np.zeros(int(sampling_rate * silence_duration), dtype=np.float32)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## E

### `E402`
- **Occurrences:** 1
- **Context:** `# ruff: noqa: E402`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `ERROR`
- **Occurrences:** 1
- **Context:** `os.environ["TORCH_CPP_LOG_LEVEL"] = "ERROR"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `Exception`
- **Occurrences:** 1
- **Context:** `except Exception:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `e402`
- **Occurrences:** 1
- **Context:** `# ruff: noqa: E402`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `entries`
- **Occurrences:** 4
- **Context:** `entries = script if isinstance(script, list) else script.entries`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `entry`
- **Occurrences:** 7
- **Context:** `for entry in entries:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `environ`
- **Occurrences:** 3
- **Context:** `os.environ["PYTHONWARNINGS"] = "ignore"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `os.environ["TORCH_CPP_LOG_LEVEL"] = "ERROR"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `except`
- **Occurrences:** 1
- **Context:** `except Exception:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `exception`
- **Occurrences:** 1
- **Context:** `except Exception:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `exist_ok`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## F

### `fallback_silence`
- **Occurrences:** 2
- **Context:** `fallback_silence = create_slience_audio(len(text) * 0.1, sampling_rate)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `filterwarnings`
- **Occurrences:** 1
- **Context:** `warnings.filterwarnings("ignore")`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `float`
- **Occurrences:** 3
- **Context:** `def create_slience_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `float32`
- **Occurrences:** 3
- **Context:** `return np.zeros(int(sampling_rate * silence_duration), dtype=np.float32)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `full_audio`
- **Occurrences:** 9
- **Context:** `full_audio = np.concatenate(audio_segments)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## H

### `hf_alpha`
- **Occurrences:** 1
- **Context:** `voices = {1: "hf_alpha", 2: "hm_omega"}`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `hm_omega`
- **Occurrences:** 1
- **Context:** `voices = {1: "hf_alpha", 2: "hm_omega"}`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## I

### `ignore`
- **Occurrences:** 2
- **Context:** `os.environ["PYTHONWARNINGS"] = "ignore"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `int`
- **Occurrences:** 8
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `isinstance`
- **Occurrences:** 4
- **Context:** `entries = script if isinstance(script, list) else script.entries`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## K

### `KPipeline`
- **Occurrences:** 4
- **Context:** `from kokoro import KPipeline`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `kokoro`
- **Occurrences:** 1
- **Context:** `from kokoro import KPipeline`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `kpipeline`
- **Occurrences:** 4
- **Context:** `from kokoro import KPipeline`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## L

### `List`
- **Occurrences:** 5
- **Context:** `from typing import List, Any`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `lang_code`
- **Occurrences:** 12
- **Context:** `def text_to_speech(pipeline: KPipeline, text: str, speaker_id: int, sampling_rate: int, lang_code: s...`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `len`
- **Occurrences:** 2
- **Context:** `if len(segment_audio) > 0:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `list`
- **Occurrences:** 5
- **Context:** `from typing import List, Any`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## M

### `makedirs`
- **Occurrences:** 1
- **Context:** `os.makedirs(os.path.dirname(output_path), exist_ok=True)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `max`
- **Occurrences:** 3
- **Context:** `if np.max(np.abs(audio_chunk)) > 0:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `max_amp`
- **Occurrences:** 3
- **Context:** `max_amp = np.max(np.abs(full_audio))`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## N

### `ndarray`
- **Occurrences:** 6
- **Context:** `def create_slience_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `noqa`
- **Occurrences:** 1
- **Context:** `# ruff: noqa: E402`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `not`
- **Occurrences:** 1
- **Context:** `if audio is not None:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `numpy`
- **Occurrences:** 1
- **Context:** `import numpy as np`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## O

### `output`
- **Occurrences:** 1
- **Context:** `create_podcast("", "output.wav")`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `output_path`
- **Occurrences:** 8
- **Context:** `def write_to_disk(output_path: str, full_audio: np.ndarray, sampling_rate: int) -> None:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## P

### `PYTHONWARNINGS`
- **Occurrences:** 1
- **Context:** `os.environ["PYTHONWARNINGS"] = "ignore"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `path`
- **Occurrences:** 2
- **Context:** `output_path = os.path.abspath(output_path)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `pcm_16`
- **Occurrences:** 1
- **Context:** `return sf.write(output_path, full_audio, sampling_rate, subtype="PCM_16")`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `pipeline`
- **Occurrences:** 6
- **Context:** `def text_to_speech(pipeline: KPipeline, text: str, speaker_id: int, sampling_rate: int, lang_code: s...`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `pythonwarnings`
- **Occurrences:** 1
- **Context:** `os.environ["PYTHONWARNINGS"] = "ignore"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## R

### `ruff`
- **Occurrences:** 1
- **Context:** `# ruff: noqa: E402`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## S

### `ScriptEntry`
- **Occurrences:** 1
- **Context:** `class ScriptEntry:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `sampling_rate`
- **Occurrences:** 13
- **Context:** `def create_slience_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `script`
- **Occurrences:** 11
- **Context:** `script: Any,`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `scriptentry`
- **Occurrences:** 1
- **Context:** `class ScriptEntry:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `segment_audio`
- **Occurrences:** 3
- **Context:** `segment_audio = text_to_speech(`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `self`
- **Occurrences:** 3
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `silence`
- **Occurrences:** 2
- **Context:** `silence = create_slience_audio(silence_duration, sampling_rate)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `silence_duration`
- **Occurrences:** 6
- **Context:** `def create_slience_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `soundfile`
- **Occurrences:** 1
- **Context:** `import soundfile as sf`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `speaker`
- **Occurrences:** 7
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `speaker_id`
- **Occurrences:** 2
- **Context:** `def text_to_speech(pipeline: KPipeline, text: str, speaker_id: int, sampling_rate: int, lang_code: s...`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `speed`
- **Occurrences:** 1
- **Context:** `for _, _, audio in pipeline(text, voice=voice, speed=1.0):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `str`
- **Occurrences:** 8
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `subtype`
- **Occurrences:** 1
- **Context:** `return sf.write(output_path, full_audio, sampling_rate, subtype="PCM_16")`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## T

### `text`
- **Occurrences:** 10
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `text_to_speech`
- **Occurrences:** 2
- **Context:** `def text_to_speech(pipeline: KPipeline, text: str, speaker_id: int, sampling_rate: int, lang_code: s...`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `tf_cpp_min_log_level`
- **Occurrences:** 1
- **Context:** `os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `torch_cpp_log_level`
- **Occurrences:** 1
- **Context:** `os.environ["TORCH_CPP_LOG_LEVEL"] = "ERROR"`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `translate_podcast`
- **Occurrences:** 1
- **Context:** `from .translate_podcast import translate_script`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `translate_script`
- **Occurrences:** 3
- **Context:** `from .translate_podcast import translate_script`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `try`
- **Occurrences:** 1
- **Context:** `try:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import List, Any`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## V

### `voice`
- **Occurrences:** 3
- **Context:** `voice = voices[speaker_id]`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `voices`
- **Occurrences:** 3
- **Context:** `voices = {1: "hf_alpha", 2: "hm_omega"}`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## W

### `warnings`
- **Occurrences:** 2
- **Context:** `import warnings`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `wav`
- **Occurrences:** 1
- **Context:** `create_podcast("", "output.wav")`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `write`
- **Occurrences:** 1
- **Context:** `return sf.write(output_path, full_audio, sampling_rate, subtype="PCM_16")`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `write_to_disk`
- **Occurrences:** 2
- **Context:** `def write_to_disk(output_path: str, full_audio: np.ndarray, sampling_rate: int) -> None:`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## Z

### `zeros`
- **Occurrences:** 2
- **Context:** `return np.zeros(int(sampling_rate * silence_duration), dtype=np.float32)`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)


## _

### `__init__`
- **Occurrences:** 1
- **Context:** `def __init__(self, text: str, speaker: int):`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [text_to_audio_kokoro.py docs](./text_to_audio_kokoro_docs.md)

