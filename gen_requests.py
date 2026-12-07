import json
from transformers import AutoTokenizer, AutoModelForCausalLM
m = "Qwen/Qwen2.5-Coder-7B-Instruct"
tok = AutoTokenizer.from_pretrained(m)
model = AutoModelForCausalLM.from_pretrained(m, dtype="auto", device_map="cuda")
out = open("pairs.jsonl", "w")
for line in open("answers.jsonl"):
    row = json.loads(line)
    ask = "Terraform code:\n\n" + row["answer"] + "\n\nWrite the request a user typed to get THIS code. Mention its main resources and settings. Format example (different service): Create an SQS queue with a 5 minute visibility timeout and a dead letter queue. Reply with only the request, in 1 to 3 plain sentences. No lists, no tags, no code, no commands."
    ids = tok.apply_chat_template([{"role": "user", "content": ask}], add_generation_prompt=True, return_tensors="pt").to("cuda")
    gen = model.generate(ids, attention_mask=ids.new_ones(ids.shape), pad_token_id=tok.eos_token_id, max_new_tokens=150, do_sample=False)
    row["request"] = tok.decode(gen[0][ids.shape[1]:], skip_special_tokens=True).strip()
    out.write(json.dumps(row) + "\n")
    out.flush()
