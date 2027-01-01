---
name: davinci-resolve-mcp-free
description: "Use when working with emircbngl/davinci-resolve-mcp-free (davinci-resolve) \u2014 MCP server built for DaVinci Resolve Free edition via FCPXML export, Lua console snippets, and UI automation. Includes 10 skills such as resolve-animation, resolve-batch-markers, resolve-color-grade, resolve-live-control, resolve-music-video, resolve-one-prompt-edit."
---

# emircbngl/davinci-resolve-mcp-free

## Overview

MCP server built for DaVinci Resolve Free edition via FCPXML export, Lua console snippets, and UI automation.

- **GitHub:** `https://github.com/emircbngl/davinci-resolve-mcp-free`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/emircbngl__davinci-resolve-mcp-free`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/davinci-resolve-mcp-free`
- **Category:** `davinci-resolve`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/emircbngl__davinci-resolve-mcp-free` (activate or run `/home/antigravity/motion-skills-hub/venvs/emircbngl__davinci-resolve-mcp-free/bin/python`)

### Installed Manifests & Tooling

- Python (`pyproject.toml`): installed into venv `/home/antigravity/motion-skills-hub/venvs/emircbngl__davinci-resolve-mcp-free`

### Platform & Environment Notes

- DaVinci Resolve / Premiere MCP or subtitle bridge installed; live timeline commands connect to a running DaVinci Resolve instance.

## Included Sub-Skills (10 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/davinci-resolve-mcp-free/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/emircbngl__davinci-resolve-mcp-free`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `resolve-animation` | `subskills/resolve_pilot/skills/resolve-animation/skill.ref.md` | Add motion to an edit — Resolve's own title templates with your text, titles that fade, rise, pop or type on, a slow zoom or pan across a cl |
| `resolve-batch-markers` | `subskills/resolve_pilot/skills/resolve-batch-markers/skill.ref.md` | Place markers on a Resolve timeline in bulk — from beats, scene cuts, transcript keywords or a user list — with add_markers, which runs live |
| `resolve-color-grade` | `subskills/resolve_pilot/skills/resolve-color-grade/skill.ref.md` | Apply a consistent color grade across a Resolve timeline — LUT-based, saved-grade (.drx) based, or matched to a reference image. Uses apply_ |
| `resolve-live-control` | `subskills/resolve_pilot/skills/resolve-live-control/skill.ref.md` | Control a running DaVinci Resolve directly — Free edition included — through the resolve-pilot Lua bridge. Covers starting the bridge, the r |
| `resolve-music-video` | `subskills/resolve_pilot/skills/resolve-music-video/skill.ref.md` | Cut a music video to the beat — detect beats in the song, pick shots from a footage pool, build a plan whose cuts land on beats with the son |
| `resolve-one-prompt-edit` | `subskills/resolve_pilot/skills/resolve-one-prompt-edit/skill.ref.md` | Turn a folder of talking footage (a vlog, a trip, a day of clips) into one cut from a single request — intake, clean each clip, assemble in  |
| `resolve-phone-hdr` | `subskills/resolve_pilot/skills/resolve-phone-hdr/skill.ref.md` | Make phone HDR footage (iPhone HLG clips) look right in Resolve and in the preview — recognise it, convert it with the built-in hlg-to-rec70 |
| `resolve-rough-cut` | `subskills/resolve_pilot/skills/resolve-rough-cut/skill.ref.md` | Build a rough cut from raw footage — transcribe, pick the best segments or scenes, refine a stored plan, export FCPXML and (when live) impor |
| `resolve-subtitle` | `subskills/resolve_pilot/skills/resolve-subtitle/skill.ref.md` | Generate subtitles for a video — transcribe locally with Whisper, write a properly wrapped SRT (optionally translated), and get it onto a Re |
| `resolve-youtube-finish` | `subskills/resolve_pilot/skills/resolve-youtube-finish/skill.ref.md` | Finish an edited video for YouTube — even the sound and duck the music, write the chapter list for the description, pick thumbnail frames, r |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/emircbngl__davinci-resolve-mcp-free/README.md`.

# DaVinci Resolve MCP — Works in DaVinci Resolve Free

<!-- mcp-name: io.github.emircbngl/davinci-resolve-mcp-free -->

**AI-agent video editing over MCP that runs in [DaVinci Resolve Free](https://www.blackmagicdesign.com/products/davinciresolve) — the no-cost edition that Blackmagic ships at $0.** Works with Claude, Codex, Gemini CLI, Antigravity, Cursor, VS Code, Windsurf, Grok CLI, and any stdio MCP client — no Studio license required, no API key required.

> ℹ️ **What "free" means here:** DaVinci Resolve ships in two editions — **Free** (no cost) and **Studio** (~$295 one-time license). Studio exposes a Python scripting API for automation; Free does not — and since **Resolve 21.1, Python scripting (and Resolve's own MCP server) are Studio-only**, so MCP servers that drive Free through Python stop working there. This project gets agent-driven editing working in **Resolve Free too**, through a Lua bridge that runs inside Resolve (verified on 20.3 Free; reported working from the Console on 21.1.1 Free). **On 21.1.2+ Free the bridge cannot start**: its Console Lua has no file access any more (measured on 21.2.0 Free). There, on macOS, the server uses Resolve's own Console window instead: it types each tool's Lua at the prompt and reads the printed answer (the `console` channel, measured on 21.2.0 Free; needs Accessibility permission; Resolve stays in the background while tools run, and comes to the front only when its Console cannot be reached otherwise). Plus FCPXML and UI automation:

| Channel | What it does | Free | Studio |
|---|---|:---:|:---:|
| **Live Lua bridge** | Your agent reads and changes the open project directly: import media, build and change timelines clip by clip, import timelines, add markers, color clips, apply LUTs, queue renders, run any Lua | ✅ | ✅ |
| **FCPXML export** | Build a rough cut outside Resolve, import via `File > Import > Timeline` (or automatically through the bridge) | ✅ | ✅ |
| **Lua snippets** | Ready-to-paste Console snippets when nothing live is connected | ✅ | ✅ |
| **UI automation** (macOS) | Page switching, menu items, Magic Mask & other AI tools via the Accessibility API; screenshots of the Resolve window | ✅ | ✅ |
| **Python scripting API** | Direct DaVinciResolveScript control | ❌ | ✅ |

Every Resolve action picks the best channel by itself — Studio API, then the live bridge, then paste-able Lua — and tells the agent which one it used.

If you only have the free Blackmagic download — this is for you.

## Installation

From PyPI, into a virtual environment of its own:

```bash
python3 -m venv ~/resolve-pilot     # Windows: py -m venv %USERPROFILE%\resolve-pilot, then its Scripts\pip
~/resolve-pilot/bin/pip install "davinci-resolve-mcp-free[transcribe,ui]"   # Apple Silicon
# ~/resolve-pilot/bin/pip install "davinci-resolve-mcp-free[transcribe-cpu]"   # Windows / Linux / Intel Mac (faster-whisper)
```

Or from source, to change the code:

```bash
git clone https://github.com/emircbngl/davinci-resolve-mcp-free.git
cd davinci-resolve-mcp-free
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[transcribe,ui]"  # Apple Silicon
# pip install -e ".[transcribe-cpu]"   # Windows / Linux / Intel Mac (faster-whisper)
```

Requirements that should already be on the machine:
- Python 3.11+
- `ffmpeg` + `ffprobe` (`brew install ffmpeg` · `winget install ffmpeg` · `apt install ffmpeg`)
- DaVinci Resolve (Free or Studio). The download from blackmag
