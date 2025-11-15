# finetune_gemma3.py - Keywords

**File:** `advanced_llm_apps/llm_finetuning_tutorials/gemma3_finetuning/finetune_gemma3.py`

**Total Keywords:** 158


## A

### `Add`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Adjust`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Apply`
- **Occurrences:** 1
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `adapters`
- **Occurrences:** 2
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `adjust`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `apply`
- **Occurrences:** 1
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `apply_chat_template`
- **Occurrences:** 1
- **Context:** `lambda ex: {"text": [tokenizer.apply_chat_template(c, tokenize=False) for c in ex["conversations"]]}...`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `args=TrainingArguments(`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `attention`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## B

### `based`
- **Occurrences:** 1
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `batched`
- **Occurrences:** 1
- **Context:** `batched=True,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `bf16`
- **Occurrences:** 1
- **Context:** `bf16=use_bf16,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `bit`
- **Occurrences:** 2
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## C

### `CUDA`
- **Occurrences:** 4
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Choose`
- **Occurrences:** 1
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `capabilities`
- **Occurrences:** 1
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `chat`
- **Occurrences:** 1
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `chat_template`
- **Occurrences:** 1
- **Context:** `tokenizer = get_chat_template(tokenizer, chat_template="gemma-3")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `chat_templates`
- **Occurrences:** 1
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `choose`
- **Occurrences:** 1
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `context`
- **Occurrences:** 1
- **Context:** `# Load Gemma 3 + tokenizer with desired context/quantization`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `conversation`
- **Occurrences:** 2
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `conversations`
- **Occurrences:** 2
- **Context:** `# Load ShareGPT-style conversations and standardize schema`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `correct`
- **Occurrences:** 1
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `cuda`
- **Occurrences:** 4
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## D

### `data`
- **Occurrences:** 1
- **Context:** `# 1) Load model/tokenizer, 2) Prep data, 3) Train, 4) Save weights`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `dataset`
- **Occurrences:** 10
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `dataset_text_field`
- **Occurrences:** 1
- **Context:** `dataset_text_field="text",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `datasets`
- **Occurrences:** 2
- **Context:** `from datasets import load_dataset  # Hugging Face datasets`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `def`
- **Occurrences:** 4
- **Context:** `def load_model_and_tokenizer():`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `desired`
- **Occurrences:** 1
- **Context:** `# Load Gemma 3 + tokenizer with desired context/quantization`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `down_proj`
- **Occurrences:** 1
- **Context:** `"gate_proj", "up_proj", "down_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## E

### `each`
- **Occurrences:** 1
- **Context:** `# Render each conversation into a single training string`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `efficient`
- **Occurrences:** 1
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `expected`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## F

### `Face`
- **Occurrences:** 1
- **Context:** `from datasets import load_dataset  # Hugging Face datasets`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `FastModel`
- **Occurrences:** 3
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `FineTome`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `face`
- **Occurrences:** 1
- **Context:** `from datasets import load_dataset  # Hugging Face datasets`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `fast`
- **Occurrences:** 1
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `fastmodel`
- **Occurrences:** 3
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `fine`
- **Occurrences:** 1
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `finetome`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `finetuned_model`
- **Occurrences:** 1
- **Context:** `model.save_pretrained("finetuned_model")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `formatting`
- **Occurrences:** 1
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `fp16`
- **Occurrences:** 1
- **Context:** `fp16=use_fp16,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `from_pretrained`
- **Occurrences:** 1
- **Context:** `model, tokenizer = FastModel.from_pretrained(`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `full`
- **Occurrences:** 1
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `full_finetuning`
- **Occurrences:** 4
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## G

