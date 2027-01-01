---
name: davinci-resolve-mcp
description: "Use when working with samuelgursky/davinci-resolve-mcp (davinci-resolve) \u2014 MCP server integration for DaVinci Resolve Studio scripting API. Includes 41 skills such as house-style, release-check, resolve-audio, resolve-color, resolve-conform, resolve-delivery."
---

# samuelgursky/davinci-resolve-mcp

## Overview

MCP server integration for DaVinci Resolve Studio scripting API.

- **GitHub:** `https://github.com/samuelgursky/davinci-resolve-mcp`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/samuelgursky__davinci-resolve-mcp`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/davinci-resolve-mcp`
- **Category:** `davinci-resolve`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/samuelgursky__davinci-resolve-mcp` (activate or run `/home/antigravity/motion-skills-hub/venvs/samuelgursky__davinci-resolve-mcp/bin/python`)

### Installed Manifests & Tooling

- Node (`package.json`): package `davinci-resolve-mcp`, scripts: `smoke, pack:check`
- Node (`resolve-advanced/package.json`): package `davinci-resolve-advanced-mcp`, scripts: `test, test:libs, test:server`
- Node (`resolve-advanced/vendor/drt-format/package.json`): package `drt-format`, scripts: `test`
- Node (`resolve-advanced/vendor/conform-qc/package.json`): package `conform-qc`, scripts: `test`
- Node (`resolve-advanced/vendor/drp-format/package.json`): package `drp-format`, scripts: `test`
- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/samuelgursky__davinci-resolve-mcp`

### MCP Server Configuration

- `plugins/davinci-resolve-mcp/.mcp.json`:
```json
{
  "mcpServers": {
    "davinci-resolve": {
      "command": "npx",
      "args": ["-y", "davinci-resolve-mcp@11.19.1", "server"]
    },
    "davinci-resolve-advanced": {
      "command": "npx",
      "args": [
        "-y",
        "--package",
        "davinci-resolve-mcp@11.19.1",
        "davinci-resolve-advanced-mcp"
      ]
    }
  }
}
```

### Platform & Environment Notes

- DaVinci Resolve / Premiere MCP or subtitle bridge installed; live timeline commands connect to a running DaVinci Resolve instance.

## Included Sub-Skills (41 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/davinci-resolve-mcp/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/samuelgursky__davinci-resolve-mcp`).

