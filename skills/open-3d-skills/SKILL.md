---
name: open-3d-skills
description: "Use when working with Moh4696/open-3d-skills (3d-web) \u2014 Eight agent skills for 3D and animated websites: three.js scenes from code, scroll films, transparent video, cursor rigs, exploded views, AI motion assets, browser checks and 60 fps recording. Includes 9 skills such as alpha-cutout, cursor-rig, exploded-view, frame-capture, motion-assets, render-reel."
---

# Moh4696/open-3d-skills

## Overview

Eight agent skills for 3D and animated websites: three.js scenes from code, scroll films, transparent video, cursor rigs, exploded views, AI motion assets, browser checks and 60 fps recording.

- **GitHub:** `https://github.com/Moh4696/open-3d-skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/Moh4696__open-3d-skills`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/open-3d-skills`
- **Category:** `3d-web`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/Moh4696__open-3d-skills` (activate or run `/home/antigravity/motion-skills-hub/venvs/Moh4696__open-3d-skills/bin/python`)

### Installed Manifests & Tooling

- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/Moh4696__open-3d-skills`

## Included Sub-Skills (9 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/open-3d-skills/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/Moh4696__open-3d-skills`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `alpha-cutout` | `subskills/skills/alpha-cutout/skill.ref.md` | Turns an AI-generated (or filmed) clip of a character or product into a transparent, web-ready animation by shooting it on a flat chroma pla |
| `cursor-rig` | `subskills/skills/cursor-rig/skill.ref.md` | Makes a painted or illustrated character turn its head to follow the visitor's cursor, looking like one continuous painting that moves, with |
| `exploded-view` | `subskills/skills/exploded-view/skill.ref.md` | Builds interactive 3D explainers of how a machine or product works, in three.js, with a staged exploded view driven by a slider or scroll, x |
| `frame-capture` | `subskills/skills/frame-capture/skill.ref.md` | Records any web page (three.js, WebGL, canvas, GSAP, CSS animation, scroll-driven video) to a perfectly smooth 60 fps MP4 by running the pag |
| `motion-assets` | `subskills/skills/motion-assets/skill.ref.md` | Plans and generates the images and video clips an animated website needs with AI image and video models, without wasting money. Covers propo |
| `render-reel` | `subskills/skills/render-reel/skill.ref.md` | Makes short "3D motion in process" product reels in three.js, where one code-built or loaded model cuts through render looks (a coral light- |
| `scroll-film` | `subskills/skills/scroll-film/skill.ref.md` | Builds scroll-scrubbed film sections, where scrolling plays a pre-rendered camera move, a product turning, a liquid pour or a fly-through on |
| `site-check` | `subskills/skills/site-check/skill.ref.md` | Verifies a 3D or animated web page in real headless browsers before anyone else sees it. Shoots every view, light state and scroll position  |
| `threejs-scene` | `subskills/skills/threejs-scene/skill.ref.md` | Builds real-time 3D websites in three.js from code alone, with no model files. Covers buildings and landmarks, vehicles, machines, landscape |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/Moh4696__open-3d-skills/README.md`.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.webp" />
    <img src="assets/cover-light.webp" alt="Open 3D Skills, for coding agents. three.js worlds, scroll films, transparent video, cursor rigs, exploded views. One command." width="100%" />
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat" alt="MIT License" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/skills-9-e8642c?style=flat" alt="9 skills" />
  &nbsp;
  <img src="https://img.shields.io/badge/agents-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20Gemini%20%C2%B7%20OpenCode-24292f?style=flat" alt="Works with Claude Code, Codex, Cursor, Gemini CLI and OpenCode" />
  &nbsp;
  <a href="https://github.com/Moh4696/open-3d-skills/actions/workflows/check.yml"><img src="https://github.com/Moh4696/open-3d-skills/actions/workflows/check.yml/badge.svg" alt="Checks" /></a>
</p>

**Open 3D Skills** are nine agent skills for building 3D and animated websites: real-time three.js scenes built from code, scroll-scrubbed films, transparent video that plays in Safari, characters that follow the cursor, exploded views of machines, fast product reels that cut one model through render looks, and the AI image and video work behind them. They also teach the agent to check its work in real browsers and to record it as a smooth 60 fps video.

Every technique here was used to build a real site first, and every script was run on real footage before it went in.

<p align="center">
  <img src="examples/motor-take-apart.webp" alt="A code-built electric motor taking itself apart: the housing lifts, the end shields, fan and rotor slide out along the shaft, the casing turns to x-ray, then it all goes back together. Recorded frame by frame with frame-capture." width="100%" />
</p>

<table>
  <tr>
    <td width="50%"><img src="examples/pavilion-golden.webp" alt="A round classical pavilion on a lawn at golden hour, with long shadows and trees" /></td>
    <td width="50%"><img src="examples/pavilion-night.webp" alt="The same pavilion at night under stars, lit from within by a lantern, with lamp posts glowing along the path" /></td>
  </tr>
  <tr>
    <td width="50%"><img src="examples/motor-exploded.webp" alt="The motor fully exploded, each part labelled at the side of the screen with leader lines" /></td>
    <td width="50%"><img src="examples/motor-section.webp" alt="The motor assembled with its casing cut away, showing copper windings and the rotor inside" /></td>
  </tr>
</table>

<p align="center">
  <img src="examples/motor-reel.webp" alt="The same motor as a 4.6 second product reel: a coral light box, a push-in, a mono studio with a mirror floor where the paint swaps from blue to black, red, white, orange and graphite behind a scan line while glass slabs with section drawings slide in, then a wireframe that draws itself on, breaks into dust, re-forms and turns solid as the coral box builds behind it. Recorded with frame-capture." width="384" />
</p>

<sub>The pavilion is the starter scene in <code>threejs-scene</code>; the motor is the demo in <code>exploded-view</code>, and again in <code>render-reel</code>. All of it is built from code: no model files, no textures to download.</sub>

## Install

```bash
npx skills add Moh4696/open-3d-skills
```

That installs with the [`npx skills`](https://github.com/vercel-labs/skills) CLI, the open installer for age
