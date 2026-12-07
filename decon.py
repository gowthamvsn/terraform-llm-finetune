import json, pandas as pd
from collections import Counter

def grams(text, n=13):
    w = text.split()
    return {" ".join(w[i:i+n]) for i in range(len(w) - n + 1)}

test = set()
for ref in pd.read_csv("iac_eval.csv")["Reference output"].dropna():
    test |= grams(ref)

c = Counter()
for line in open("dedup.jsonl"):
    c.update(grams(json.loads(line)["answer"]) & test)
for run, n in c.most_common(5):
    print(n, "|", run)

out = open("clean.jsonl", "w")
keep = drop = 0
for line in open("dedup.jsonl"):
    g = grams(json.loads(line)["answer"])
    if g and len(g & test) / len(g) > 0.5:
        drop += 1
    else:
        keep += 1
        out.write(line)
print(keep, drop)
