# pack_demo.py Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/pack_demo.py`
**Size:** 866 bytes
**Last Modified:** 2025-11-15T12:51:45.615493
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
- **Lines:** 25
- **Characters:** 862

## Source Code
```python
import os
import zipfile

SOURCE_DIRS = ["databases", "podcasts"]
OUTPUT_ZIP = "demo_content.zip"


def create_zip(source_dirs, output_zip):
    print("packing.....")
    """zip up each source directory into a single archive."""
    with zipfile.ZipFile(output_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for src in source_dirs:
            if not os.path.isdir(src):
                print(f"✗ source '{src}' not found, skipping.")
                continue
            for root, _, files in os.walk(src):
                for file in files:
                    full_path = os.path.join(root, file)
                    arcname = os.path.relpath(full_path, os.getcwd())
                    z.write(full_path, arcname)
    print(f"✓ created '{output_zip}' containing: {', '.join(source_dirs)}")


if __name__ == "__main__":
    create_zip(SOURCE_DIRS, OUTPUT_ZIP)

```

## Overview
zip up each source directory into a single archive.

This Python file contains:
- 0 class(es)
- 1 function(s)
- 2 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`create_zip(source_dirs, output_zip)`**

## Dependencies
- `os`
- `zipfile`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/index.md)

**Potential test file:** `pack_demo_test.py`

