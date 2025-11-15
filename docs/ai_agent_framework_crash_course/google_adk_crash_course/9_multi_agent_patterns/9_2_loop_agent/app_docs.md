# app.py Documentation
**File Path:** `ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_2_loop_agent/app.py`
**Size:** 2543 bytes
**Last Modified:** 2025-11-15T12:51:46.021500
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
- **Lines:** 76
- **Characters:** 2536

## Source Code
```python
import streamlit as st
import asyncio
from agent import iterate_spec_until_acceptance


st.set_page_config(page_title="Loop Agent Demo", page_icon=":repeat:", layout="wide")

st.title("🔁 Iterative Plan Refiner (Loop Agent)")
st.markdown(
    """
This demo runs a LoopAgent that repeatedly executes sub-agents to iteratively refine a plan.

Loop characteristics:
- Executes its sub-agents sequentially in a loop
- Terminates when the session's `accepted` flag is set or after the target iterations
- Shares the same session state across iterations, so counters/flags persist
    """
)

user_id = "demo_loop_user"

st.header("Run an iterative refinement")
topic = st.text_area(
    "Topic",
    value="AI-powered customer support platform launch plan",
    height=100,
    placeholder="What plan/topic should be refined iteratively?",
)

col_a, col_b = st.columns([1, 1])
with col_a:
    target_iterations = st.number_input(
        "Target iterations (early stop possible)", min_value=1, max_value=20, value=3, step=1
    )
with col_b:
    st.caption(
        "Set a reasonable number of iterations. The loop may stop earlier if the session state flag `accepted` becomes True."
    )

if st.button("Run Loop Refinement", type="primary"):
    if topic.strip():
        st.info("Refining plan in a loop…")
        with st.spinner("Working…"):
            try:
                results = asyncio.run(
                    iterate_spec_until_acceptance(user_id, topic, int(target_iterations))
                )
                st.success("Loop finished")

                st.subheader("Final Refined Plan")
                st.write(results.get("final_plan", ""))

                st.subheader("Run Metadata")
                st.write({
                    "iterations": results.get("iterations"),
                    "stopped_reason": results.get("stopped_reason"),
                })
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.error("Please enter a topic")

with st.sidebar:
    st.header("How it works")
    st.markdown(
        """
        - Uses `LoopAgent` with 3 sub-agents:
          1) `plan_refiner` (LLM) refines the plan
          2) `increment_iteration` updates the iteration counter in session state
          3) `check_completion` escalates when done (accepted flag or target reached)
        - The same `InvocationContext` and session state are reused every iteration
        - The loop stops if `accepted` is True or the `target_iterations` is reached.
        """
    )



```

## Overview
This demo runs a LoopAgent that repeatedly executes sub-agents to iteratively refine a plan.

Loop characteristics:
- Executes its sub-agents sequentially in a loop
- Terminates when the session's `accepted` flag is set or after the target iterations
- Shares the same session state across iterations, so counters/flags persist
    

This Python file contains:
- 0 class(es)
- 0 function(s)
- 3 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `streamlit`
- `asyncio`
- `agent`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_2_loop_agent/` - [View folder docs](../ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_2_loop_agent/index.md)

**Potential test file:** `app_test.py`