Full searchable table of all 41 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `house-style` | `subskills/.agents/skills/house-style/skill.ref.md` | The editorial and finishing preferences this project's work is judged against — cut rhythm, shot selection, delivery conventions, and the co |
| `release-check` | `subskills/.agents/skills/release-check/skill.ref.md` | Walk through a version bump and release for the DaVinci Resolve MCP server — version selection, every file that needs updating, required val |
| `resolve-audio` | `subskills/.agents/skills/resolve-audio/skill.ref.md` | Audio and Fairlight work in the DaVinci Resolve MCP. Apply when setting audio properties, syncing audio, isolating voice, generating subtitl |
| `resolve-color` | `subskills/.agents/skills/resolve-color/skill.ref.md` | Color grading and look work in the DaVinci Resolve MCP. Apply when grading, correcting, matching shots, developing looks, or applying/modify |
| `resolve-conform` | `subskills/.agents/skills/resolve-conform/skill.ref.md` | Conforming, relinking, and finishing prep in the DaVinci Resolve MCP. Apply when importing/relinking editorial, checking a conform against a |
| `resolve-delivery` | `subskills/.agents/skills/resolve-delivery/skill.ref.md` | Delivery, rendering, and deliverable QC in the DaVinci Resolve MCP. Apply when preparing render jobs, validating render settings, QCing a fi |
| `resolve-edit` | `subskills/.agents/skills/resolve-edit/skill.ref.md` | Editing, cutting, trimming, pacing, and timeline restructuring in the DaVinci Resolve MCP. Apply when duplicating/moving clips, copying rang |
| `resolve-fusion` | `subskills/.agents/skills/resolve-fusion/skill.ref.md` | Fusion composition work in the DaVinci Resolve MCP. Apply when building or editing Fusion comps — titles, motion graphics, VFX, merges, mask |
| `resolve-mcp` | `subskills/.agents/skills/resolve-mcp/skill.ref.md` | Orientation and index for DaVinci Resolve MCP work — grading, editing, conforming, delivery, media analysis, and .drp/.drt/.drx file work, l |
| `resolve-media-analysis` | `subskills/.agents/skills/resolve-media-analysis/skill.ref.md` | Media intelligence layer for the DaVinci Resolve MCP. Uses FFprobe, FFmpeg, and optionally Whisper to READ and ANALYZE source media — never  |
| `resolve-media-pool` | `subskills/.agents/skills/resolve-media-pool/skill.ref.md` | Media pool ingest and organization in the DaVinci Resolve MCP. Apply when importing media, building multicam timelines, organizing/relinking |
| `resolve-rough-cut` | `subskills/.agents/skills/resolve-rough-cut/skill.ref.md` | Assembling a short-form social rough cut from raw behind-the-scenes or vlog footage in the DaVinci Resolve MCP. Apply when asked for a rough |
| `resolve-session` | `subskills/.agents/skills/resolve-session/skill.ref.md` | Start a Resolve working session — connect, confirm the bridge and edition, open the project, and report timeline and media-pool state before |
| `resolve-tighten-recording` | `subskills/.agents/skills/resolve-tighten-recording/skill.ref.md` | Tightening one long single-take recording — talking-head, screencast, tutorial, podcast video — by removing dead air in the DaVinci Resolve  |
| `house-style` | `subskills/.claude/skills/house-style/skill.ref.md` | The editorial and finishing preferences this project's work is judged against — cut rhythm, shot selection, delivery conventions, and the co |
| `release-check` | `subskills/.claude/skills/release-check/skill.ref.md` | Walk through a version bump and release for the DaVinci Resolve MCP server — version selection, every file that needs updating, required val |
| `resolve-audio` | `subskills/.claude/skills/resolve-audio/skill.ref.md` | Audio and Fairlight work in the DaVinci Resolve MCP. Apply when setting audio properties, syncing audio, isolating voice, generating subtitl |
| `resolve-color` | `subskills/.claude/skills/resolve-color/skill.ref.md` | Color grading and look work in the DaVinci Resolve MCP. Apply when grading, correcting, matching shots, developing looks, or applying/modify |
| `resolve-conform` | `subskills/.claude/skills/resolve-conform/skill.ref.md` | Conforming, relinking, and finishing prep in the DaVinci Resolve MCP. Apply when importing/relinking editorial, checking a conform against a |
| `resolve-delivery` | `subskills/.claude/skills/resolve-delivery/skill.ref.md` | Delivery, rendering, and deliverable QC in the DaVinci Resolve MCP. Apply when preparing render jobs, validating render settings, QCing a fi |
| `resolve-edit` | `subskills/.claude/skills/resolve-edit/skill.ref.md` | Editing, cutting, trimming, pacing, and timeline restructuring in the DaVinci Resolve MCP. Apply when duplicating/moving clips, copying rang |
| `resolve-fusion` | `subskills/.claude/skills/resolve-fusion/skill.ref.md` | Fusion composition work in the DaVinci Resolve MCP. Apply when building or editing Fusion comps — titles, motion graphics, VFX, merges, mask |
| `resolve-mcp` | `subskills/.claude/skills/resolve-mcp/skill.ref.md` | Orientation and index for DaVinci Resolve MCP work — grading, editing, conforming, delivery, media analysis, and .drp/.drt/.drx file work, l |
| `resolve-media-analysis` | `subskills/.claude/skills/resolve-media-analysis/skill.ref.md` | Media intelligence layer for the DaVinci Resolve MCP. Uses FFprobe, FFmpeg, and optionally Whisper to READ and ANALYZE source media — never  |
| `resolve-media-pool` | `subskills/.claude/skills/resolve-media-pool/skill.ref.md` | Media pool ingest and organization in the DaVinci Resolve MCP. Apply when importing media, building multicam timelines, organizing/relinking |
| `resolve-rough-cut` | `subskills/.claude/skills/resolve-rough-cut/skill.ref.md` | Assembling a short-form social rough cut from raw behind-the-scenes or vlog footage in the DaVinci Resolve MCP. Apply when asked for a rough |
| `resolve-session` | `subskills/.claude/skills/resolve-session/skill.ref.md` | Start a Resolve working session — connect, confirm the bridge and edition, open the project, and report timeline and media-pool state before |
| `resolve-tighten-recording` | `subskills/.claude/skills/resolve-tighten-recording/skill.ref.md` | Tightening one long single-take recording — talking-head, screencast, tutorial, podcast video — by removing dead air in the DaVinci Resolve  |
| `docs` | `subskills/docs/skill.ref.md` |  |
| `resolve-audio` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-audio/skill.ref.md` | Audio and Fairlight work in the DaVinci Resolve MCP. Apply when setting audio properties, syncing audio, isolating voice, generating subtitl |
| `resolve-color` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-color/skill.ref.md` | Color grading and look work in the DaVinci Resolve MCP. Apply when grading, correcting, matching shots, developing looks, or applying/modify |
| `resolve-conform` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-conform/skill.ref.md` | Conforming, relinking, and finishing prep in the DaVinci Resolve MCP. Apply when importing/relinking editorial, checking a conform against a |
| `resolve-delivery` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-delivery/skill.ref.md` | Delivery, rendering, and deliverable QC in the DaVinci Resolve MCP. Apply when preparing render jobs, validating render settings, QCing a fi |
| `resolve-edit` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-edit/skill.ref.md` | Editing, cutting, trimming, pacing, and timeline restructuring in the DaVinci Resolve MCP. Apply when duplicating/moving clips, copying rang |
| `resolve-fusion` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-fusion/skill.ref.md` | Fusion composition work in the DaVinci Resolve MCP. Apply when building or editing Fusion comps — titles, motion graphics, VFX, merges, mask |
| `resolve-mcp` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-mcp/skill.ref.md` | Orientation and index for DaVinci Resolve MCP work — grading, editing, conforming, delivery, media analysis, and .drp/.drt/.drx file work, l |
| `resolve-media-analysis` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-media-analysis/skill.ref.md` | Media intelligence layer for the DaVinci Resolve MCP. Uses FFprobe, FFmpeg, and optionally Whisper to READ and ANALYZE source media — never  |
| `resolve-media-pool` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-media-pool/skill.ref.md` | Media pool ingest and organization in the DaVinci Resolve MCP. Apply when importing media, building multicam timelines, organizing/relinking |
| `resolve-rough-cut` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-rough-cut/skill.ref.md` | Assembling a short-form social rough cut from raw behind-the-scenes or vlog footage in the DaVinci Resolve MCP. Apply when asked for a rough |
| `resolve-session` | `subskills/plugins/davinci-resolve-mcp/skills/resolve-session/skill.ref.md` | Start a Resolve working session — connect, confirm the bridge and edition, open the project, and report timeline and media-pool state before |

