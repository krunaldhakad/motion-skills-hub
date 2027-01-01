#!/usr/bin/env python3
"""
Validate Motion Skills Hub structural integrity, catalog links, YAML frontmatter,
script syntax, and portability (safe for both local runs and CI).
"""
import json
import os
import py_compile
import re
import sys

HUB_ROOT = os.environ.get("MOTION_HUB_ROOT") or os.path.dirname(os.path.dirname(os.path.realpath(__file__)))


def check_frontmatter(path: str) -> list[str]:
    errors = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read(16000)
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return [f"{path}: missing opening YAML frontmatter '---'"]
    end = None
    for i in range(1, min(len(lines), 80)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return [f"{path}: missing closing YAML frontmatter '---'"]
    fm = "\n".join(lines[1:end])
    if not re.search(r"^name:\s*\S+", fm, re.MULTILINE):
        errors.append(f"{path}: missing 'name' in frontmatter")
    if not re.search(r"^description:\s*\S+", fm, re.MULTILINE):
        errors.append(f"{path}: missing 'description' in frontmatter")
    return errors


def check_relative_md_links(md_path: str) -> list[str]:
    errors = []
    with open(md_path, "r", encoding="utf-8", errors="replace") as f:
        txt = f.read()
    for m in re.finditer(r"\]\((\./[^)#\s]+)\)", txt):
        rel = m.group(1)[2:]
        target = os.path.join(HUB_ROOT, rel)
        if not os.path.exists(target):
            errors.append(f"{os.path.relpath(md_path, HUB_ROOT)}: broken link ./{rel}")
    return errors


def main() -> int:
    errors = []

    # 1. Python syntax check
    scripts_dir = os.path.join(HUB_ROOT, "scripts")
    for fn in sorted(os.listdir(scripts_dir)):
        if fn.endswith(".py"):
            p = os.path.join(scripts_dir, fn)
            try:
                py_compile.compile(p, doraise=True)
            except py_compile.PyCompileError as e:
                errors.append(f"Syntax error in scripts/{fn}: {e}")

    # 2. repos.json validation
    repos_json = os.path.join(HUB_ROOT, "repos.json")
    with open(repos_json, "r", encoding="utf-8") as f:
        repos = json.load(f)
    if not isinstance(repos, list) or not repos:
        errors.append("repos.json must be a non-empty list")
        repos = []

    seen = set()
    for idx, entry in enumerate(repos, 1):
        repo = entry.get("repo", "")
        if not re.match(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$", repo):
            errors.append(f"repos.json[{idx}]: invalid owner/repo '{repo}'")
        low = repo.lower()
        if low in seen:
            errors.append(f"repos.json[{idx}]: duplicate repo '{repo}'")
        seen.add(low)
        if not entry.get("category"):
            errors.append(f"repos.json[{idx}]: missing category for {repo}")
        if not entry.get("user_note"):
            errors.append(f"repos.json[{idx}]: missing user_note for {repo}")

    # 3. manifest.json + SKILL.md validation
    manifest_path = os.path.join(HUB_ROOT, "manifest.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    m_repos = manifest.get("repos", [])
    if manifest.get("repos_count") != len(m_repos) or len(m_repos) != len(repos):
        errors.append(
            f"Count mismatch: repos.json={len(repos)}, manifest.repos={len(m_repos)}, repos_count={manifest.get('repos_count')}"
        )

    calc_sub = sum(r.get("original_skill_count", 0) for r in m_repos)
    if manifest.get("subskills_count") != calc_sub:
        errors.append(f"subskills_count mismatch: manifest={manifest.get('subskills_count')} actual={calc_sub}")

    for r in m_repos:
        sp = r.get("skill_path", "")
        if os.path.isabs(sp):
            errors.append(f"manifest entry {r.get('repo')} has non-portable absolute skill_path: {sp}")
        full_sp = os.path.join(HUB_ROOT, sp) if not os.path.isabs(sp) else sp
        if not os.path.isfile(full_sp):
            errors.append(f"Missing SKILL.md for {r.get('repo')}: {sp}")
        else:
            errors.extend(check_frontmatter(full_sp))

    mgr_skill = os.path.join(HUB_ROOT, "skills", "motion-skills-hub", "SKILL.md")
    if not os.path.isfile(mgr_skill):
        errors.append("Missing skills/motion-skills-hub/SKILL.md")
    else:
        errors.extend(check_frontmatter(mgr_skill))

    # 4. Relative link checks in CATALOG.md & README.md
    for doc in ("CATALOG.md", "README.md", "NOTICE.md"):
        doc_path = os.path.join(HUB_ROOT, doc)
        if os.path.isfile(doc_path):
            errors.extend(check_relative_md_links(doc_path))

    # 5. Portability & secret hygiene check across root/scripts/catalog/skills
    secret_re = re.compile(r"(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{30,})")
    skill_md_files = []
    skills_root = os.path.join(HUB_ROOT, "skills")
    if os.path.isdir(skills_root):
        for sname in sorted(os.listdir(skills_root)):
            smd = os.path.join(skills_root, sname, "SKILL.md")
            if os.path.isfile(smd):
                skill_md_files.append(smd)

    banned_prefix = "/" + "home" + "/" + "antigravity" + "/"
    for check_path in [
        os.path.join(HUB_ROOT, "README.md"),
        os.path.join(HUB_ROOT, "CATALOG.md"),
        os.path.join(HUB_ROOT, "NOTICE.md"),
        os.path.join(HUB_ROOT, "manifest.json"),
        os.path.join(HUB_ROOT, ".agents", "skills.json"),
        *[os.path.join(scripts_dir, fn) for fn in os.listdir(scripts_dir) if fn.endswith(".py")],
        *skill_md_files,
    ]:
        if os.path.isfile(check_path):
            txt = open(check_path, "r", encoding="utf-8", errors="replace").read()
            if banned_prefix in txt:
                errors.append(f"Hardcoded {banned_prefix} path found in {os.path.relpath(check_path, HUB_ROOT)}")
            if secret_re.search(txt):
                errors.append(f"Potential secret token pattern found in {os.path.relpath(check_path, HUB_ROOT)}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors[:50]:
            print(" -", err, file=sys.stderr)
        return 1

    print(
        f"VALIDATION PASSED: {len(m_repos)} repos, {len(m_repos) + 1} hub skills, "
        f"{calc_sub} indexed sub-skills, all links & scripts verified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
