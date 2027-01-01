#!/usr/bin/env python3
import json
import os
import re

HUB_ROOT = os.environ.get("MOTION_HUB_ROOT") or os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPOS_DIR = os.path.join(HUB_ROOT, "repos")
REPOS_JSON = os.path.join(HUB_ROOT, "repos.json")
AUDIT_JSON = os.path.join(HUB_ROOT, "logs", "audit.json")

with open(REPOS_JSON) as f:
    entries = json.load(f)

def parse_frontmatter(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read(12000)
        lines = text.splitlines()
        name = None
        desc = None
        if lines and lines[0].strip() == "---":
            end = None
            for i in range(1, min(len(lines), 80)):
                if lines[i].strip() == "---":
                    end = i
                    break
            if end:
                fm = "\n".join(lines[1:end])
                m_name = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
                if m_name:
                    name = m_name.group(1).strip().strip('"\'')
                m_desc = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
                if m_desc:
                    val = m_desc.group(1).strip()
                    if val in (">-", "|", ">", "|-"):
                        # multiline
                        buf = []
                        capture = False
                        for l in fm.splitlines():
                            if l.startswith("description:"):
                                capture = True
                                continue
                            if capture:
                                if re.match(r"^[a-zA-Z0-9_-]+:", l):
                                    break
                                buf.append(l.strip())
                        desc = " ".join(buf).strip()
                    else:
                        desc = val.strip('"\'')
        return {"name": name, "description": desc}
    except Exception as e:
        return {"error": str(e)}

audit = []
for entry in entries:
    repo = entry["repo"]
    slug = repo.replace("/", "__")
    rdir = os.path.join(REPOS_DIR, slug)
    info = {
        "repo": repo,
        "slug": slug,
        "category": entry["category"],
        "user_note": entry["user_note"],
        "path": os.path.relpath(rdir, HUB_ROOT),
        "exists": os.path.isdir(rdir),
        "skill_files": [],
        "manifests": {},
        "install_scripts": [],
        "readmes": [],
        "docs": [],
        "mcp_files": [],
        "top_level": [],
    }
    if not info["exists"]:
        audit.append(info)
        continue

    info["top_level"] = sorted(os.listdir(rdir))
    for root, dirs, files in os.walk(rdir):
        dirs[:] = [
            d for d in dirs
            if d not in (".git", "node_modules", ".venv", "__pycache__", "dist", "build", "target", "examples", "Example", "Pods", "dev")
        ]
        rel_root = os.path.relpath(root, rdir)
        for fn in files:
            rel = fn if rel_root == "." else os.path.join(rel_root, fn)
            full = os.path.join(root, fn)
            low = fn.lower()
            if fn == "SKILL.md" or low.endswith("skill.md"):
                fm = parse_frontmatter(full)
                info["skill_files"].append({"rel_path": rel, **fm})
            elif low in ("readme.md", "readme.en.md", "agents.md", "claude.md") and "/" not in rel:
                info["readmes"].append(rel)
            elif low in ("install.sh", "setup.sh", "install.py") and rel.count("/") <= 1:
                info["install_scripts"].append(rel)
            elif low in (".mcp.json", "mcp_config.json"):
                info["mcp_files"].append(rel)
            elif fn in ("package.json", "pyproject.toml", "setup.py", "Cargo.toml", "go.mod", "build.gradle", "build.gradle.kts", "Package.swift", "Makefile", "Dockerfile") or re.match(r"requirements.*\.txt$", fn):
                if rel.count("/") <= 3:
                    meta = {"rel_path": rel}
                    if fn == "package.json":
                        try:
                            pj = json.load(open(full))
                            meta["name"] = pj.get("name")
                            meta["scripts"] = list((pj.get("scripts") or {}).keys())
                            meta["deps_count"] = len(pj.get("dependencies") or {}) + len(pj.get("devDependencies") or {})
                            meta["workspaces"] = pj.get("workspaces")
                            meta["bin"] = pj.get("bin")
                        except Exception as e:
                            meta["parse_error"] = str(e)
                    info["manifests"].setdefault(fn, []).append(meta)

    info["skill_files"].sort(key=lambda x: x["rel_path"])
    audit.append(info)

with open(AUDIT_JSON, "w") as f:
    json.dump(audit, f, indent=2)

print(f"Audited {len(audit)} repos.")
print("Repos with SKILL.md:", sum(1 for a in audit if a["skill_files"]))
print("Total SKILL.md files:", sum(len(a["skill_files"]) for a in audit))
print("Repos with package.json:", sum(1 for a in audit if "package.json" in a["manifests"]))
print("Repos with Python manifests:", sum(1 for a in audit if any(k in a["manifests"] for k in ("pyproject.toml", "setup.py")) or any(k.startswith("requirements") for k in a["manifests"])))
print("Repos with install scripts:", sum(1 for a in audit if a["install_scripts"]))