*...and 1 more sub-skills listed in `references/ALL_SUBSKILLS.md`.*

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/samuelgursky__davinci-resolve-mcp/README.md`.

# DaVinci Resolve MCP Server

English | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md)

[![Version](https://img.shields.io/badge/version-11.19.1-blue.svg)](https://github.com/samuelgursky/davinci-resolve-mcp/releases)
[![npm](https://img.shields.io/npm/v/davinci-resolve-mcp.svg?label=npm&color=CB3837)](https://www.npmjs.com/package/davinci-resolve-mcp)
[![API Coverage](https://img.shields.io/badge/API%20Coverage-100%25-brightgreen.svg)](docs/reference/api-coverage.md)
[![Tools](https://img.shields.io/badge/MCP%20Tools-37%20(390%20full)-blue.svg)](#server-modes)
[![Advanced](https://img.shields.io/badge/Advanced%20(offline)-18%20tools-blueviolet.svg)](#server-modes)
[![Tested](https://img.shields.io/badge/Live%20Tested-96.7%25-green.svg)](docs/reference/api-coverage.md#test-results)
[![DaVinci Resolve](https://img.shields.io/badge/DaVinci%20Resolve-18.5+-darkred.svg)](https://www.blackmagicdesign.com/products/davinciresolve)
[![Python](https://img.shields.io/badge/python-3.10+-green.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](https://opensource.org/licenses/MIT)

A Model Context Protocol (MCP) server that lets AI assistants control DaVinci Resolve Studio through the official Scripting API. It provides full API coverage plus guarded workflow helpers for editing, media pool organization, render setup, review markers, grading, Fusion, Fairlight, project lifecycle tasks, extension authoring, and source-safe media analysis.

[![Local control panel](https://raw.githubusercontent.com/samuelgursky/davinci-resolve-mcp/main/docs/images/control-panel/01-overview.png)](docs/guides/control-panel.md)

A local browser control panel ships with the server for inspecting Resolve state, running source-safe analysis, drilling into analyzed clips and shots, and editing analysis output inline. See the [Control Panel Guide](docs/guides/control-panel.md) for the full tour.

## Quick Start

```bash
npx davinci-resolve-mcp setup
```

Before connecting, open DaVinci Resolve Studio and set **Preferences > General > External scripting using** to **Local**. (On the **free edition** that preference does not help — see [Free edition](#free-edition-in-app-bridge) below.) The npm launcher installs a managed copy under your user application-data directory, then runs the universal Python installer. The installer creates a virtual environment, detects Resolve paths, and can configure Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Zed, Continue, Cline, Roo Code, OpenCode, Codex CLI, and JetBrains IDEs.

For source installs:

```bash
git clone https://github.com/samuelgursky/davinci-resolve-mcp.git
cd davinci-resolve-mcp
python install.py
```

For platform paths, client-specific config, and manual setup, see [Installation and Configuration](docs/install.md).

The installer and server check the latest GitHub release for MCP updates. Checks are best-effort and throttled; the server never blocks MCP startup for a prompt. The installer can prompt, snooze, ignore a release, disable checks, or apply an opt-in safe auto-update for clean git checkouts.

## Agent skills marketplace

Primary entry: [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json)
for Codex; Claude Code reads [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)
([Claude Code marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference)).
Both install the user-facing domain skills under
`
