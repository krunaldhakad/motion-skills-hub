#!/usr/bin/env python3
"""
Build detailed skill packages in <hub_root>/skills/
for every cloned repository, preserving all original SKILL.md sub-skills and references,
plus building manifest.json and CATALOG.md with portable relative paths.
"""
import json
import os
import re
import shutil

HUB_ROOT = os.environ.get("MOTION_HUB_ROOT") or os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPOS_JSON = os.path.join(HUB_ROOT, "repos.json")
AUDIT_JSON = os.path.join(HUB_ROOT, "logs", "audit.json")
INSTALL_JSON = os.path.join(HUB_ROOT, "logs", "install_results.json")
SKILLS_DIR = os.path.join(HUB_ROOT, "skills")
MANIFEST_JSON = os.path.join(HUB_ROOT, "manifest.json")
CATALOG_MD = os.path.join(HUB_ROOT, "CATALOG.md")


def resolve_hub_path(path: str) -> str:
    if not path:
        return HUB_ROOT
    if os.path.isabs(path):
        return path
    return os.path.join(HUB_ROOT, path)


# Explicit, collision-free, clean kebab-case skill names for all 79 repos
SKILL_NAME_MAP = {
    "artemnovitckii/claude-animation-skills": "claude-animation-skills",
    "LottieFiles/motion-design-skill": "lottiefiles-motion-design",
    "adithya-s-k/manim_skill": "manim-skill",
    "EL4CTEO/blender-skills": "el4cteo-blender-skills",
    "199-biotechnologies/motion-dev-animations-skill": "motion-dev-animations",
    "patch-gg/pixelfx": "pixelfx",
    "remi-kailli/blender-procedural-animation-skill": "blender-procedural-animation",
    "charlie947/motion-graphics-skills": "charlie947-motion-graphics-skills",
    "mromidev/claude-blender-skills": "claude-blender-skills",
    "NiazMorshed2007/reanimate": "reanimate",
    "Moh4696/open-3d-skills": "open-3d-skills",
    "frankxai/awesome-motion-design-agent-skills": "awesome-motion-design-skills",
    "systoai-design/astra-animation": "astra-animation",
    "doorlessai/explainer-video": "explainer-video",
    "doorlessai/stickman-video-director": "stickman-video-director",
    "signerlabs/ShipSwift": "shipswift-ios",
    "Chrixtia/open-mograph": "open-mograph",
    "Naresh-Khatri/3d-portfolio": "threejs-3d-portfolio",
    "ronkenx9/motion-library-skill": "motion-library-skill",
    "Aaryan1524/Visualize": "visualize-explainer",
    "signerlabs/shipswift-skills": "shipswift-skills",
    "kubai087/kubai-icons": "kubai-icons",
    "codesiddhant/3d-animator-lite": "three-d-animator-lite",
    "kelano86/reverse-video": "reverse-video",
    "Jackywxsz/motioncool": "motioncool",
    "marcohildebrandmh-ops/booca-all-sports": "booca-all-sports",
    "kiselas/every-frame-is-code": "every-frame-is-code",
    "nocodehack/film-director": "film-director",
    "motiondivision/motion": "motion-js",
    "airbnb/lottie-ios": "airbnb-lottie-ios",
    "gre/bezier-easing": "gre-bezier-easing",
    "thednp/bezier-easing": "thednp-bezier-easing",
    "Leonxlnx/earshot": "earshot-sfx",
    "elevenlabs/skills": "elevenlabs-skills",
    "Robj1925/free-sfx-library": "free-sfx-library",
    "Aaryan6/ai-video-library": "ai-video-library",
    "sxhzju/sfx": "sxhzju-sfx",
    "mirli-ai/soundbox": "soundbox-audio-ai",
    "skyzhao1223/free-for-creators": "free-for-creators",
    "facebookarchive/Keyframes": "facebook-keyframes",
    "jeremyckahn/rekapi": "rekapi-js",
    "bernie-g/geckolib": "geckolib-minecraft",
    "EasyDarwin/EasyDarwin": "easydarwin-rtsp",
    "Volumetenrectify/ae-motion-compiler": "ae-motion-compiler",
    "hypit-ai/hypit": "hypit-video",
    "pireel/pireel": "pireel-video-editor",
    "haidrrrry/claude-remotion-skill": "claude-remotion-skill",
    "erwtj/IkSound": "iksound-downloader",
    "ComposioHQ/awesome-claude-skills": "composio-awesome-claude-skills",
    "alirezarezvani/claude-skills": "alirezarezvani-claude-skills",
    "VoltAgent/claude-code-skills": "voltagent-claude-code-skills",
    "AgriciDaniel/claude-seo": "claude-seo",
    "ConardLi/garden-skills": "garden-skills",
    "Nutlope/hallmark": "hallmark-design",
    "OpenMontageInc/OpenMontage": "openmontage",
    "Vincentwei1021/video-shotcraft": "video-shotcraft",
    "heygen-com/hyperframes": "hyperframes",
    "nexu-io/openmotion": "openmotion",
    "mattypark/Motion-graphics-skill": "mattypark-motion-graphics-skill",
    "kajisho5/ffmpeg-skill": "kajisho5-ffmpeg-skill",
    "Barty-Bart/motion-graphics": "barty-motion-graphics",
    "mojs/mojs": "mojs-animation",
    "astrofox-io/astrofox": "astrofox-visualizer",
    "samuelgursky/davinci-resolve-mcp": "davinci-resolve-mcp",
    "tmoroney/auto-subs": "auto-subs",
    "zelikos/davincibox": "davincibox",
    "EdvinNilsson/ffmpeg_encoder_plugin": "ffmpeg-encoder-plugin",
    "emircbngl/davinci-resolve-mcp-free": "davinci-resolve-mcp-free",
    "flamexnreal/davinci-resolve-ai-bridge-mcp": "davinci-resolve-ai-bridge-mcp",
    "PhiloLabs/agentic-vbench": "agentic-vbench",
    "fabox-os/Picasso-Suite": "picasso-suite",
    "SublimeText-Markdown/MarkdownEditing": "sublime-markdown-editing",
    "multimodal-art-projection/YuE": "yue-music-generation",
    "Stirling-Tools/Stirling-PDF": "stirling-pdf",
    "jeremieLouvaert/ComfyUI-Darkroom": "comfyui-darkroom",
    "mattpocock/skills": "mattpocock-skills",
    "Leonxlnx/taste-skill": "taste-skill",
    "anthropics/skills": "anthropics-skills",
    "nextlevelbuilder/ui-ux-pro-max-skill": "ui-ux-pro-max-skill",
}

