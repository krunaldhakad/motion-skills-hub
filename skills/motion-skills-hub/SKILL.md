---
name: motion-skills-hub
description: Use when discovering, running, updating, or adding animation, 3D, DaVinci Resolve MCP, color grading, video editing, sound-effects, AI music, or engineering skills inside motion-skills-hub.
---

# Motion & Media Skills Hub

All **79 installed GitHub repositories**, virtual environments, toolchains, and detailed skills live inside one unified, portable hub folder (`motion-skills-hub/`, optionally configurable via `$MOTION_HUB_ROOT`).

## Directory Layout (Relative to Hub Root)

- `repos/<owner>__<repo>/` — Git clones of every verified open-source repository
- `skills/<skill-name>/SKILL.md` — Detailed agent skill for every repository (plus `2,364` preserved original `SKILL.md` sub-skills and references)
- `venvs/core/` & `venvs/<owner>__<repo>/` — Isolated per-repo Python virtual environments (plus CPU PyTorch for YuE2 music & Python 3.13 env for Stirling-PDF AI engine)
- `tools/blender/` — Standalone toolchains such as Blender 5.3 (`blender` on `PATH`)
- `manifest.json` & `CATALOG.md` — Full searchable index across all 79 repositories and 2,364 indexed original sub-skills
- `scripts/hub.py` (`motion-hub`) — Manager CLI for searching, syncing (`~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.cursor/skills`), and adding new repositories

## Newly Added Domains (Batch 2)

- **DaVinci Resolve MCPs, Subtitles & Linux Tooling:** `davinci-resolve-mcp`, `davinci-resolve-mcp-free`, `davinci-resolve-ai-bridge-mcp`, `auto-subs`, `davincibox`, `ffmpeg-encoder-plugin`
- **Video NLE, Benchmarks, Music & Color Grading:** `picasso-suite`, `agentic-vbench`, `yue-music-generation`, `comfyui-darkroom`, `openmontage`
- **Engineering, UI/UX & Productivity Packs:** `mattpocock-skills`, `taste-skill`, `anthropics-skills`, `ui-ux-pro-max-skill`, `stirling-pdf`, `sublime-markdown-editing`

## Common Commands

### List or search all repos and sub-skills

```bash
python3 scripts/hub.py list
python3 scripts/hub.py search <keyword>
# Or when installed on PATH:
motion-hub list
motion-hub search <keyword>
```

### Sync all 80 skills to your coding agent

```bash
python3 scripts/hub.py sync-links            # Antigravity (~/.agents/skills)
python3 scripts/hub.py sync-links --claude   # Claude Code (~/.claude/skills)
python3 scripts/hub.py sync-links --codex    # Codex CLI (~/.codex/skills)
python3 scripts/hub.py sync-links --cursor   # Cursor (~/.cursor/skills)
```

### Add a new GitHub repository into this same hub

```bash
python3 scripts/hub.py add <owner/repo> --category <category> --note "<when to use>"
```

This single command automatically:
1. Records the repo in `repos.json`
2. Clones it into `repos/<owner>__<repo>/`
3. Installs its Node.js (`npm`/`pnpm`/`yarn`/`bun`) and Python (`uv` isolated venv) dependencies
4. Generates/extracts its detailed `SKILL.md` + references into `skills/<skill-name>/`
5. Symlinks it into `~/.agents/skills/` (or your chosen `--target`)
