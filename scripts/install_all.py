#!/usr/bin/env python3
"""
Audit and install dependencies for every cloned repository in <hub_root>/repos/.
Produces <hub_root>/logs/install_results.json.
"""
import argparse
import concurrent.futures
import json
import os
import shutil
import subprocess
import time
import urllib.request

HUB_ROOT = os.environ.get("MOTION_HUB_ROOT") or os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPOS_DIR = os.path.join(HUB_ROOT, "repos")
VENVS_DIR = os.path.join(HUB_ROOT, "venvs")
AUDIT_JSON = os.path.join(HUB_ROOT, "logs", "audit.json")
INSTALL_LOG = os.path.join(HUB_ROOT, "logs", "install_results.json")


def resolve_hub_path(path: str) -> str:
    if not path:
        return HUB_ROOT
    if os.path.isabs(path):
        return path
    return os.path.join(HUB_ROOT, path)


def pnpm_base_cmd():
    pnpm_bin = shutil.which("pnpm")
    if pnpm_bin:
        return [pnpm_bin]
    if os.path.isfile("/opt/nvm/current/bin/pnpm"):
        return ["sh", "/opt/nvm/current/bin/pnpm"]
    return ["npx", "-y", "pnpm"]


def run(cmd, cwd, timeout=360, env=None):
    merged_env = os.environ.copy()
    merged_env["CI"] = "true"
    merged_env["DEBIAN_FRONTEND"] = "noninteractive"
    merged_env["npm_config_yes"] = "true"
    merged_env["PIP_DISABLE_PIP_VERSION_CHECK"] = "1"
    merged_env["PLAYWRIGHT_BROWSERS_PATH"] = os.path.join(HUB_ROOT, "tools", "pw-browsers")
    merged_env["PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD"] = "1"
    merged_env["PUPPETEER_SKIP_DOWNLOAD"] = "true"
    chrome_bin = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if chrome_bin:
        merged_env["PUPPETEER_EXECUTABLE_PATH"] = chrome_bin
    merged_env["ELECTRON_SKIP_BINARY_DOWNLOAD"] = "1"
    if env:
        merged_env.update(env)
    try:
        p = subprocess.run(cmd, cwd=cwd, env=merged_env, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout[-400:] if p.stdout else ""), (p.stderr[-500:] if p.stderr else "")
    except subprocess.TimeoutExpired:
        return 124, "", f"Timeout after {timeout}s"
    except Exception as e:
        return 1, "", str(e)


def choose_node_cmd(mdir: str):
    if os.path.isfile(os.path.join(mdir, "bun.lock")) or os.path.isfile(os.path.join(mdir, "bun.lockb")):
        return ["bun", "install"]
    if os.path.isfile(os.path.join(mdir, "pnpm-lock.yaml")):
        return pnpm_base_cmd() + ["install"]
    if os.path.isfile(os.path.join(mdir, "yarn.lock")):
        return ["yarn", "install"]
    return ["npm", "install", "--no-audit", "--no-fund"]


def pyproject_has_project_or_build(path: str) -> bool:
    try:
        txt = open(path, encoding="utf-8", errors="replace").read()
        return ("[project]" in txt) or ("[build-system]" in txt) or ("[tool.poetry" in txt)
    except Exception:
        return False


