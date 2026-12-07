import json
seen = set()
out = open("dedup.jsonl", "w")
for line in open("pairs.jsonl"):
    row = json.loads(line)
    if row["answer"] not in seen:
        seen.add(row["answer"])
        out.write(line)
