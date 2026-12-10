import json, pathlib
good = {p.split("/")[-1] for p in open("dpo_good.txt").read().split()}
sfx = "\n\nReply with only the Terraform code in one code block."
out = open("dpo.jsonl", "w")
for i, l in enumerate(open("clean_nomod.jsonl")):
    r = json.loads(l)
    if str(i) in good: continue
    bad = pathlib.Path(f"dpo_test/{i}/main.tf").read_text()
    out.write(json.dumps({
        "prompt": [{"role": "user", "content": r["request"] + sfx}],
        "chosen": [{"role": "assistant", "content": "```hcl\n" + r["answer"] + "\n```"}],
        "rejected": [{"role": "assistant", "content": "```hcl\n" + bad + "\n```"}]}) + "\n")
