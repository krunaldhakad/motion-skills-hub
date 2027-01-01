---
name: motion-skills-hub
description: Use when discovering, running, updating, or adding animation, 3D, DaVinci Resolve MCP, color grading, video editing, sound-effects, AI music, or engineering skills inside /home/antigravity/motion-skills-hub.
---

# Motion & Media Skills Hub

All **79 installed GitHub repositories** (`63` from batch 1 + `16` new additions including `OpenMontage` verified up-to-date), virtual environments, toolchains, and detailed skills live in one unified folder: `/home/antigravity/motion-skills-hub/`.

## Directory Layout

- `repos/<owner>__<repo>/` — Git clones of every verified open-source repository
- `skills/<skill-name>/SKILL.md` — Detailed Antigravity skill for every repository (plus `2,364` preserved original `SKILL.md` sub-skills and references)
- `venvs/core/` & `venvs/<owner>__<repo>/` — Isolated per-repo Python virtual environments (plus CPU PyTorch for YuE2 music & Python 3.13 env for Stirling-PDF AI engine)
- `tools/blender/` — Blender 5.3 (`blender` on `PATH` via `~/.local/bin/blender`)
- `manifest.json` & `CATALOG.md` — Full searchable index across all 79 repositories and 2,364 indexed original sub-skills
- `scripts/hub.py` (`motion-hub`) — Manager CLI for searching, syncing, and adding new repositories

## Newly Added Domains (Batch 2)

- **DaVinci Resolve MCPs, Subtitles & Linux Tooling:** `davinci-resolve-mcp`, `davinci-resolve-mcp-free`, `davinci-resolve-ai-bridge-mcp`, `auto-subs`, `davincibox`, `ffmpeg-encoder-plugin`
- **Video NLE, Benchmarks, Music & Color Grading:** `picasso-suite`, `agentic-vbench`, `yue-music-generation`, `comfyui-darkroom`, `openmontage`
- **Engineering, UI/UX & Productivity Packs:** `mattpocock-skills`, `taste-skill`, `anthropics-skills`, `ui-ux-pro-max-skill`, `stirling-pdf`, `sublime-markdown-editing`

## Common Commands

### List or search all repos and sub-skills

```bash
motion-hub list
motion-hub search <keyword>
```

### Add a new GitHub repository into this same folder in the future

```bash
motion-hub add <owner/repo> --category <category> --note "<when to use>"
```

This single command automatically:
1. Records the repo in `/home/antigravity/motion-skills-hub/repos.json`
2. Clones it into `/home/antigravity/motion-skills-hub/repos/<owner>__<repo>/`
3. Installs its Node.js (`npm`/`pnpm`/`yarn`/`bun`) and Python (`uv` isolated venv) dependencies
4. Generates/extracts its detailed `SKILL.md` + references into `/home/antigravity/motion-skills-hub/skills/<skill-name>/`
5. Symlinks it into `/home/antigravity/.agents/skills/`
