import json, pathlib
out = open("answers.jsonl", "w")
for line in open("all_good.txt"):
    folder = pathlib.Path(line.strip())
    code = "\n\n".join(f.read_text() for f in sorted(folder.glob("*.tf")))
    out.write(json.dumps({"id": folder.name, "answer": code}) + "\n")
out.close()
