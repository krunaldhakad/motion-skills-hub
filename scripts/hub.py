#!/usr/bin/env python3
"""
Motion Skills Hub CLI — manage all installed GitHub repos, dependencies, and detailed skills
inside this hub folder.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

HUB_ROOT = os.environ.get("MOTION_HUB_ROOT") or os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPOS_JSON = os.path.join(HUB_ROOT, "repos.json")
REPOS_DIR = os.path.join(HUB_ROOT, "repos")
SKILLS_DIR = os.path.join(HUB_ROOT, "skills")
VENVS_DIR = os.path.join(HUB_ROOT, "venvs")
MANIFEST_JSON = os.path.join(HUB_ROOT, "manifest.json")
DEFAULT_AGENTS_DIR = os.environ.get("AGENTS_SKILLS_DIR") or os.path.join(os.path.expanduser("~"), ".agents", "skills")


def resolve_hub_path(path: str) -> str:
    if not path:
        return HUB_ROOT
    if os.path.isabs(path):
        return path
    return os.path.join(HUB_ROOT, path)


def slugify_skill(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9-]+", "-", name.lower()).strip("-")
    return re.sub(r"-+", "-", s)


def load_repos():
    if not os.path.exists(REPOS_JSON):
        return []
    with open(REPOS_JSON) as f:
        return json.load(f)


def save_repos(data):
    with open(REPOS_JSON, "w") as f:
        json.dump(data, f, indent=2)


def load_manifest():
    if not os.path.exists(MANIFEST_JSON):
        return {"repos": [], "subskills_count": 0}
    with open(MANIFEST_JSON) as f:
        return json.load(f)


def cmd_list(args):
    manifest = load_manifest()
    repos = manifest.get("repos", [])
    if not repos:
        print("No manifest entries yet. Run audit/build first.")
        return
    for r in repos:
        if args.category and r.get("category") != args.category:
            continue
        print(
            f"- {r['repo']} | skill={r.get('skill_name')} | "
            f"subskills={r.get('original_skill_count', 0)} | "
            f"install={r.get('install_status', 'unknown')}"
        )
    print(f"\nTotal repos: {len(repos)} | Total indexed SKILL.md files: {manifest.get('subskills_count', 0)}")


def cmd_search(args):
    q = args.query.lower()
    manifest = load_manifest()
    hits = 0
    for r in manifest.get("repos", []):
        hay = " ".join([
            r.get("repo", ""),
            r.get("skill_name", ""),
            r.get("category", ""),
            r.get("user_note", ""),
            r.get("summary", ""),
        ]).lower()
        sub_hits = []
        for s in r.get("subskills", []):
            shay = f"{s.get('name','')} {s.get('rel_path','')} {s.get('description','')}".lower()
            if q in shay:
                sub_hits.append(s)
        if q in hay or sub_hits:
            hits += 1
            skill_abs = resolve_hub_path(r.get("skill_path", ""))
            print(f"\n[{r['repo']}] -> skill: {skill_abs}")
            print(f"  Category: {r.get('category')} | Install: {r.get('install_status')}")
            if r.get("user_note"):
                print(f"  Note: {r['user_note']}")
            for sh in sub_hits[:10]:
                print(f"  * sub-skill: {sh.get('name') or sh.get('rel_path')} ({sh.get('rel_path')})")
            if len(sub_hits) > 10:
                print(f"  ... and {len(sub_hits) - 10} more matching sub-skills")
    print(f"\nMatched {hits} repositories.")


def cmd_sync_links(args):
    target_dir = DEFAULT_AGENTS_DIR
    if args is not None:
        if getattr(args, "target", None):
            target_dir = os.path.expanduser(args.target)
        elif getattr(args, "claude", False):
            target_dir = os.path.join(os.path.expanduser("~"), ".claude", "skills")
        elif getattr(args, "codex", False):
            target_dir = os.path.join(os.path.expanduser("~"), ".codex", "skills")
        elif getattr(args, "cursor", False):
            target_dir = os.path.join(os.path.expanduser("~"), ".cursor", "skills")

    os.makedirs(target_dir, exist_ok=True)
    if not os.path.isdir(SKILLS_DIR):
        print("No skills directory found.")
        return
    linked = 0
    for name in sorted(os.listdir(SKILLS_DIR)):
        src = os.path.join(SKILLS_DIR, name)
        if os.path.isdir(src) and os.path.isfile(os.path.join(src, "SKILL.md")):
            dst = os.path.join(target_dir, name)
            if os.path.islink(dst):
                if os.readlink(dst) != src:
                    os.unlink(dst)
                    os.symlink(src, dst)
            elif not os.path.exists(dst):
                os.symlink(src, dst)
            linked += 1
    print(f"Synced {linked} skills into {target_dir}")


def detect_and_install(repo_dir: str, slug: str) -> dict:
    status = {"steps": [], "status": "cloned-only", "venv": None}
    env = os.environ.copy()
    env["CI"] = "true"
    env["PLAYWRIGHT_BROWSERS_PATH"] = os.path.join(HUB_ROOT, "tools", "pw-browsers")
    env["PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD"] = "1"
    env["PUPPETEER_SKIP_DOWNLOAD"] = "true"
    chrome_bin = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if chrome_bin:
        env["PUPPETEER_EXECUTABLE_PATH"] = chrome_bin

    # Node.js
    if os.path.isfile(os.path.join(repo_dir, "package.json")):
        if os.path.isfile(os.path.join(repo_dir, "bun.lock")) or os.path.isfile(os.path.join(repo_dir, "bun.lockb")):
            cmd = ["bun", "install"]
        elif os.path.isfile(os.path.join(repo_dir, "pnpm-lock.yaml")):
            pnpm_bin = shutil.which("pnpm")
            cmd = [pnpm_bin, "install"] if pnpm_bin else (["sh", "/opt/nvm/current/bin/pnpm", "install"] if os.path.isfile("/opt/nvm/current/bin/pnpm") else ["npx", "-y", "pnpm", "install"])
        elif os.path.isfile(os.path.join(repo_dir, "yarn.lock")):
            cmd = ["yarn", "install"]
        else:
            cmd = ["npm", "install", "--no-audit", "--no-fund"]
        p = subprocess.run(cmd, cwd=repo_dir, env=env, capture_output=True, text=True, timeout=360)
        if p.returncode != 0 and cmd[0] == "npm":
            cmd = ["npm", "install", "--no-audit", "--no-fund", "--legacy-peer-deps"]
            p = subprocess.run(cmd, cwd=repo_dir, env=env, capture_output=True, text=True, timeout=360)
        status["steps"].append({"tool": cmd[0], "rc": p.returncode, "tail": p.stderr[-300:]})
        if p.returncode == 0:
            status["status"] = "installed"

    # Python
    has_py = any(
        os.path.isfile(os.path.join(repo_dir, fn))
        for fn in ("pyproject.toml", "setup.py", "requirements.txt")
    )
    if has_py:
        vdir = os.path.join(VENVS_DIR, slug)
        os.makedirs(VENVS_DIR, exist_ok=True)
        py_bin = os.path.join(vdir, "bin", "python")
        rc_v = 0 if os.path.isfile(py_bin) else subprocess.run(["uv", "venv", "--allow-existing", vdir], capture_output=True, text=True, timeout=120).returncode
        if rc_v == 0 and os.path.exists(py_bin):
            status["venv"] = vdir
            if os.path.isfile(os.path.join(repo_dir, "requirements.txt")):
                p2 = subprocess.run(
                    ["uv", "pip", "install", "--python", py_bin, "-r", "requirements.txt"],
                    cwd=repo_dir, capture_output=True, text=True, timeout=360
                )
                status["steps"].append({"tool": "uv-req", "rc": p2.returncode, "tail": p2.stderr[-300:]})
                if p2.returncode == 0:
                    status["status"] = "installed"
            if os.path.isfile(os.path.join(repo_dir, "pyproject.toml")) or os.path.isfile(os.path.join(repo_dir, "setup.py")):
                p3 = subprocess.run(
                    ["uv", "pip", "install", "--python", py_bin, "-e", "."],
                    cwd=repo_dir, capture_output=True, text=True, timeout=360
                )
                if p3.returncode != 0:
                    p3 = subprocess.run(
                        ["uv", "pip", "install", "--python", py_bin, "."],
                        cwd=repo_dir, capture_output=True, text=True, timeout=360
                    )
                status["steps"].append({"tool": "uv-editable", "rc": p3.returncode, "tail": p3.stderr[-300:]})
                if p3.returncode == 0:
                    status["status"] = "installed"
    return status


def cmd_add(args):
    repo = args.repo.strip().removeprefix("https://github.com/").strip("/")
    if "/" not in repo:
        print("Error: specify repo as owner/name", file=sys.stderr)
        sys.exit(1)
    entries = load_repos()
    if not any(e["repo"].lower() == repo.lower() for e in entries):
        entries.append({
            "repo": repo,
            "category": args.category or "custom",
            "user_note": args.note or f"Added via hub.py for {repo}",
        })
        save_repos(entries)

    slug = repo.replace("/", "__")
    dest = os.path.join(REPOS_DIR, slug)
    os.makedirs(REPOS_DIR, exist_ok=True)
    if os.path.isdir(os.path.join(dest, ".git")):
        subprocess.run(["git", "-C", dest, "pull", "--ff-only"], check=False)
    else:
        subprocess.run(["git", "clone", "--depth=1", f"https://github.com/{repo}.git", dest], check=True)

    inst = detect_and_install(dest, slug)
    skill_name = slugify_skill(repo.split("/", 1)[1])
    if skill_name in os.listdir(SKILLS_DIR) if os.path.isdir(SKILLS_DIR) else []:
        # disambiguate if collision
        existing_skill_md = os.path.join(SKILLS_DIR, skill_name, "SKILL.md")
        if os.path.exists(existing_skill_md) and repo not in open(existing_skill_md, errors="ignore").read():
            skill_name = slugify_skill(repo.replace("/", "-"))

    sdir = os.path.join(SKILLS_DIR, skill_name)
    os.makedirs(os.path.join(sdir, "references"), exist_ok=True)

    # Collect existing SKILL.md files and README
    found_skills = []
    for root, dirs, files in os.walk(dest):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules", ".venv", "__pycache__")]
        for fn in files:
            if fn == "SKILL.md" or fn.lower().endswith("skill.md"):
                full = os.path.join(root, fn)
                rel_sf = os.path.relpath(full, dest)
                d_part, b_part = os.path.split(rel_sf)
                ref_name = "skill.ref.md" if b_part.lower() == "skill.md" else b_part[:-8] + "skill.ref.md"
                dst_rel = os.path.join(d_part, ref_name) if d_part else ref_name
                found_skills.append(dst_rel)
                dst_sf = os.path.join(sdir, "subskills", dst_rel)
                os.makedirs(os.path.dirname(dst_sf), exist_ok=True)
                shutil.copy2(full, dst_sf)
    readme_rel = None
    readme_excerpt = ""
    for cand in ("README.md", "README.en.md", "AGENTS.md", "CLAUDE.md"):
        if os.path.isfile(os.path.join(dest, cand)):
            readme_rel = cand
            shutil.copy2(os.path.join(dest, cand), os.path.join(sdir, "references", cand))
            with open(os.path.join(dest, cand), encoding="utf-8", errors="replace") as rf:
                readme_excerpt = rf.read(4000)
            break

    dest_rel = os.path.relpath(dest, HUB_ROOT)
    sdir_rel = os.path.relpath(sdir, HUB_ROOT)
    venv_rel = os.path.relpath(inst["venv"], HUB_ROOT) if inst.get("venv") else None

    desc_note = args.note or f"Workflows and tooling from {repo}."
    desc = f"Use when working with {repo} ({args.category or 'motion/animation'}): {desc_note}"[:480]
    skill_md = os.path.join(sdir, "SKILL.md")
    skill_md_rel = os.path.relpath(skill_md, HUB_ROOT)
    with open(skill_md, "w", encoding="utf-8") as f:
        f.write(f"""---
