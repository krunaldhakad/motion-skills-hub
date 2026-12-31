---
name: openmontage
description: "Use when working with OpenMontageInc/OpenMontage (video-production) \u2014 Open-source video production system turning plain-language prompts into complete videos (scripting, animation, voiceovers, editing, rendering). Includes 141 skills such as 3d-asset-generation, acestep, agents, ai-video-gen, atlas-cloud, avatar-video."
---

# OpenMontageInc/OpenMontage

## Overview

Open-source video production system turning plain-language prompts into complete videos (scripting, animation, voiceovers, editing, rendering).

- **GitHub:** `https://github.com/OpenMontageInc/OpenMontage`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/OpenMontageInc__OpenMontage`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/openmontage`
- **Category:** `video-production`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/OpenMontageInc__OpenMontage` (activate or run `/home/antigravity/motion-skills-hub/venvs/OpenMontageInc__OpenMontage/bin/python`)

### Installed Manifests & Tooling

- Node (`remotion-composer/package.json`): package `openmontage-remotion-composer`, scripts: `start, build, upgrade`
- Python (`setup.py`): installed into venv `/home/antigravity/motion-skills-hub/venvs/OpenMontageInc__OpenMontage`
- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/OpenMontageInc__OpenMontage`

## Included Sub-Skills (141 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/openmontage/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/OpenMontageInc__OpenMontage`).

