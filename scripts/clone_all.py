#!/usr/bin/env python3
import concurrent.futures
import json
import os
import subprocess
import sys
import time

HUB_ROOT = os.environ.get("MOTION_HUB_ROOT") or os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPOS_DIR = os.path.join(HUB_ROOT, "repos")
REPOS_JSON = os.path.join(HUB_ROOT, "repos.json")
LOG_FILE = os.path.join(HUB_ROOT, "logs", "clone_results.json")

with open(REPOS_JSON) as f:
    entries = json.load(f)

def clone_one(entry):
    repo = entry["repo"]
    slug = repo.replace("/", "__")
    dest = os.path.join(REPOS_DIR, slug)
    url = f"https://github.com/{repo}.git"
    t0 = time.time()
    if os.path.isdir(os.path.join(dest, ".git")):
        p = subprocess.run(
            ["git", "-C", dest, "pull", "--ff-only"],
            capture_output=True, text=True, timeout=300
        )
        action = "updated"
    else:
        if os.path.exists(dest):
            subprocess.run(["rm", "-rf", dest], check=False)
        p = subprocess.run(
            ["git", "clone", "--depth=1", url, dest],
            capture_output=True, text=True, timeout=600
        )
        action = "cloned"
    dt = round(time.time() - t0, 1)
    status = "ok" if p.returncode == 0 else "error"
    return {
        "repo": repo,
        "slug": slug,
        "path": os.path.relpath(dest, HUB_ROOT),
        "action": action,
        "status": status,
        "seconds": dt,
        "stderr": p.stderr.strip()[-500:] if p.returncode != 0 else "",
    }

os.makedirs(REPOS_DIR, exist_ok=True)
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    fut_map = {ex.submit(clone_one, e): e["repo"] for e in entries}
    for fut in concurrent.futures.as_completed(fut_map):
        res = fut.result()
        results.append(res)
        print(f"[{res['status']}] {res['repo']} ({res['action']} in {res['seconds']}s)", flush=True)

results.sort(key=lambda r: r["repo"].lower())
with open(LOG_FILE, "w") as f:
    json.dump(results, f, indent=2)

ok = sum(1 for r in results if r["status"] == "ok")
err = [r for r in results if r["status"] != "ok"]
print(f"\nDONE: {ok}/{len(results)} succeeded, {len(err)} errors")
if err:
    for e in err:
        print("ERROR:", e["repo"], e["stderr"])
    sys.exit(1)
