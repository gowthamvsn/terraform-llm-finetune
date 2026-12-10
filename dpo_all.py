import re, os
import pandas as pd
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
m = "Qwen/Qwen2.5-Coder-7B-Instruct"
tok = AutoTokenizer.from_pretrained(m)
model = AutoModelForCausalLM.from_pretrained(m, dtype="auto", device_map="cuda")
model = PeftModel.from_pretrained(model, "sft_nomod_out/final").merge_and_unload()
model = PeftModel.from_pretrained(model, "dpo_out/final")
tasks = pd.read_csv("iac_eval.csv")["Prompt"]
for i, task in enumerate(tasks):
    ask = task + "\n\nReply with only the Terraform code in one code block."
    ids = tok.apply_chat_template([{"role": "user", "content": ask}], add_generation_prompt=True, return_tensors="pt").to("cuda")
    gen = model.generate(ids, attention_mask=ids.new_ones(ids.shape), pad_token_id=tok.eos_token_id, max_new_tokens=4096, do_sample=False)
    text = tok.decode(gen[0][ids.shape[1]:], skip_special_tokens=True)
    code = re.search(r"```(?:hcl|terraform)?\n(.*?)```", text, re.S)
    os.makedirs(f"dpoeval_test/{i}", exist_ok=True)
    open(f"dpoeval_test/{i}/main.tf", "w").write(code.group(1) if code else text)