TEXT_EXTS = {
    ".md", ".txt", ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx",
    ".sh", ".json", ".yaml", ".yml", ".toml", ".glsl", ".frag", ".vert",
    ".css", ".html", ".svg", ".swift", ".java", ".kt", ".go", ".rs", ".csv"
}


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, min(len(lines), 100)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :]).lstrip("\n")
    return text


def read_text_head(path: str, max_chars: int = 12000) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read(max_chars)
    except Exception:
        return ""


def subskill_dst_rel(rel_path: str) -> str:
    d, b = os.path.split(rel_path)
    if b.lower() == "skill.md":
        b = "skill.ref.md"
    elif b.lower().endswith("skill.md"):
        b = b[:-len("skill.md")] + "skill.ref.md"
    return os.path.join(d, b) if d else b


def copy_lightweight_docs(src_repo: str, dst_skill_dir: str, skill_files: list, readmes: list):
    ref_dir = os.path.join(dst_skill_dir, "references")
    sub_dir = os.path.join(dst_skill_dir, "subskills")
    if os.path.isdir(sub_dir):
        shutil.rmtree(sub_dir)
    os.makedirs(ref_dir, exist_ok=True)

    # Copy root readmes/AGENTS/CLAUDE
    for r in readmes:
        src = os.path.join(src_repo, r)
        if os.path.isfile(src) and os.path.getsize(src) <= 512_000:
            shutil.copy2(src, os.path.join(ref_dir, os.path.basename(r)))

    # Copy original SKILL.md files as skill.ref.md (preserving relative hierarchy under subskills/)
    if skill_files:
        os.makedirs(sub_dir, exist_ok=True)
        for sf in skill_files:
            rel = subskill_dst_rel(sf["rel_path"])
            src = os.path.join(src_repo, sf["rel_path"])
            dst = os.path.join(sub_dir, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.isfile(src) and os.path.getsize(src) <= 1_000_000:
                shutil.copy2(src, dst)
            # Copy small sibling files for focused repos (<=25 skills); mega-packs reference repos/<slug>/ directly
            if len(skill_files) <= 25:
                s_parent = os.path.dirname(src)
                d_parent = os.path.dirname(dst)
                if os.path.abspath(s_parent) != os.path.abspath(src_repo):
                    copied = 0
                    for sub_root, sub_dirs, sub_names in os.walk(s_parent):
                        sub_dirs[:] = [d for d in sub_dirs if not d.startswith(".") and d not in ("node_modules", ".venv", "__pycache__", "dist", "build")]
                        for fn in sub_names:
                            if copied >= 40:
                                break
                            if fn.startswith(".") or fn.lower().endswith("skill.md"):
                                continue
                            ext = os.path.splitext(fn)[1].lower()
                            if ext in TEXT_EXTS:
                                fpath = os.path.join(sub_root, fn)
                                if os.path.getsize(fpath) <= 256_000:
                                    r2 = os.path.relpath(fpath, s_parent)
                                    target = os.path.join(d_parent, r2)
                                    os.makedirs(os.path.dirname(target), exist_ok=True)
                                    if not os.path.exists(target):
                                        shutil.copy2(fpath, target)
                                        copied += 1


def make_trigger_description(repo: str, category: str, user_note: str, skill_files: list) -> str:
    clean_note = user_note.strip().rstrip(".")
    base = f"Use when working with {repo} ({category}) — {clean_note}."
    if skill_files and len(skill_files) > 1:
        names = [s.get("name") or os.path.basename(os.path.dirname(s["rel_path"])) for s in skill_files[:8]]
        names = [n for n in names if n and n != "."]
        if names:
            base += f" Includes {len(skill_files)} skills such as {', '.join(names[:6])}."
    if len(base) > 480:
        base = base[:477].rstrip() + "..."
    return base


def build_repo_skill(audit_entry: dict, install_entry: dict, skip_existing_custom: bool = True) -> dict:
    repo = audit_entry["repo"]
    slug = audit_entry["slug"]
    skill_name = SKILL_NAME_MAP[repo]
    sdir = os.path.join(SKILLS_DIR, skill_name)
    os.makedirs(sdir, exist_ok=True)

    rdir = resolve_hub_path(audit_entry["path"])
    rdir_rel = os.path.relpath(rdir, HUB_ROOT)
    sdir_rel = os.path.relpath(sdir, HUB_ROOT)
    skill_files = audit_entry.get("skill_files", [])
    readmes = audit_entry.get("readmes", [])
    manifests = audit_entry.get("manifests", {})
    category = audit_entry["category"]
    user_note = audit_entry["user_note"]
    inst_status = install_entry.get("status", "unknown")
    venv_raw = install_entry.get("venv")
    venv_rel = os.path.relpath(resolve_hub_path(venv_raw), HUB_ROOT) if venv_raw else None
    notes = install_entry.get("notes", [])

    copy_lightweight_docs(rdir, sdir, skill_files, readmes)

    # Extract README overview snippet
    readme_body = ""
    for cand in ("README.md", "README.en.md", "AGENTS.md", "CLAUDE.md"):
        p = os.path.join(rdir, cand)
        if os.path.isfile(p):
            readme_body = read_text_head(p, 6000)
            break

    # Extract single primary SKILL.md body if 1-4 skills
    primary_bodies = []
    if 1 <= len(skill_files) <= 4:
        for sf in skill_files:
            p = os.path.join(rdir, sf["rel_path"])
            txt = strip_frontmatter(read_text_head(p, 35000))
            primary_bodies.append((sf["rel_path"], subskill_dst_rel(sf["rel_path"]), sf.get("name"), sf.get("description"), txt))

    # Write ALL_SUBSKILLS.md if > 15 subskills
    all_subskills_rel = None
    if len(skill_files) > 15:
        all_subskills_rel = "references/ALL_SUBSKILLS.md"
        with open(os.path.join(sdir, all_subskills_rel), "w", encoding="utf-8") as f:
            f.write(f"# All {len(skill_files)} Skills in `{repo}`\n\n")
            f.write("| # | Skill Name | Preserved Copy | Description |\n")
            f.write("|---|---|---|---|\n")
            for idx, sf in enumerate(skill_files, 1):
                nm = (sf.get("name") or os.path.basename(os.path.dirname(sf["rel_path"])) or "root").replace("|", "\\|")
                rp = subskill_dst_rel(sf["rel_path"]).replace("|", "\\|")
                ds = (sf.get("description") or "").replace("\n", " ").replace("|", "\\|")[:200]
                f.write(f"| {idx} | `{nm}` | `subskills/{rp}` | {ds} |\n")

    # Build package/scripts summary
    pkg_lines = []
    for pj in manifests.get("package.json", []):
        scripts = pj.get("scripts") or []
        pkg_lines.append(f"- Node (`{pj['rel_path']}`): package `{pj.get('name')}`, scripts: `{', '.join(scripts[:15]) or 'none'}`")
    for k in ("pyproject.toml", "setup.py", "requirements.txt"):
        if k in manifests:
            pkg_lines.append(f"- Python (`{k}`): installed into venv `{venv_rel}`" if venv_rel else f"- Python (`{k}`)")
    if "go.mod" in manifests:
        pkg_lines.append("- Go (`go.mod`): dependencies downloaded via `go mod download`")
    if "Cargo.toml" in manifests:
        pkg_lines.append("- Rust (`Cargo.toml`): crates fetched via `cargo fetch`")
    if "Package.swift" in manifests:
        pkg_lines.append("- Swift (`Package.swift`): iOS/macOS SwiftUI package")

    # If repo has SKILL.md files, build full detailed SKILL.md automatically from real contents
    # If repo has 0 SKILL.md files, mark needs_custom_authoring unless skip_existing_custom=False
    skill_md_path = os.path.join(sdir, "SKILL.md")
    skill_md_rel = os.path.relpath(skill_md_path, HUB_ROOT)
    desc = make_trigger_description(repo, category, user_note, skill_files)

    if skill_files or not skip_existing_custom:
        lines = [
            "---",
            f"name: {skill_name}",
            f"description: {json.dumps(desc)}",
            "---",
            "",
            f"# {repo}",
            "",
            "## Overview",
            "",
            f"{user_note}",
            "",
            f"- **GitHub:** `https://github.com/{repo}`",
            f"- **Local Repository:** `{rdir_rel}` (relative to hub root)",
            f"- **Skill Package:** `{sdir_rel}`",
            f"- **Category:** `{category}`",
            f"- **Install Status:** `{inst_status}`",
        ]
        if venv_rel:
            lines.append(f"- **Python Virtualenv:** `{venv_rel}` (activate or run `{venv_rel}/bin/python`)")
        if pkg_lines:
            lines.append("\n### Installed Manifests & Tooling\n")
            lines.extend(pkg_lines)
        mcp_files = audit_entry.get("mcp_files", [])
        if mcp_files:
            lines.append("\n### MCP Server Configuration\n")
            for mf in mcp_files:
                mpath = os.path.join(rdir, mf)
                mtxt = read_text_head(mpath, 1200).strip()
                lines.append(f"- `{mf}`:\n```json\n{mtxt}\n```")
        if notes:
            lines.append("\n### Platform & Environment Notes\n")
            for n in notes:
                lines.append(f"- {n}")

        if primary_bodies:
            lines.append("\n## Detailed Skill Instructions (From Repository)\n")
            for rp, dst_rp, nm, dsc, body in primary_bodies:
                lines.append(f"### Source: `{rp}`" + (f" (`{nm}`)" if nm else ""))
                lines.append(f"\nPreserved copy: `subskills/{dst_rp}`\n")
                if dsc:
                    lines.append(f"> {dsc}\n")
                lines.append(body.strip())
                lines.append("")
        elif skill_files:
            lines.append(f"\n## Included Sub-Skills ({len(skill_files)} total)\n")
            lines.append(
                f"All original `SKILL.md` files and supporting scripts/references are preserved in `{sdir_rel}/subskills/` (and in `{rdir_rel}`)."
            )
            if all_subskills_rel:
                lines.append(f"\nFull searchable table of all {len(skill_files)} sub-skills: [{all_subskills_rel}](./{all_subskills_rel})\n")
            lines.append("\n| Skill Name | Path | Trigger / Summary |")
            lines.append("|---|---|---|")
            for sf in skill_files[:40]:
                nm = (sf.get("name") or os.path.basename(os.path.dirname(sf["rel_path"])) or "root").replace("|", "\\|")
                rp = subskill_dst_rel(sf["rel_path"]).replace("|", "\\|")
                ds = (sf.get("description") or "").replace("\n", " ").replace("|", "\\|")[:140]
                lines.append(f"| `{nm}` | `subskills/{rp}` | {ds} |")
            if len(skill_files) > 40:
                lines.append(f"\n*...and {len(skill_files) - 40} more sub-skills listed in `references/ALL_SUBSKILLS.md`.*")

        if readme_body and not primary_bodies:
            lines.append("\n## Repository Guide & Usage Excerpt\n")
            lines.append(f"Full README preserved at `references/` and `{rdir_rel}/README.md`.\n")
            lines.append(readme_body[:3500].strip())

        with open(skill_md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines).rstrip() + "\n")

    return {
        "repo": repo,
        "slug": slug,
        "skill_name": skill_name,
        "skill_path": skill_md_rel,
        "skill_dir": sdir_rel,
        "repo_path": rdir_rel,
        "category": category,
        "user_note": user_note,
        "install_status": inst_status,
        "venv": venv_rel,
        "original_skill_count": len(skill_files),
        "needs_custom_authoring": len(skill_files) == 0,
        "subskills": [
            {
                "name": sf.get("name"),
                "description": sf.get("description"),
                "rel_path": sf["rel_path"],
            }
            for sf in skill_files
        ],
    }


