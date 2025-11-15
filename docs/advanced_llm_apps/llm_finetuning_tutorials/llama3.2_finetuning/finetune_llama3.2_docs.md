# finetune_llama3.2.py Documentation
**File Path:** `advanced_llm_apps/llm_finetuning_tutorials/llama3.2_finetuning/finetune_llama3.2.py`
**Size:** 1621 bytes
**Last Modified:** 2025-11-15T12:51:45.906498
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
- **Characters:** 1621

## Source Code
```python
import torch
from unsloth import FastLanguageModel
from datasets import load_dataset
from trl import SFTTrainer
from transformers import TrainingArguments
from unsloth.chat_templates import get_chat_template, standardize_sharegpt

# Load model and tokenizer
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/Llama-3.2-3B-Instruct",
    max_seq_length=2048, load_in_4bit=True,
)

# Add LoRA adapters
model = FastLanguageModel.get_peft_model(
    model, r=16,
    target_modules=[
        "q_proj", "k_proj", "v_proj", "o_proj",
        "gate_proj", "up_proj", "down_proj"
    ],
)

# Set up chat template and prepare dataset
tokenizer = get_chat_template(tokenizer, chat_template="llama-3.1")
dataset = load_dataset("mlabonne/FineTome-100k", split="train")
dataset = standardize_sharegpt(dataset)
dataset = dataset.map(
    lambda examples: {
        "text": [
            tokenizer.apply_chat_template(convo, tokenize=False)
            for convo in examples["conversations"]
        ]
    },
    batched=True
)

# Set up trainer
trainer = SFTTrainer(
    model=model,
    train_dataset=dataset,
    dataset_text_field="text",
    max_seq_length=2048,
    args=TrainingArguments(
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        warmup_steps=5,
        max_steps=60,
        learning_rate=2e-4,
        fp16=not torch.cuda.is_bf16_supported(),
        bf16=torch.cuda.is_bf16_supported(),
        logging_steps=1,
        output_dir="outputs",
    ),
)

# Train the model
trainer.train()

# Save the finetuned model
model.save_pretrained("finetuned_model")
```

## Overview

This Python file contains:
- 0 class(es)
- 0 function(s)
- 6 import statement(s)

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
- `torch`
- `unsloth`
- `datasets`
- `trl`
- `transformers`
- `unsloth.chat_templates`

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_llm_apps/llm_finetuning_tutorials/llama3.2_finetuning/` - [View folder docs](../advanced_llm_apps/llm_finetuning_tutorials/llama3.2_finetuning/index.md)

**Potential test file:** `finetune_llama3.2_test.py`

