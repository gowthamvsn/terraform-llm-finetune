import json, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
BASE = "Qwen/Qwen2.5-Coder-7B-Instruct"
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.bfloat16, device_map="cuda")
model = PeftModel.from_pretrained(model, "sft_nomod_out/final").merge_and_unload().eval()
for i, l in enumerate(open("dpo_f.jsonl")):
    r = json.loads(l)
    for k in ["chosen", "rejected"]:
        ids = tok.apply_chat_template(r["prompt"] + r[k], return_tensors="pt").to("cuda")
        with torch.no_grad():
            out = model(ids).logits
        if not torch.isfinite(out).all():
            print("BAD", i, k, ids.shape[1], flush=True)
print("done")
