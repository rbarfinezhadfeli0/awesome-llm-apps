# tts_kokoro_test.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tests/tts_kokoro_test.py`
**Size:** 1977 bytes
**Last Modified:** 2025-11-15T12:51:45.635494
**Extension:** `.py`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Python Script
- **Lines:** 60
- **Characters:** 1877

## Source Code
```python
import os
import soundfile as sf
import platform
import time
import warnings


os.environ["PYTHONWARNINGS"] = "ignore"
os.environ["TORCH_CPP_LOG_LEVEL"] = "ERROR"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
warnings.filterwarnings("ignore")

from kokoro import KPipeline


def play_audio(file_path):
    system = platform.system()
    try:
        if system == "Darwin":
            os.system(f"afplay {file_path}")
        elif system == "Linux":
            os.system(f"aplay {file_path}")
        elif system == "Windows":
            os.system(f'start "" "{file_path}"')
        else:
            print(f"Audio saved to {file_path} (auto-play not supported on this system)")
    except Exception as e:
        print(f"Failed to auto-play audio: {e}")
        print(f"Audio saved to {file_path}")


print("Testing Kokoro TTS in English and Hindi...")

print("\n=== Testing English ===")
pipeline_en = KPipeline(lang_code="a")
english_text = "This is a test of the Kokoro text-to-speech system in English."
generator_en = pipeline_en(english_text, voice="af_heart")

for i, (gs, ps, audio) in enumerate(generator_en):
    output_file = f"english_sample_{i}.wav"
    sf.write(output_file, audio, 24000)
    print(f"Generated English audio: {output_file}")
    print(f"Text: {gs}")
    play_audio(output_file)
    time.sleep(2)

print("\n=== Testing Hindi ===")
pipeline_hi = KPipeline(lang_code="h")
hindi_text = "यह हिंदी में कोकोरो टेक्स्ट-टू-स्पीच सिस्टम का एक परीक्षण है।"
generator_hi = pipeline_hi(hindi_text, voice="af_heart")

for i, (gs, ps, audio) in enumerate(generator_hi):
    output_file = f"hindi_sample_{i}.wav"
    sf.write(output_file, audio, 24000)
    print(f"Generated Hindi audio: {output_file}")
    print(f"Text: {gs}")
    play_audio(output_file)
    time.sleep(2)

print("\nTest completed. Audio files have been generated and should have auto-played.")

```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 6 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`play_audio(file_path)`**

## Dependencies
- `os`
- `soundfile`
- `platform`
- `time`
- `warnings`
- `kokoro`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tests/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tests/index.md)

**Potential test file:** `tts_kokoro_test_test.py`

