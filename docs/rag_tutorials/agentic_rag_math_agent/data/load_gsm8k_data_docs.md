# load_gsm8k_data.py Documentation
**File Path:** `rag_tutorials/agentic_rag_math_agent/data/load_gsm8k_data.py`
**Size:** 264 bytes
**Last Modified:** 2025-11-15T12:51:46.090501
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
- **Lines:** 9
- **Characters:** 264

## Source Code
```python
import pandas as pd

def load_jeebench_dataset():
    df = pd.read_json("hf://datasets/daman1209arora/jeebench/test.json")
    df = df[df["subject"].str.lower() == "math"]
    return df[['question', 'gold']]

if __name__ == "__main__":
    load_jeebench_dataset()

```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 1 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`load_jeebench_dataset()`**

## Dependencies
- `pandas`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `rag_tutorials/agentic_rag_math_agent/data/` - [View folder docs](../rag_tutorials/agentic_rag_math_agent/data/index.md)

**Potential test file:** `load_gsm8k_data_test.py`

