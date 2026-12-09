import json
from datasets import Dataset
from peft import LoraConfig
from trl import SFTTrainer, SFTConfig
from transformers import AutoTokenizer, AutoModelForCausalLM
m = "Qwen/Qwen2.5-Coder-7B-Instruct"
tok = AutoTokenizer.from_pretrained(m)
model = AutoModelForCausalLM.from_pretrained(m)
rows = []
for line in open("clean_nomod.jsonl"):
    r = json.loads(line)
    ask = r["request"] + "\n\nReply with only the Terraform code in one code block."
    rows.append({"messages": [{"role": "user", "content": ask}, {"role": "assistant", "content": "```hcl\n" + r["answer"] + "\n```"}]})
data = Dataset.from_list(rows)
lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, target_modules="all-linear", task_type="CAUSAL_LM")
args = SFTConfig(output_dir="sft_nomod_out", num_train_epochs=3, per_device_train_batch_size=1, gradient_accumulation_steps=16, learning_rate=1e-4, logging_steps=10, save_strategy="epoch", bf16=True, max_length=4096, gradient_checkpointing=True, report_to="none")
trainer = SFTTrainer(model=model, args=args, train_dataset=data, processing_class=tok, peft_config=lora)
trainer.train()
trainer.save_model("sft_nomod_out/final")
