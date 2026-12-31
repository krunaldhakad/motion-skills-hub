---
name: open-mograph
description: "Use when working with Chrixtia/open-mograph (motion-graphics) \u2014 An open-source motion graphics skill for crafting fluid, production-ready animations. Includes 20 skills such as animate, brief, canvas, chart, composite, crew."
---

# Chrixtia/open-mograph

## Overview

An open-source motion graphics skill for crafting fluid, production-ready animations.

- **GitHub:** `https://github.com/Chrixtia/open-mograph`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/Chrixtia__open-mograph`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/open-mograph`
- **Category:** `motion-graphics`
- **Install Status:** `installed`

### Installed Manifests & Tooling

- Node (`package.json`): package `open-mograph-monorepo`, scripts: `build, sync, sync:check, validate:manifest, eval:brief, verify:ae, test:references, test`
- Node (`showcase/package.json`): package `open-mograph-showcase`, scripts: `studio, typecheck, test, beat, render, premux, mux, qa, studies, flagship:stills, flagship:audio, flagship:draft, flagship:final, flagship:qa`
- Node (`packages/mcp/package.json`): package `@open-mograph/mcp`, scripts: `build`
- Node (`packages/html-runtime/package.json`): package `@open-mograph/html-runtime`, scripts: `build`
- Node (`packages/cli/package.json`): package `@open-mograph/cli`, scripts: `build`
- Node (`packages/engine/package.json`): package `@open-mograph/engine`, scripts: `build`

### MCP Server Configuration

- `.mcp.json`:
```json
{
  "mcpServers": {}
}
```

## Included Sub-Skills (20 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/open-mograph/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/Chrixtia__open-mograph`).

Full searchable table of all 20 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `animate` | `subskills/skills/animate/skill.ref.md` | Author a Remotion or Three.js motion track from approved stills. |
| `brief` | `subskills/skills/brief/skill.ref.md` | Turn a new motion request into a production brief with explicit constraints. |
| `canvas` | `subskills/skills/canvas/skill.ref.md` | Implement a Single-HTML Canvas animation from an approved board. |
| `chart` | `subskills/skills/chart/skill.ref.md` | Design an accurate animated comparison from supplied data. |
| `composite` | `subskills/skills/composite/skill.ref.md` | Integrate a foreground element into a supplied plate. |
| `crew` | `subskills/skills/crew/skill.ref.md` | Assign production responsibilities for the scenes in a storyboard. |
| `draft` | `subskills/skills/draft/skill.ref.md` | Produce a review copy at the approved frame rate. |
| `edit` | `subskills/skills/edit/skill.ref.md` | Apply a targeted change to a copy of an existing After Effects project. |
| `export` | `subskills/skills/export/skill.ref.md` | Create a new editable After Effects project from explicit layer data. |
| `inspect` | `subskills/skills/inspect/skill.ref.md` | Inspect an existing After Effects file without writing to it. |
| `launch` | `subskills/skills/launch/skill.ref.md` | Ground a software launch demonstration in observable product behavior. |
| `preset` | `subskills/skills/preset/skill.ref.md` | Apply a verified animation preset to a specific AE layer. |
| `reference` | `subskills/skills/reference/skill.ref.md` | Find and document visual references for a motion brief. |
| `render` | `subskills/skills/render/skill.ref.md` | Render the approved video master once at its locked settings. |
| `review` | `subskills/skills/review/skill.ref.md` | Review a complete motion draft for the second approval gate. |
| `sound` | `subskills/skills/sound/skill.ref.md` | Prepare a synchronized sound effects track for an approved picture. |
| `stills` | `subskills/skills/stills/skill.ref.md` | Prepare the still frames needed for the first approval gate. |
| `storyboard` | `subskills/skills/storyboard/skill.ref.md` | Write a timed storyboard from an approved brief and documented references. |
| `verify` | `subskills/skills/verify/skill.ref.md` | Verify a delivered artifact against its approved requirements. |
| `vertical` | `subskills/skills/vertical/skill.ref.md` | Plan the safe framing of a vertical video. |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/Chrixtia__open-mograph/README.md`.

<h1 align="center">
  <img src="./assets/open-mograph-banner.svg" alt="Open Mograph" width="100%" />
</h1>

<!-- Add future index badges inside this centered paragraph so they wrap together. -->
<p align="center">
  <a href="https://www.tensorblock.co/mcp/servers/github-chrixtia-open-mograph-52a45b8e"><img src="https://mcp-index.tensorblock.co/v1/servers/github-chrixtia-open-mograph-52a45b8e/badge.svg" alt="Indexed on TensorBlock MCP Index" /></a>
  <a href="https://github.com/Sagargupta16/awesome-mcp-servers"><img src="https://sagargupta.online/awesome-mcp-servers/badge.svg" alt="Listed in Awesome MCP Servers" /></a>
  <a href="https://github.com/michielhdoteth/awesome-ai-agent-tools"><img src="https://img.shields.io/badge/Listed_in-Awesome_AI_Agent_Tools-blue" alt="Listed in Awesome AI Agent Tools" /></a>
</p>

<p align="center">
  <strong>From brief to editable motion graphics</strong><br />
  20 linked skills for After Effects, Remotion, Three.js and HTML Canvas.
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick&nbsp;start</strong></a> ·
  <a href="#skills">Skills</a> ·
  <a href="#releases">Releases</a> ·
  <a href="#showcase">Showcase</a> ·
  <a href="#research">Research</a> ·
  <a href="#after-effects">After&nbsp;Effects</a> ·
  <a href="./ROADMAP.md">Roadmap</a> ·
  <a href="#local-development">Development</a>
</p>

## Quick start

Open Mograph gives each production task its own skill. Start with [brief](./skills/brief/SKILL.md) for a new video or [inspect](./skills/inspect/SKILL.md) for an existing After Effects file. Your agent follows the links between skills in the same conversation.

Install all 20 skills together in Codex, Claude Code, Cursor or another compatible agent. The folders share tools and references, so keep them side by side.

```sh
npx skills add Chrixtia/open-mograph --skill '*'
```

Working from a local checkout? Run `npx skills add . --skill '*'` from the repository root. For a version tied to a specific commit, use the [release ZIP](#releases).

**Try a new video**

> Use brief to plan a silent 12-second Reel of our CLI turning photos into a contact sheet. Keep one photo in view as the grid forms. End on “Ready to review”.

At 60 fps the Reel runs for 720 frames. Approve the storyboard and stills, then watch the half-size draft at full speed before the final render.

**Try an existing project**

> Use inspect on the attached AEP. Find the Headline layer, report its current text and tell me whether it can be edited. Leave the project unchanged.

An inspection ends with the report. If you request a change, the agent passes the observed values to [edit](./skills/edit/SKILL.md) and checks the new copy with [verify](./skills/verify/SKILL.md).

[Browse all skills](#skills) · [Build a project locally](#local-development) · [Connect an MCP client](#mcp-server) · [Choose a style](#style-blueprints)

<details>
<summary><strong>Try the brief offline with Node.js 22+</strong></summary>

From the repository root, try the same brief without installing dependencies. The first script proposes settings. The second finds up to three cited examples of cursor and progress animations.

```sh
tools=skills/reference/scripts
node "$tools/brief.mjs" <<'BRIEF'
Make a silent 12-second Reel
of our CLI turning photos into
a contact sheet. Keep one photo
in view as the grid forms.
End on “Ready to review”.
BRIEF
node "$tools/lookup.mjs" \
  06,07 cursor progress
```

Read [how the brief is interpreted](./skills/reference/r
