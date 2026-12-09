import subprocess, json, os
os.environ["TF_PLUGIN_CACHE_DIR"] = "/mnt/storage/midas/tf-plugin-cache"

def check(folder):
    subprocess.run(["terraform", "init", "-input=false"], cwd=folder, capture_output=True)
    r = subprocess.run(["terraform", "validate", "-json"], cwd=folder, capture_output=True, text=True)
    try:
        out = json.loads(r.stdout)
        return out["valid"], out["warning_count"]
    except Exception:
        return False, -1
import pathlib
from concurrent.futures import ThreadPoolExecutor
folders = sorted(pathlib.Path("/mnt/storage/midas/nomod_test").iterdir())
with ThreadPoolExecutor(max_workers=1) as pool:
    results = list(pool.map(check, folders))
good = [str(f) for f, (v, w) in zip(folders, results) if v and w == 0]
print(len(folders), len(good))
pathlib.Path("/mnt/storage/midas/nomod_good.txt").write_text("\n".join(good))