def main():
    with open(AUDIT_JSON) as f:
        audit = json.load(f)
    install_map = {}
    if os.path.isfile(INSTALL_JSON):
        with open(INSTALL_JSON) as f:
            for item in json.load(f):
                install_map[item["repo"]] = item

    os.makedirs(SKILLS_DIR, exist_ok=True)
    manifest_repos = []
    needs_custom = []
    total_sub = 0

    for a in audit:
        inst = install_map.get(a["repo"], {})
        entry = build_repo_skill(a, inst, skip_existing_custom=True)
        manifest_repos.append(entry)
        total_sub += entry["original_skill_count"]
        if entry["needs_custom_authoring"]:
            needs_custom.append(entry["repo"])

    manifest = {
        "hub_root": ".",
        "repos_count": len(manifest_repos),
        "subskills_count": total_sub,
        "repos": manifest_repos,
    }
    with open(MANIFEST_JSON, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    # Write CATALOG.md
    with open(CATALOG_MD, "w", encoding="utf-8") as f:
        f.write("# Motion Skills Hub — Complete Catalog\n\n")
        f.write(f"- **Total Repositories:** {len(manifest_repos)}\n")
        f.write(f"- **Original `SKILL.md` Files Indexed:** {total_sub}\n")
        f.write(f"- **Hub Manager Skill:** [`motion-skills-hub`](./skills/motion-skills-hub/SKILL.md)\n\n")
        f.write("| # | Repository | Skill Name | Category | Install Status | Original Skills |\n")
        f.write("|---|---|---|---|---|---|\n")
        for idx, r in enumerate(manifest_repos, 1):
            f.write(
                f"| {idx} | [`{r['repo']}`](https://github.com/{r['repo']}) | [`{r['skill_name']}`](./{r['skill_path']}) | `{r['category']}` | `{r['install_status']}` | {r['original_skill_count']} |\n"
            )

    print(f"Built manifest for {len(manifest_repos)} repos ({total_sub} original SKILL.md indexed).")
    print(f"Repos needing bespoke custom SKILL.md authoring ({len(needs_custom)}):", needs_custom)


if __name__ == "__main__":
    main()