Full searchable table of all 141 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `3d-asset-generation` | `subskills/.agents/skills/3d-asset-generation/skill.ref.md` | Generate, reconstruct, inspect, and route production 3D assets for OpenMontage worlds using Atlas Cloud, fal.ai, Meshy, licensed catalogs, a |
| `acestep` | `subskills/.agents/skills/acestep/skill.ref.md` | AI music generation with ACE-Step 1.5 — background music, vocal tracks, covers, stem extraction for video production. Use when generating mu |
| `agents` | `subskills/.agents/skills/agents/skill.ref.md` | Build voice AI agents with ElevenLabs. Use when creating voice assistants, customer service bots, interactive voice characters, or any real- |
| `ai-video-gen` | `subskills/.agents/skills/ai-video-gen/skill.ref.md` | Generate AI videos from text prompts using multiple provider gateways. Use when: (1) Generating videos from text descriptions, (2) Creating  |
| `atlas-cloud` | `subskills/.agents/skills/atlas-cloud/skill.ref.md` | Generate or edit images and videos through the Atlas Cloud gateway. Use for Atlas-hosted Seedance 2.5/2.0, Gemini Omni Flash, MiniMax H3, Se |
| `avatar-video` | `subskills/.agents/skills/avatar-video/skill.ref.md` | Create AI avatar videos with precise control over avatars, voices, scripts, scenes, and backgrounds using HeyGen's v2 API. Use when: (1) Cho |
| `azure-speech-to-text` | `subskills/.agents/skills/azure-speech-to-text/skill.ref.md` | Transcribe audio to text using Azure AI Speech (Fast Transcription REST API). Use when converting audio/video to text, generating subtitles, |
| `azure-text-to-speech` | `subskills/.agents/skills/azure-text-to-speech/skill.ref.md` | Generate neural narration audio using Azure AI Speech (REST text-to-speech). Use when synthesizing voiceovers or narration in OpenMontage. O |
| `beautiful-mermaid` | `subskills/.agents/skills/beautiful-mermaid/skill.ref.md` | Render Mermaid diagrams as SVG and PNG using the Beautiful Mermaid library. Use when the user asks to render a Mermaid diagram. |
| `bfl-api` | `subskills/.agents/skills/bfl-api/skill.ref.md` | BFL FLUX API integration guide covering endpoints, async polling patterns, rate limiting, error handling, webhooks, and regional endpoints w |
| `canvas-procedural-animation` | `subskills/.agents/skills/canvas-procedural-animation/skill.ref.md` | Use p5.js/canvas for local procedural character effects: particles, weather, squash/stretch, walk cycles, and environmental motion. |
| `character-animation-qa` | `subskills/.agents/skills/character-animation-qa/skill.ref.md` | Review local character animation with schema checks, Playwright browser previews, frame sampling, and FFmpeg/ffprobe final output checks. |
| `character-rigging` | `subskills/.agents/skills/character-rigging/skill.ref.md` | Build data-driven 2D character rigs for local animation: parts, pivots, layers, constraints, views, and reusable rig packages. |
| `comfyui` | `subskills/.agents/skills/comfyui/skill.ref.md` | Use when working with ComfyUI workflows in OpenMontage, including comfyui_image/comfyui_video/comfyui_music, custom workflow_json/workflow_p |
| `create-video` | `subskills/.agents/skills/create-video/skill.ref.md` | Create videos from a text prompt using HeyGen's Video Agent. Use when: (1) Creating a video from a description or idea, (2) Generating expla |
| `d3-viz` | `subskills/.agents/skills/d3-viz/skill.ref.md` | Creating interactive data visualisations using d3.js. This skill should be used when creating custom charts, graphs, network diagrams, geogr |
| `dashscope` | `subskills/.agents/skills/dashscope/skill.ref.md` | DashScope (Alibaba Cloud Bailian / 阿里云百炼) integration — image generation (qwen-image-2.0-pro), text-to-speech (qwen3-tts-flash), and ASR wit |
| `doubao-tts` | `subskills/.agents/skills/doubao-tts/skill.ref.md` | Generate Mandarin and multilingual narration with Volcengine Doubao Speech 2.0. Use when creating Chinese voiceovers, when the user prefers  |
| `elevenlabs` | `subskills/.agents/skills/elevenlabs/skill.ref.md` | Generate AI voiceovers, sound effects, and music using ElevenLabs APIs. Use when creating audio content for videos, podcasts, or games. Trig |
| `faceswap` | `subskills/.agents/skills/faceswap/skill.ref.md` | Swap faces in a video using AI via the HeyGen API. Use when: (1) Replacing a face in a video with another face, (2) Face swapping from a sou |
| `ffmpeg` | `subskills/.agents/skills/ffmpeg/skill.ref.md` | Video and audio processing with FFmpeg. Use for format conversion, resizing, compression, audio extraction, and preparing assets for Remotio |
| `fish-audio-tts` | `subskills/.agents/skills/fish-audio-tts/skill.ref.md` | Generate expressive, multilingual narration with fish.audio (S1 / S2-generation models) and reuse cloned voices via reference_id. Use when t |
| `flux-best-practices` | `subskills/.agents/skills/flux-best-practices/skill.ref.md` | Comprehensive guide for BFL FLUX image generation models. Covers prompting, T2I, I2I, structured JSON, hex colors, typography, multi-referen |
| `framer-motion` | `subskills/.agents/skills/framer-motion/skill.ref.md` | Use when implementing Disney's 12 animation principles with Framer Motion in React applications |
| `gemini-omni` | `subskills/.agents/skills/gemini-omni/skill.ref.md` | Generate and conversationally edit short videos with stable Google Gemini Omni Flash (`gemini-omni-1.1-flash`). Use when: (1) iterating on a |
| `grok-media` | `subskills/.agents/skills/grok-media/skill.ref.md` | xAI Grok image and video generation guide covering authentication, endpoints, prompt structure, image editing, reference-image video, and as |
| `gsap-core` | `subskills/.agents/skills/gsap-core/skill.ref.md` | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, pref |
| `gsap-frameworks` | `subskills/.agents/skills/gsap-frameworks/skill.ref.md` | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wa |
| `gsap-performance` | `subskills/.agents/skills/gsap-performance/skill.ref.md` | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, |
| `gsap-plugins` | `subskills/.agents/skills/gsap-plugins/skill.ref.md` | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, Scramble |
| `gsap-react` | `subskills/.agents/skills/gsap-react/skill.ref.md` | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks  |
| `gsap-scrolltrigger` | `subskills/.agents/skills/gsap-scrolltrigger/skill.ref.md` | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based a |
| `gsap-timeline` | `subskills/.agents/skills/gsap-timeline/skill.ref.md` | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing k |
| `gsap-utils` | `subskills/.agents/skills/gsap-utils/skill.ref.md` | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks abou |
| `heygen` | `subskills/.agents/skills/heygen/skill.ref.md` | [DEPRECATED] Use `create-video` for prompt-based video generation or `avatar-video` for precise avatar/scene control. This legacy skill comb |
| `hyperframes-animation` | `subskills/.agents/skills/hyperframes-animation/skill.ref.md` | All animation knowledge for HyperFrames — atomic motion rules, multi-phase scene blueprints, scene transitions, broader motion-design techni |
| `hyperframes-cli` | `subskills/.agents/skills/hyperframes-cli/skill.ref.md` | HyperFrames CLI dev loop. Use when running npx hyperframes init, add, catalog, capture, lint, validate, inspect, layout, snapshot, preview,  |
| `hyperframes-core` | `subskills/.agents/skills/hyperframes-core/skill.ref.md` | The HyperFrames composition contract — build one renderable project. Use for composition structure, the `data-*` timing attributes, `class=" |
| `hyperframes-creative` | `subskills/.agents/skills/hyperframes-creative/skill.ref.md` | Non-animation creative direction for HyperFrames videos. Use for design spec (frame.md / design.md) handling, palettes, typography, narratio |
| `hyperframes-media` | `subskills/.agents/skills/hyperframes-media/skill.ref.md` | Audio and media assets for HyperFrames compositions, produced by one shared audio engine (`scripts/audio.mjs`) — multi-provider TTS (HeyGen  |

*...and 101 more sub-skills listed in `references/ALL_SUBSKILLS.md`.*

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/OpenMontageInc__OpenMontage/README.md`.

