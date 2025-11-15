# benchmark.py Documentation
**File Path:** `rag_tutorials/agentic_rag_math_agent/app/benchmark.py`
**Size:** 1511 bytes
**Last Modified:** 2025-11-15T12:51:46.088501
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
- **Lines:** 51
- **Characters:** 1509

## Source Code
```python
# Add the project root to the Python path
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import time
from datetime import datetime
from rag.query_router import answer_math_question
from data.load_gsm8k_data import load_jeebench_dataset

def benchmark_math_agent(limit: int = 10):
    # ✅ Always filter math-only questions
    df = load_jeebench_dataset()
    df = df.head(limit)  # Limit the number of questions for benchmarking

    total = len(df)
    correct = 0
    results = []

    for idx, row in df.iterrows():
        question = row["question"]
        expected = row["gold"]
        start = time.time()

        try:
            response = answer_math_question(question)
            is_correct = expected.lower() in response.lower()
            if is_correct:
                correct += 1

            results.append({
                "Question": question,
                "Expected": expected,
                "Predicted": response,
                "Correct": is_correct,
                "TimeTakenSec": round(time.time() - start, 2)
            })

        except Exception as e:
            results.append({
                "Question": question,
                "Expected": expected,
                "Predicted": f"Error: {e}",
                "Correct": False,
                "TimeTakenSec": None
            })

    df_result = pd.DataFrame(results)
    accuracy = correct / total * 100
    return df_result, accuracy

```

## Overview

This Python file contains:
- 0 class(es)
- 1 function(s)
- 7 import statement(s)

## Detailed Analysis

### Top-Level Functions
- **`benchmark_math_agent(limit: int = 10)`**

## Dependencies
- `sys`
- `os`
- `pandas`
- `time`
- `datetime`
- `rag.query_router`
- `data.load_gsm8k_data`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `rag_tutorials/agentic_rag_math_agent/app/` - [View folder docs](../rag_tutorials/agentic_rag_math_agent/app/index.md)

**Potential test file:** `benchmark_test.py`

