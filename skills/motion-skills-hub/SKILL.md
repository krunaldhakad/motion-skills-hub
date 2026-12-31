---
name: motion-skills-hub
description: Use when discovering, running, updating, or adding animation, 3D, Blender, Manim, Remotion, Three.js, motion-graphics, video-editing, or sound-effects repositories and skills inside /home/antigravity/motion-skills-hub.
---

# Motion & Animation Skills Hub

All 63+ installed GitHub repositories, virtual environments, tools, and detailed skills live in a single unified folder: `/home/antigravity/motion-skills-hub/`.

## Directory Layout

- `repos/<owner>__<repo>/` — Git clones of every repository
- `skills/<skill-name>/SKILL.md` — Detailed Antigravity skill for every repository (plus preserved original `SKILL.md` sub-skills and references)
- `venvs/core/` — Shared Python 3.12 toolchain (`manim`, `moviepy`, `opencv-python-headless`, `pillow`, `numpy`, `scipy`, `librosa`, `pydub`, `elevenlabs`, `yt-dlp`)
- `venvs/<owner>__<repo>/` — Isolated per-repo Python virtual environments
- `tools/blender/` — Blender 5.3 (`blender` on `PATH` via `~/.local/bin/blender`)
- `manifest.json` & `CATALOG.md` — Full searchable index of all repositories and 2,188+ sub-skills
- `scripts/hub.py` (or `motion-hub`) — Manager CLI for searching, syncing, and adding new repositories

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
3. Installs its Node.js (`npm`/`pnpm`/`yarn`) and Python (`uv` isolated venv) dependencies
4. Generates/extracts its detailed `SKILL.md` + references into `/home/antigravity/motion-skills-hub/skills/<skill-name>/`
5. Symlinks it into `/home/antigravity/.agents/skills/`
