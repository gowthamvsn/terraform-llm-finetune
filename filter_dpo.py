import json
n = 0
out = open("dpo_f.jsonl", "w")
for l in open("dpo.jsonl"):
    r = json.loads(l)
    c = r["chosen"][0]["content"]
    b = r["rejected"][0]["content"]
    if b.startswith("```hcl\n```") or len(b) > 6000 or len(c) > 6000 or c == b:
        continue
    out.write(l)
    n += 1
print(n)
