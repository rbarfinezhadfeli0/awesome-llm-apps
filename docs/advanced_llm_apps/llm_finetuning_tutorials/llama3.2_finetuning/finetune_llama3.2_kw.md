# finetune_llama3.2.py - Keywords

**File:** `advanced_llm_apps/llm_finetuning_tutorials/llama3.2_finetuning/finetune_llama3.2.py`

**Total Keywords:** 86


## A

### `Add`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `adapters`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `apply_chat_template`
- **Occurrences:** 1
- **Context:** `tokenizer.apply_chat_template(convo, tokenize=False)`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `args=TrainingArguments(`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## B

### `batched`
- **Occurrences:** 1
- **Context:** `batched=True`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `bf16`
- **Occurrences:** 1
- **Context:** `bf16=torch.cuda.is_bf16_supported(),`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## C

### `chat`
- **Occurrences:** 1
- **Context:** `# Set up chat template and prepare dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `chat_template`
- **Occurrences:** 1
- **Context:** `tokenizer = get_chat_template(tokenizer, chat_template="llama-3.1")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `chat_templates`
- **Occurrences:** 1
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `conversations`
- **Occurrences:** 1
- **Context:** `for convo in examples["conversations"]`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `convo`
- **Occurrences:** 2
- **Context:** `tokenizer.apply_chat_template(convo, tokenize=False)`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `cuda`
- **Occurrences:** 2
- **Context:** `fp16=not torch.cuda.is_bf16_supported(),`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## D

