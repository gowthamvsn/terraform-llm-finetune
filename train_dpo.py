import torch
from datasets import load_dataset
from peft import PeftModel, LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import DPOConfig, DPOTrainer
BASE = "Qwen/Qwen2.5-Coder-7B-Instruct"
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.bfloat16, attn_implementation="eager")
model = PeftModel.from_pretrained(model, "sft_nomod_out/final").merge_and_unload()
ds = load_dataset("json", data_files="dpo_f.jsonl")["train"]
args = DPOConfig(output_dir="dpo_out", num_train_epochs=1, per_device_train_batch_size=1, gradient_accumulation_steps=16, learning_rate=2e-5, beta=0.1, bf16=True, max_length=2048, gradient_checkpointing=True, gradient_checkpointing_kwargs={"use_reentrant": False}, logging_steps=5, save_strategy="epoch", report_to="none")
lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, target_modules="all-linear", task_type="CAUSAL_LM")
trainer = DPOTrainer(model=model, args=args, train_dataset=ds, processing_class=tok, peft_config=lora)
trainer.train()
trainer.save_model("dpo_out/final")
