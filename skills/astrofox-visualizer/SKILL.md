---
name: astrofox-visualizer
description: "Use when working with astrofox-io/astrofox — building audio-reactive motion graphics, spectrum/bar visualizers, .afx projects, or driving the Astrofox desktop app via its Streamable HTTP MCP server."
---

# astrofox-io/astrofox

## Overview

Open-source Next.js + Electron motion-graphics studio that converts audio into reactive visual compositions (spectrums, waveforms, text, images, shaders/effects) saved as `.afx` project files, with browser `MediaRecorder` export on web and offline frame rendering via FFmpeg to MP4 on desktop, plus a built-in Streamable HTTP MCP server (`docs/mcp.md`).

- **GitHub:** `https://github.com/astrofox-io/astrofox`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/astrofox-io__astrofox`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/astrofox-visualizer`

## Commands

Run from `/home/antigravity/motion-skills-hub/repos/astrofox-io__astrofox`:

```bash
pnpm dev           # Next.js web editor (no MCP server in web build)
pnpm build         # Production Next.js web build
pnpm dev:desktop   # Desktop Electron + Next.js shell (supports MCP)
pnpm package:linux # Package Electron Linux desktop app
```

## Astrofox MCP Automation (`docs/mcp.md`)

When the desktop app has **Settings → MCP server** enabled (default loopback `http://127.0.0.1:43120/mcp` with Bearer token from `mcp.json`, or `ASTROFOX_MCP=1` on first launch):

### Available MCP Tools
- **Project Lifecycle:** `get_project`, `new_project`, `open_project`, `save_project`
- **Element Discovery & Canvas:** `list_element_types`, `describe_element_type`, `configure_canvas`
- **Scene Graph:** `create_scene`, `add_element`, `update_element`, `remove_element`, `reorder_element`
- **Audio Reactors:** `create_reactor`, `update_reactor`, `remove_reactor`, `bind_reactor`
- **Media, Timeline & Keyframes:** `load_media`, `playback`, `get_timeline`, `set_timeline`, `set_clips`, `clear_clips`, `set_keyframes`, `clear_keyframes`
- **Render & Export:** `get_preview` (live or exact `time` PNG), `start_export`, `get_export_status`, `cancel_export`

### Typical MCP Sequence
1. `load_media` (`kind: "audio"`, absolute local path <= 256 MiB)
2. `create_scene` -> `list_element_types` -> `describe_element_type` -> `add_element` (e.g. `TextDisplay`, `BloomEffect`, audio bars/spectrum)
3. `create_reactor` + `bind_reactor` (reactor overrides keyframes on bound property; clip fades apply last)
4. `set_clips` / `set_keyframes` (`linear`, `hold`, `ease-in`, `ease-out`, `ease-in-out`)
5. `get_preview` (`time: 8.5`) -> `start_export` (pass `overwrite: true` if replacing an existing file).