### `dataset`
- **Occurrences:** 7
- **Context:** `# Set up chat template and prepare dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `dataset_text_field`
- **Occurrences:** 1
- **Context:** `dataset_text_field="text",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `datasets`
- **Occurrences:** 1
- **Context:** `from datasets import load_dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `down_proj`
- **Occurrences:** 1
- **Context:** `"gate_proj", "up_proj", "down_proj"`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## E

### `examples`
- **Occurrences:** 2
- **Context:** `lambda examples: {`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## F

### `FastLanguageModel`
- **Occurrences:** 3
- **Context:** `from unsloth import FastLanguageModel`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `FineTome`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `fastlanguagemodel`
- **Occurrences:** 3
- **Context:** `from unsloth import FastLanguageModel`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `finetome`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `finetuned`
- **Occurrences:** 1
- **Context:** `# Save the finetuned model`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `finetuned_model`
- **Occurrences:** 1
- **Context:** `model.save_pretrained("finetuned_model")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `fp16`
- **Occurrences:** 1
- **Context:** `fp16=not torch.cuda.is_bf16_supported(),`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `from_pretrained`
- **Occurrences:** 1
- **Context:** `model, tokenizer = FastLanguageModel.from_pretrained(`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## G

### `gate_proj`
- **Occurrences:** 1
- **Context:** `"gate_proj", "up_proj", "down_proj"`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `get_chat_template`
- **Occurrences:** 2
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `get_peft_model`
- **Occurrences:** 1
- **Context:** `model = FastLanguageModel.get_peft_model(`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `gradient_accumulation_steps`
- **Occurrences:** 1
- **Context:** `gradient_accumulation_steps=4,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## I

### `Instruct`
- **Occurrences:** 1
- **Context:** `model_name="unsloth/Llama-3.2-3B-Instruct",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `instruct`
- **Occurrences:** 1
- **Context:** `model_name="unsloth/Llama-3.2-3B-Instruct",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `is_bf16_supported`
- **Occurrences:** 2
- **Context:** `fp16=not torch.cuda.is_bf16_supported(),`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## K

### `k_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## L

### `Llama`
- **Occurrences:** 2
- **Context:** `model_name="unsloth/Llama-3.2-3B-Instruct",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `LoRA`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `Load`
- **Occurrences:** 1
- **Context:** `# Load model and tokenizer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `lambda`
- **Occurrences:** 1
- **Context:** `lambda examples: {`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `learning_rate`
- **Occurrences:** 1
- **Context:** `learning_rate=2e-4,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `llama`
- **Occurrences:** 2
- **Context:** `model_name="unsloth/Llama-3.2-3B-Instruct",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `# Load model and tokenizer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `load_dataset`
- **Occurrences:** 2
- **Context:** `from datasets import load_dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `load_in_4bit`
- **Occurrences:** 1
- **Context:** `max_seq_length=2048, load_in_4bit=True,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `logging_steps`
- **Occurrences:** 1
- **Context:** `logging_steps=1,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `lora`
- **Occurrences:** 1
- **Context:** `# Add LoRA adapters`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## M

### `map`
- **Occurrences:** 1
- **Context:** `dataset = dataset.map(`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `max_seq_length`
- **Occurrences:** 2
- **Context:** `max_seq_length=2048, load_in_4bit=True,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `max_steps`
- **Occurrences:** 1
- **Context:** `max_steps=60,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `mlabonne`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `model`
- **Occurrences:** 9
- **Context:** `# Load model and tokenizer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `model_name`
- **Occurrences:** 1
- **Context:** `model_name="unsloth/Llama-3.2-3B-Instruct",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## N

### `not`
- **Occurrences:** 1
- **Context:** `fp16=not torch.cuda.is_bf16_supported(),`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## O

### `o_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `output_dir`
- **Occurrences:** 1
- **Context:** `output_dir="outputs",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `outputs`
- **Occurrences:** 1
- **Context:** `output_dir="outputs",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## P

### `per_device_train_batch_size`
- **Occurrences:** 1
- **Context:** `per_device_train_batch_size=2,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `prepare`
- **Occurrences:** 1
- **Context:** `# Set up chat template and prepare dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## Q

### `q_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## S

### `SFTTrainer`
- **Occurrences:** 2
- **Context:** `from trl import SFTTrainer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `Save`
- **Occurrences:** 1
- **Context:** `# Save the finetuned model`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `Set`
- **Occurrences:** 2
- **Context:** `# Set up chat template and prepare dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `save`
- **Occurrences:** 1
- **Context:** `# Save the finetuned model`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `save_pretrained`
- **Occurrences:** 1
- **Context:** `model.save_pretrained("finetuned_model")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `# Set up chat template and prepare dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `sfttrainer`
- **Occurrences:** 2
- **Context:** `from trl import SFTTrainer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `standardize_sharegpt`
- **Occurrences:** 2
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## T

### `Train`
- **Occurrences:** 3
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `TrainingArguments`
- **Occurrences:** 2
- **Context:** `from transformers import TrainingArguments`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `target_modules`
- **Occurrences:** 1
- **Context:** `target_modules=[`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `template`
- **Occurrences:** 1
- **Context:** `# Set up chat template and prepare dataset`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `text`
- **Occurrences:** 2
- **Context:** `"text": [`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `tokenize`
- **Occurrences:** 1
- **Context:** `tokenizer.apply_chat_template(convo, tokenize=False)`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `tokenizer`
- **Occurrences:** 5
- **Context:** `# Load model and tokenizer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `torch`
- **Occurrences:** 3
- **Context:** `import torch`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `train`
- **Occurrences:** 3
- **Context:** `dataset = load_dataset("mlabonne/FineTome-100k", split="train")`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `train_dataset`
- **Occurrences:** 1
- **Context:** `train_dataset=dataset,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `trainer`
- **Occurrences:** 3
- **Context:** `# Set up trainer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `trainingarguments`
- **Occurrences:** 2
- **Context:** `from transformers import TrainingArguments`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `transformers`
- **Occurrences:** 1
- **Context:** `from transformers import TrainingArguments`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `trl`
- **Occurrences:** 1
- **Context:** `from trl import SFTTrainer`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## U

### `unsloth`
- **Occurrences:** 3
- **Context:** `from unsloth import FastLanguageModel`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `unsloth.chat_templates`
- **Occurrences:** 1
- **Context:** `from unsloth.chat_templates import get_chat_template, standardize_sharegpt`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

### `up_proj`
- **Occurrences:** 1
- **Context:** `"gate_proj", "up_proj", "down_proj"`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## V

### `v_proj`
- **Occurrences:** 1
- **Context:** `"q_proj", "k_proj", "v_proj", "o_proj",`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)


## W

### `warmup_steps`
- **Occurrences:** 1
- **Context:** `warmup_steps=5,`
- **See:** [finetune_llama3.2.py docs](./finetune_llama3.2_docs.md)