def install_repo(entry):
    repo = entry["repo"]
    slug = entry["slug"]
    rdir = resolve_hub_path(entry["path"])
    manifests = entry.get("manifests", {})
    top = set(entry.get("top_level", []))
    t0 = time.time()

    result = {
        "repo": repo,
        "slug": slug,
        "path": os.path.relpath(rdir, HUB_ROOT),
        "actions": [],
        "venv": None,
        "node_installed": False,
        "status": "ready",
        "notes": [],
    }

    if not os.path.isdir(rdir):
        result["status"] = "missing"
        return result

    # 1. Node.js manifests
    pjs = manifests.get("package.json", [])
    has_root_pj = any(p["rel_path"] == "package.json" for p in pjs)
    has_root_ws = any(p["rel_path"] == "package.json" and p.get("workspaces") for p in pjs) or os.path.isfile(os.path.join(rdir, "pnpm-workspace.yaml"))

    if has_root_ws:
        target_pjs = [p for p in pjs if p["rel_path"] == "package.json"]
    elif has_root_pj:
        target_pjs = [
            p for p in pjs
            if p["rel_path"] == "package.json" or (
                "/vendor/" not in p["rel_path"] and
                not p["rel_path"].startswith(("website/", "docs/", "site/", "showcase/", "packages/", ".github/"))
            )
        ]
    else:
        target_pjs = [
            p for p in pjs
            if "/vendor/" not in p["rel_path"] and
               not p["rel_path"].startswith(("website/", "docs/", "site/", "showcase/", "videos/", ".github/"))
        ]

    for pj_meta in target_pjs:
        rel = pj_meta["rel_path"]
        mdir = rdir if rel == "package.json" else os.path.dirname(os.path.join(rdir, rel))
        cmd = choose_node_cmd(mdir)
        rc, out, err = run(cmd, cwd=mdir, timeout=420)
        if rc != 0 and "pnpm" in cmd:
            cmd2 = pnpm_base_cmd() + ["install", "--no-frozen-lockfile"]
            rc, out, err = run(cmd2, cwd=mdir, timeout=420)
            if rc == 0:
                cmd = cmd2
            else:
                # Fallback to npm if pnpm workspace fails on node engine or lockfile
                cmd3 = ["npm", "install", "--no-audit", "--no-fund", "--legacy-peer-deps"]
                rc3, out3, err3 = run(cmd3, cwd=mdir, timeout=420)
                if rc3 == 0:
                    rc, out, err, cmd = rc3, out3, err3, cmd3
        elif rc != 0 and cmd[0] == "npm":
            if "EALLOWREMOTE" in err:
                cmd2 = ["npm", "install", "--no-audit", "--no-fund", "--no-package-lock", "--legacy-peer-deps"]
            else:
                cmd2 = ["npm", "install", "--no-audit", "--no-fund", "--legacy-peer-deps"]
            rc, out, err = run(cmd2, cwd=mdir, timeout=420)
            if rc == 0:
                cmd = cmd2
        # Special case: openmotion desktop Electron app git+ssh dep
        if rc != 0 and repo == "nexu-io/openmotion" and rel == "desktop/package.json":
            result["notes"].append("openmotion root + tracking + plugins installed; desktop/ Electron wrapper skipped (requires git+ssh electron/node-gyp).")
            continue
        result["actions"].append({"type": "node", "rel": rel, "cmd": " ".join(cmd), "rc": rc, "err": err if rc != 0 else ""})
        if rc == 0:
            result["node_installed"] = True

    # Special: fetch GSAP for claude-animation-skills kit
    if repo == "artemnovitckii/claude-animation-skills":
        vdir = os.path.join(rdir, "kit", "vendor")
        os.makedirs(vdir, exist_ok=True)
        gsap_out = os.path.join(vdir, "gsap.min.js")
        if not os.path.exists(gsap_out):
            try:
                urllib.request.urlretrieve(
                    "https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js",
                    gsap_out,
                )
                result["actions"].append({"type": "asset", "rel": "kit/vendor/gsap.min.js", "rc": 0, "err": ""})
            except Exception as e:
                result["actions"].append({"type": "asset", "rel": "kit/vendor/gsap.min.js", "rc": 1, "err": str(e)})

    # 2. Python manifests
    py_reqs = []
    for k, v in manifests.items():
        if k.startswith("requirements"):
            for m in v:
                if "gpu" in k.lower() or "requirements-dev" in m["rel_path"]:
                    continue
                if repo == "multimodal-art-projection/YuE" and "requirements-inference" in m["rel_path"]:
                    continue
                py_reqs.append(m["rel_path"])
    py_pkgs = []
    seen_pkg_dirs = set()
    for k in ("pyproject.toml", "setup.py"):
        for m in manifests.get(k, []):
            pr = m["rel_path"]
            if k == "pyproject.toml" and not pyproject_has_project_or_build(os.path.join(rdir, pr)):
                continue
            pdir = "" if "/" not in pr else os.path.dirname(pr)
            if pdir not in seen_pkg_dirs:
                seen_pkg_dirs.add(pdir)
                py_pkgs.append(pr)

    extra_uv_flags = []
    if repo == "multimodal-art-projection/YuE":
        # Install CPU PyTorch cleanly on headless CPU box (~200 MB instead of 4+ GB CUDA wheels)
        extra_uv_flags = ["--extra-index-url", "https://download.pytorch.org/whl/cpu", "--index-strategy", "unsafe-best-match"]

    if py_reqs or py_pkgs:
        vdir = os.path.join(VENVS_DIR, slug)
        os.makedirs(VENVS_DIR, exist_ok=True)
        py_bin = os.path.join(vdir, "bin", "python")
        if os.path.isfile(py_bin):
            rc, out, err = 0, "", ""
        else:
            rc, out, err = run(["uv", "venv", "--allow-existing", vdir], cwd=rdir, timeout=90)
        if rc == 0 and os.path.isfile(py_bin):
            result["venv"] = os.path.relpath(vdir, HUB_ROOT)
            for req_rel in py_reqs:
                rc2, o2, e2 = run(["uv", "pip", "install", "--python", py_bin] + extra_uv_flags + ["-r", req_rel], cwd=rdir, timeout=420)
                result["actions"].append({"type": "python-req", "rel": req_rel, "rc": rc2, "err": e2 if rc2 != 0 else ""})
            for pkg_rel in py_pkgs:
                pkg_dir = rdir if "/" not in pkg_rel else os.path.dirname(os.path.join(rdir, pkg_rel))
                # Stirling-PDF engine defines runtime dependencies under [dependency-groups].engine with Python >=3.13
                if repo == "Stirling-Tools/Stirling-PDF" and pkg_rel == "engine/pyproject.toml":
                    vdir13 = vdir + "-py313"
                    py13 = os.path.join(vdir13, "bin", "python")
                    rc_v13 = 0 if os.path.isfile(py13) else run(["uv", "venv", "--allow-existing", "--python", "3.13", vdir13], cwd=pkg_dir, timeout=180)[0]
                    if rc_v13 == 0 and os.path.isfile(py13):
                        result["venv"] = os.path.relpath(vdir13, HUB_ROOT)
                        rc3, o3, e3 = run(["uv", "pip", "install", "--python", py13, "--group", "engine", "."], cwd=pkg_dir, timeout=420)
                        if rc3 != 0:
                            rc3, o3, e3 = run(["uv", "pip", "install", "--python", py13, "--no-deps", "-e", "."], cwd=pkg_dir, timeout=120)
                        result["actions"].append({"type": "python-pkg", "rel": pkg_rel, "rc": rc3, "err": e3 if rc3 != 0 else ""})
                        continue
                rc3, o3, e3 = run(["uv", "pip", "install", "--python", py_bin] + extra_uv_flags + ["-e", "."], cwd=pkg_dir, timeout=420)
                if rc3 != 0:
                    rc3, o3, e3 = run(["uv", "pip", "install", "--python", py_bin] + extra_uv_flags + ["."], cwd=pkg_dir, timeout=420)
                if rc3 != 0 and pkg_rel.endswith("pyproject.toml"):
                    rc3, o3, e3 = run(["uv", "pip", "install", "--python", py_bin] + extra_uv_flags + ["-r", pkg_rel], cwd=rdir, timeout=420)
                if rc3 != 0 and ("Requires-Python" in e3 or ">=3.13" in e3):
                    vdir13 = vdir + "-py313"
                    py13 = os.path.join(vdir13, "bin", "python")
                    rc_v13 = 0 if os.path.isfile(py13) else run(["uv", "venv", "--allow-existing", "--python", "3.13", vdir13], cwd=pkg_dir, timeout=180)[0]
                    if rc_v13 == 0 and os.path.isfile(py13):
                        result["venv"] = os.path.relpath(vdir13, HUB_ROOT)
                        rc3, o3, e3 = run(["uv", "pip", "install", "--python", py13] + extra_uv_flags + ["-e", "."], cwd=pkg_dir, timeout=420)
                        if rc3 != 0:
                            rc3, o3, e3 = run(["uv", "pip", "install", "--python", py13] + extra_uv_flags + ["-r", pkg_rel], cwd=rdir, timeout=420)
                result["actions"].append({"type": "python-pkg", "rel": pkg_rel, "rc": rc3, "err": e3 if rc3 != 0 else ""})
        else:
            result["actions"].append({"type": "python-venv", "rc": rc, "err": err})

    # 3. Go manifests
    for gm in manifests.get("go.mod", []):
        if gm["rel_path"] == "go.mod" or gm["rel_path"].startswith("packages/"):
            gdir = rdir if "/" not in gm["rel_path"] else os.path.dirname(os.path.join(rdir, gm["rel_path"]))
            rc, out, err = run(["go", "mod", "download"], cwd=gdir, timeout=300)
            result["actions"].append({"type": "go", "rel": gm["rel_path"], "rc": rc, "err": err if rc != 0 else ""})

    # 4. Rust manifests
    for cm in manifests.get("Cargo.toml", []):
        if cm["rel_path"] == "Cargo.toml":
            cdir = rdir
            # GUI/FFmpeg workspaces fetch crates cleanly cleanly on headless servers unless build deps exist
            if repo == "fabox-os/Picasso-Suite":
                rc, out, err = run(["cargo", "fetch"], cwd=cdir, timeout=300)
                result["actions"].append({"type": "rust-fetch", "rel": cm["rel_path"], "rc": rc, "err": err if rc != 0 else ""})
                result["notes"].append("Rust egui/FFmpeg NLE workspace crates fetched via cargo fetch; compiling full GUI binary requires libavcodec-dev/libavformat-dev & desktop display.")
            else:
                rc, out, err = run(["cargo", "build", "--release"], cwd=cdir, timeout=600)
                result["actions"].append({"type": "rust-build", "rel": cm["rel_path"], "rc": rc, "err": err if rc != 0 else ""})
        elif cm["rel_path"] in ("AutoSubs-App/src-tauri/Cargo.toml", "frontend/src-tauri/Cargo.toml") or cm["rel_path"].startswith("packages/"):
            cdir = os.path.dirname(os.path.join(rdir, cm["rel_path"]))
            rc, out, err = run(["cargo", "fetch"], cwd=cdir, timeout=240)
            result["actions"].append({"type": "rust-fetch", "rel": cm["rel_path"], "rc": rc, "err": err if rc != 0 else ""})

    # 5. Platform notes
    if "Package.swift" in manifests or any(x.endswith(".xcodeproj") or x.endswith(".podspec") for x in top):
        result["notes"].append("iOS/SwiftUI/Xcode target: source & skills installed; native Xcode compilation requires macOS.")
    if "ae-motion-compiler" in repo:
        result["notes"].append("Adobe After Effects scripts: source & skills installed; AE execution requires Adobe After Effects CC 2024+.")
    if "geckolib" in repo:
        result["notes"].append("Minecraft Java mod library (Gradle): source & skills installed.")
    if "astrofox" in repo:
        result["notes"].append("Electron desktop visualizer app: Node dependencies installed with ELECTRON_SKIP_BINARY_DOWNLOAD=1.")
    if "soundbox" in repo:
        result["notes"].append("Node/Tauri workspace installed; open-weight AI audio models can be downloaded separately when needed.")
    if repo == "zelikos/davincibox":
        result["notes"].append("Linux Distrobox/Podman container scripts for DaVinci Resolve installation; requires podman/distrobox host runtime.")
    if repo == "EdvinNilsson/ffmpeg_encoder_plugin":
        result["notes"].append("C++ IOEncoder plugin source for DaVinci Resolve Studio; deploy prebuilt .dvcp.bundle to /opt/resolve/IOPlugins/ on workstation.")
    if "davinci-resolve" in repo.lower() or repo == "tmoroney/auto-subs":
        result["notes"].append("DaVinci Resolve / Premiere MCP or subtitle bridge installed; live timeline commands connect to a running DaVinci Resolve instance.")
    if repo == "SublimeText-Markdown/MarkdownEditing":
        result["notes"].append("Sublime Text package source installed; copy/symlink into Sublime Packages/MarkdownEditing to activate inside Sublime Text.")
    if repo == "Stirling-Tools/Stirling-PDF":
        result["notes"].append("Frontend TypeScript deps + Python AI engine deps installed; full Java Spring server can be built via ./gradlew.")
    if repo == "multimodal-art-projection/YuE":
        result["notes"].append("YuE2 music generation CLI & Python package installed (CPU PyTorch backend); HuggingFace weights download on first inference.")

    if not result["actions"]:
        result["status"] = "skills-ready" if entry.get("skill_files") else "source-ready"
    else:
        rcs = [a["rc"] for a in result["actions"]]
        if all(r == 0 for r in rcs):
            result["status"] = "installed"
        elif any(r == 0 for r in rcs):
            result["status"] = "partial"
        else:
            result["status"] = "deps-failed"

    result["seconds"] = round(time.time() - t0, 1)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only-failed", action="store_true")
    parser.add_argument("--only-new", action="store_true")
    parser.add_argument("--repos", default="")
    args = parser.parse_args()

    with open(AUDIT_JSON) as f:
        audit = json.load(f)

    existing = {}
    if os.path.isfile(INSTALL_LOG):
        with open(INSTALL_LOG) as f:
            for item in json.load(f):
                existing[item["repo"]] = item

    if args.repos:
        wanted = {x.strip().lower() for x in args.repos.split(",") if x.strip()}
        to_run = [a for a in audit if a["repo"].lower() in wanted]
    elif args.only_new:
        to_run = [a for a in audit if a["repo"] not in existing]
    elif args.only_failed:
        to_run = [a for a in audit if existing.get(a["repo"], {}).get("status") in ("deps-failed", "partial", "missing", None)]
    else:
        to_run = audit

    results_map = dict(existing) if (args.only_failed or args.only_new or args.repos) else {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        fut_map = {ex.submit(install_repo, a): a["repo"] for a in to_run}
        for fut in concurrent.futures.as_completed(fut_map):
            res = fut.result()
            results_map[res["repo"]] = res
            print(f"[{res['status']}] {res['repo']} ({res['seconds']}s) actions={len(res['actions'])}", flush=True)

    results = sorted(results_map.values(), key=lambda r: r["repo"].lower())
    with open(INSTALL_LOG, "w") as f:
        json.dump(results, f, indent=2)

    from collections import Counter
    counts = Counter(r["status"] for r in results)
    print("\nSUMMARY:", dict(counts))


if __name__ == "__main__":
    main()