name: {skill_name}
description: {json.dumps(desc)}
---

# {repo}

## Overview

{desc_note}

- **Repository:** `https://github.com/{repo}`
- **Local Clone:** `{dest_rel}` (relative to hub root)
- **Skill Folder:** `{sdir_rel}`
- **Install Status:** `{inst['status']}`
{f"- **Python Venv:** `{venv_rel}`" if venv_rel else ""}

## Included Sub-Skills & Documentation

{chr(10).join(f"- `subskills/{p}` (original: `{dest_rel}/{p}`)" for p in found_skills) if found_skills else "- Authored from repository README and source manifests."}
{f"- Primary reference copied to `references/{readme_rel}`" if readme_rel else ""}

## Quick Start

1. Inspect `{dest_rel}` and its `references/` folder for full commands and examples.
2. Run Node scripts from `{dest_rel}` (`npm run ...`) or Python scripts using `{venv_rel + '/bin/python' if venv_rel else 'python3'}`.

{f"## README Excerpt{chr(10)}{chr(10)}{readme_excerpt}" if readme_excerpt else ""}
""")

    # Update manifest.json and CATALOG.md
    manifest = load_manifest()
    repos_list = [r for r in manifest.get("repos", []) if r.get("repo", "").lower() != repo.lower()]
    repos_list.append({
        "repo": repo,
        "slug": slug,
        "skill_name": skill_name,
        "skill_path": skill_md_rel,
        "skill_dir": sdir_rel,
        "repo_path": dest_rel,
        "category": args.category or "custom",
        "user_note": desc_note,
        "install_status": inst["status"],
        "venv": venv_rel,
        "original_skill_count": len(found_skills),
        "subskills": [{"name": os.path.basename(os.path.dirname(p)) or skill_name, "rel_path": p} for p in found_skills],
    })
    repos_list.sort(key=lambda r: r["repo"].lower())
    manifest["hub_root"] = "."
    manifest["repos"] = repos_list
    manifest["repos_count"] = len(repos_list)
    manifest["subskills_count"] = sum(r.get("original_skill_count", 0) for r in repos_list)
    with open(MANIFEST_JSON, "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, indent=2)

    catalog_md = os.path.join(HUB_ROOT, "CATALOG.md")
    with open(catalog_md, "w", encoding="utf-8") as cf:
        cf.write("# Motion Skills Hub — Complete Catalog\n\n")
        cf.write(f"- **Total Repositories:** {manifest['repos_count']}\n")
        cf.write(f"- **Original `SKILL.md` Files Indexed:** {manifest['subskills_count']}\n")
        cf.write("- **Hub Manager Skill:** [`motion-skills-hub`](./skills/motion-skills-hub/SKILL.md)\n\n")
        cf.write("| # | Repository | Skill Name | Category | Install Status | Original Skills |\n")
        cf.write("|---|---|---|---|---|---|\n")
        for idx, r in enumerate(repos_list, 1):
            sp = r["skill_path"]
            if os.path.isabs(sp):
                sp = os.path.relpath(sp, HUB_ROOT)
            cf.write(f"| {idx} | [`{r['repo']}`](https://github.com/{r['repo']}) | [`{r['skill_name']}`](./{sp}) | `{r['category']}` | `{r['install_status']}` | {r.get('original_skill_count', 0)} |\n")

    cmd_sync_links(None)
    print(f"Added {repo} -> {dest}")
    print(f"Skill created at: {skill_md}")
    print(f"Install summary: {json.dumps(inst)}")


def main():
    p = argparse.ArgumentParser(description="Motion Skills Hub Manager")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List all repos and skills in hub")
    p_list.add_argument("--category", default=None)
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="Search repos and sub-skills")
    p_search.add_argument("query")
    p_search.set_defaults(func=cmd_search)

    p_add = sub.add_parser("add", help="Clone, install, and add a new GitHub repo to this hub")
    p_add.add_argument("repo", help="GitHub owner/repo or URL")
    p_add.add_argument("--category", default="custom")
    p_add.add_argument("--note", default="")
    p_add.set_defaults(func=cmd_add)

    p_sync = sub.add_parser("sync-links", help="Sync hub skills into ~/.agents/skills (or another agent skills dir)")
    p_sync.add_argument("--target", default=None, help="Explicit target skills directory")
    p_sync.add_argument("--claude", action="store_true", help="Link into ~/.claude/skills")
    p_sync.add_argument("--codex", action="store_true", help="Link into ~/.codex/skills")
    p_sync.add_argument("--cursor", action="store_true", help="Link into ~/.cursor/skills")
    p_sync.set_defaults(func=cmd_sync_links)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