**English** | [Português (Brasil)](README_pt-BR.md) | [Español](README_es.md) | [简体中文](README_zh-CN.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/monty-dark.svg">
    <img src="assets/monty-light.svg" alt="Monty the Clapper — the official mascot of OpenMontage" width="200">
  </picture>
</p>

<p align="center"><sub><em>Monty the Clapper — the official mascot of OpenMontage</em></sub></p>

<h1 align="center">OpenMontage</h1>

<p align="center"><strong>The first open-source, agentic video production system.</strong></p>

<p align="center">
  <a href="https://openmontage.video"><img src="https://img.shields.io/badge/Website-openmontage.video-d14a28?style=for-the-badge" alt="openmontage.video"></a>
</p>

<p align="center">
  <a href="https://openmontage.video/#download">Download Studio</a> &nbsp;·&nbsp;
  <a href="#see-what-you-can-make-or-edit">Examples</a> &nbsp;·&nbsp;
  <a href="#quick-start">Self Setup</a> &nbsp;·&nbsp;
  <a href="#try-these-prompts">Prompts</a> &nbsp;·&nbsp;
  <a href="#pipelines">Pipelines</a> &nbsp;·&nbsp;
  <a href="docs/PROVIDERS.md">Providers</a> &nbsp;·&nbsp;
  <a href="#how-it-works">How It Works</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPLv3-blue.svg" alt="License"></a>
</p>

<p align="center">
  <a href="https://github.com/trending">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset=".github/assets/repo-of-the-day-dark.svg">
      <img alt="🏆 #1 Repository of the Day on GitHub Trending" src=".github/assets/repo-of-the-day-light.svg" height="60">
    </picture>
  </a>
</p>

<p align="center"><strong>Follow The Build</strong></p>

<p align="center">
  <a href="https://www.youtube.com/@OpenMontage"><img src="https://img.shields.io/badge/YouTube-%40OpenMontage-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>
  <a href="https://www.instagram.com/openmontageinc/"><img src="https://img.shields.io/badge/Instagram-%40openmontageinc-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram @openmontageinc"></a>
  <a href="https://x.com/calesthioailabs"><img src="https://img.shields.io/badge/X-%40calesthioailabs-111111?style=for-the-badge&logo=x&logoColor=white" alt="X"></a>
  <a href="https://github.com/calesthio/OpenMontage/discussions"><img src="https://img.shields.io/badge/Community-GitHub%20Discussions-0b1220?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Discussions"></a>
</p>

---

Turn your AI coding assistant into a full video production studio. Describe what you want in plain language — your agent handles research, scripting, asset generation, editing, and final composition.

The easiest way to get started is with **[OpenMontage Studio](https://openmontage.video/)**, our desktop app. Prefer to set up the open-source project yourself? Follow the [Quick Start](#quick-start).

## See what you can make or edit

<table>
  <tr>
    <td align="center" valign="top" width="33%"><strong>Cinematic shots</strong><video src="https://github.com/user-attachments/assets/ab604493-4a7c-4d84-86b5-3d11afe96b3b" controls></video></td>
    <td align="center" valign="top" width="33%"><strong>Motion graphics</strong><video src="https://github.com/user-attachments/assets/a46da26d-c674-42c8-a810-7fece8d8aca6" controls></video></td>
    <td align="center" valign="top" width="33%"><strong>Impossible one-takes</strong><video src="https://github.com/user