### `GPU`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Gemma`
- **Occurrences:** 4
- **Context:** `MODEL_NAME = "unsloth/gemma-3-270m-it"`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `gate_proj`
- **Occurrences:** 1
- **Context:** `"gate_proj", "up_proj", "down_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `gemma`
- **Occurrences:** 4
- **Context:** `MODEL_NAME = "unsloth/gemma-3-270m-it"`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `get_chat_template`
- **Occurrences:** 2
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `get_peft_model`
- **Occurrences:** 1
- **Context:** `model = FastModel.get_peft_model(`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `gpu`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `gradient_accumulation_steps`
- **Occurrences:** 1
- **Context:** `gradient_accumulation_steps=4,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## H

### `Hugging`
- **Occurrences:** 1
- **Context:** `from datasets import load_dataset  # Hugging Face datasets`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `hugging`
- **Occurrences:** 1
- **Context:** `from datasets import load_dataset  # Hugging Face datasets`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `hyperparameters`
- **Occurrences:** 1
- **Context:** `from transformers import TrainingArguments  # Training hyperparameters`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## I

### `instead`
- **Occurrences:** 1
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `# Render each conversation into a single training string`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `is_available`
- **Occurrences:** 2
- **Context:** `use_bf16 = torch.cuda.is_available() and torch.cuda.is_bf16_supported()`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `is_bf16_supported`
- **Occurrences:** 1
- **Context:** `use_bf16 = torch.cuda.is_available() and torch.cuda.is_bf16_supported()`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## K

### `k_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## L

### `LoRA`
- **Occurrences:** 2
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Load`
- **Occurrences:** 3
- **Context:** `# Load Gemma 3 + tokenizer with desired context/quantization`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `lambda`
- **Occurrences:** 1
- **Context:** `lambda ex: {"text": [tokenizer.apply_chat_template(c, tokenize=False) for c in ex["conversations"]]}...`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `learning_rate`
- **Occurrences:** 1
- **Context:** `learning_rate=2e-4,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `load`
- **Occurrences:** 3
- **Context:** `# Load Gemma 3 + tokenizer with desired context/quantization`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `load_dataset`
- **Occurrences:** 2
- **Context:** `from datasets import load_dataset  # Hugging Face datasets`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `load_in_4bit`
- **Occurrences:** 3
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `load_in_8bit`
- **Occurrences:** 3
- **Context:** `LOAD_IN_8BIT = False  # 8-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `load_model_and_tokenizer`
- **Occurrences:** 2
- **Context:** `def load_model_and_tokenizer():`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `loader`
- **Occurrences:** 1
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `loading`
- **Occurrences:** 2
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `logging_steps`
- **Occurrences:** 1
- **Context:** `logging_steps=1,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `lora`
- **Occurrences:** 2
- **Context:** `FULL_FINETUNING = False  # LoRA adapters (efficient) instead of full FT`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `low`
- **Occurrences:** 2
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## M

### `MLP`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Minimal`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `main`
- **Occurrences:** 2
- **Context:** `def main():`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `map`
- **Occurrences:** 1
- **Context:** `dataset = dataset.map(`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `max_seq_len`
- **Occurrences:** 3
- **Context:** `MAX_SEQ_LEN = 2048`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `max_seq_length`
- **Occurrences:** 2
- **Context:** `max_seq_length=MAX_SEQ_LEN,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `max_steps`
- **Occurrences:** 1
- **Context:** `max_steps=60,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `minimal`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `mlabonne`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `mlp`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `model`
- **Occurrences:** 11
- **Context:** `model, tokenizer = FastModel.from_pretrained(`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `model_name`
- **Occurrences:** 3
- **Context:** `MODEL_NAME = "unsloth/gemma-3-270m-it"`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## N

### `not`
- **Occurrences:** 2
- **Context:** `if not FULL_FINETUNING:`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## O

### `o_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `output_dir`
- **Occurrences:** 1
- **Context:** `output_dir="outputs",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `outputs`
- **Occurrences:** 1
- **Context:** `output_dir="outputs",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## P

### `PEFT`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Prep`
- **Occurrences:** 1
- **Context:** `# 1) Load model/tokenizer, 2) Prep data, 3) Train, 4) Save weights`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `peft`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `per_device_train_batch_size`
- **Occurrences:** 1
- **Context:** `per_device_train_batch_size=2,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `precision`
- **Occurrences:** 1
- **Context:** `# Choose precision based on CUDA capabilities`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `prep`
- **Occurrences:** 1
- **Context:** `# 1) Load model/tokenizer, 2) Prep data, 3) Train, 4) Save weights`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `prepare_dataset`
- **Occurrences:** 2
- **Context:** `def prepare_dataset(tokenizer):`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `projections`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters on attention/MLP projections (PEFT)`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## Q

### `q_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `quantization`
- **Occurrences:** 1
- **Context:** `# Load Gemma 3 + tokenizer with desired context/quantization`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `quantized`
- **Occurrences:** 2
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## R

### `Render`
- **Occurrences:** 1
- **Context:** `# Render each conversation into a single training string`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `render`
- **Occurrences:** 1
- **Context:** `# Render each conversation into a single training string`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## S

### `SFTTrainer`
- **Occurrences:** 2
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Save`
- **Occurrences:** 1
- **Context:** `# 1) Load model/tokenizer, 2) Prep data, 3) Train, 4) Save weights`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `ShareGPT`
- **Occurrences:** 1
- **Context:** `# Load ShareGPT-style conversations and standardize schema`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Supervised`
- **Occurrences:** 1
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `save`
- **Occurrences:** 1
- **Context:** `# 1) Load model/tokenizer, 2) Prep data, 3) Train, 4) Save weights`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `save_pretrained`
- **Occurrences:** 1
- **Context:** `model.save_pretrained("finetuned_model")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `schema`
- **Occurrences:** 1
- **Context:** `# Load ShareGPT-style conversations and standardize schema`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `sfttrainer`
- **Occurrences:** 2
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `sharegpt`
- **Occurrences:** 1
- **Context:** `# Load ShareGPT-style conversations and standardize schema`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `single`
- **Occurrences:** 1
- **Context:** `# Render each conversation into a single training string`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `sizes`
- **Occurrences:** 1
- **Context:** `# Minimal config (GPU expected). Adjust sizes: 270m, 1b, 4b, 12b, 27b`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `standardize`
- **Occurrences:** 1
- **Context:** `# Load ShareGPT-style conversations and standardize schema`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `standardize_sharegpt`
- **Occurrences:** 2
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `string`
- **Occurrences:** 1
- **Context:** `# Render each conversation into a single training string`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `style`
- **Occurrences:** 1
- **Context:** `# Load ShareGPT-style conversations and standardize schema`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `supervised`
- **Occurrences:** 1
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## T

### `Train`
- **Occurrences:** 5
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `Training`
- **Occurrences:** 3
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `TrainingArguments`
- **Occurrences:** 2
- **Context:** `from transformers import TrainingArguments  # Training hyperparameters`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `target_modules`
- **Occurrences:** 1
- **Context:** `target_modules=[`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `template`
- **Occurrences:** 1
- **Context:** `# Apply Gemma 3 chat template for correct conversation formatting`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `text`
- **Occurrences:** 2
- **Context:** `lambda ex: {"text": [tokenizer.apply_chat_template(c, tokenize=False) for c in ex["conversations"]]}...`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `tokenize`
- **Occurrences:** 1
- **Context:** `lambda ex: {"text": [tokenizer.apply_chat_template(c, tokenize=False) for c in ex["conversations"]]}...`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `tokenizer`
- **Occurrences:** 10
- **Context:** `# Load Gemma 3 + tokenizer with desired context/quantization`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `torch`
- **Occurrences:** 4
- **Context:** `import torch`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `train`
- **Occurrences:** 5
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `train_dataset`
- **Occurrences:** 1
- **Context:** `train_dataset=dataset,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `trainer`
- **Occurrences:** 3
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `training`
- **Occurrences:** 3
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `trainingarguments`
- **Occurrences:** 2
- **Context:** `from transformers import TrainingArguments  # Training hyperparameters`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `transformers`
- **Occurrences:** 1
- **Context:** `from transformers import TrainingArguments  # Training hyperparameters`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `trl`
- **Occurrences:** 1
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `tuning`
- **Occurrences:** 1
- **Context:** `from trl import SFTTrainer  # Supervised fine-tuning trainer`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## U

### `Unsloth`
- **Occurrences:** 4
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `unsloth`
- **Occurrences:** 4
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `unsloth.chat_templates`
- **Occurrences:** 1
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `up_proj`
- **Occurrences:** 1
- **Context:** `"gate_proj", "up_proj", "down_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `use_bf16`
- **Occurrences:** 3
- **Context:** `use_bf16 = torch.cuda.is_available() and torch.cuda.is_bf16_supported()`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `use_fp16`
- **Occurrences:** 2
- **Context:** `use_fp16 = torch.cuda.is_available() and not use_bf16`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `utils`
- **Occurrences:** 1
- **Context:** `from unsloth import FastModel  # Unsloth fast loader + training utils`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## V

### `VRAM`
- **Occurrences:** 2
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `v_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `vram`
- **Occurrences:** 2
- **Context:** `LOAD_IN_4BIT = True  # 4-bit quantized loading for low VRAM`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## W

### `warmup_steps`
- **Occurrences:** 1
- **Context:** `warmup_steps=5,`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `weights`
- **Occurrences:** 1
- **Context:** `# 1) Load model/tokenizer, 2) Prep data, 3) Train, 4) Save weights`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [finetune_gemma3.py docs](./finetune_gemma3_docs.md)

