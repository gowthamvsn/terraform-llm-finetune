import json, random
rows = [json.loads(l) for l in open("pairs.jsonl")]
random.seed(0)
with open("review.txt", "w") as f:
    for r in random.sample(rows, 50):
        f.write(f"=== {r['id']}\nREQUEST: {r['request']}\n\n{r['answer'][:800]}\n\n")
