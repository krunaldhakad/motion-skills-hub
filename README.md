<div align="center">

# 🎬 Motion Skills Hub

**All-in-One Curated AI Agent Skills Hub for Video Editing, 3D Animation, Motion Graphics, DaVinci Resolve MCP, Color Grading & SFX**

[![Repos](https://img.shields.io/badge/Curated%20Repos-79-blue?style=flat-square)](#curated-directory-all-79-repositories)
[![Skills](https://img.shields.io/badge/Agent%20Skills-80-success?style=flat-square)](#curated-directory-all-79-repositories)
[![Sub-Skills](https://img.shields.io/badge/Indexed%20Sub--Skills-2,364-purple?style=flat-square)](./CATALOG.md)
[![Validate](https://github.com/krunaldhakad/motion-skills-hub/actions/workflows/validate.yml/badge.svg)](https://github.com/krunaldhakad/motion-skills-hub/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](./LICENSE)
[![Stars](https://img.shields.io/github/stars/krunaldhakad/motion-skills-hub?style=flat-square)](https://github.com/krunaldhakad/motion-skills-hub/stargazers)

Works out-of-the-box with **Claude Code**, **Codex CLI**, **Cursor**, **Gemini CLI**, and **Antigravity**.

[Quick Start](#-30-second-quick-start) • [Curated Directory](#-curated-directory-all-79-repositories) • [Full Catalog](./CATALOG.md) • [Hub CLI](#%EF%B8%8F-hub-cli-usage) • [Credits & Licenses](./NOTICE.md)

</div>

---

## ✨ Why Motion Skills Hub?

Instead of hunting through 80+ scattered repositories to give your AI coding agent video, 3D, DaVinci Resolve, audio/SFX, and UI taste capabilities, **Motion Skills Hub** unifies everything into **one portable, security-audited repository**:

- **🪶 Lightweight Clone (~55 MB):** `git clone` gives you all **80 top-level `SKILL.md` skills** and **2,364 indexed original sub-skills** immediately — no multi-GB dependencies forced upfront.
- **🔌 Multi-Agent Ready:** Symlink all skills into **Antigravity** (`~/.agents/skills`), **Claude Code** (`~/.claude/skills`), **Codex CLI** (`~/.codex/skills`), or **Cursor** (`~/.cursor/skills`) in one command.
- **🧪 Modular Runtime Installers:** Need live execution (Blender, Manim, Remotion, YuE2 PyTorch, Darkroom, Stirling-PDF AI engine, Rust/Go/Node tools)? Run `install_all.py --repos <owner/repo>` for isolated `uv` virtualenvs without polluting your system Python.
- **🛡️ Supply-Chain Screened:** Every included repository is manually vetted (source-readable, open-source, zero crack/dropper/unverified-binary bait), and CI checks links, YAML frontmatter, and schema on every commit.

---

## 🚀 30-Second Quick Start

### 1. Clone the Hub (Skills Only — Fast)

```bash
git clone https://github.com/krunaldhakad/motion-skills-hub.git
cd motion-skills-hub
```

### 2. Activate Skills for Your AI Agent

```bash
# Link into Antigravity (~/.agents/skills)
python3 scripts/hub.py sync-links

# Or link into Claude Code, Codex CLI, Cursor, or any custom folder:
python3 scripts/hub.py sync-links --claude
python3 scripts/hub.py sync-links --codex
python3 scripts/hub.py sync-links --cursor
python3 scripts/hub.py sync-links --target /path/to/skills
```

### 3. Search Skills & Catalog

```bash
python3 scripts/hub.py list
python3 scripts/hub.py search davinci
python3 scripts/hub.py search remotion
```

### 4. *(Optional)* Clone Upstream Source Code & Install Runtimes

When you want to execute scripts or build specific tools locally:

```bash
# Clone all 79 verified upstream repos into ./repos/ (gitignored)
python3 scripts/clone_all.py

# Audit manifests and install dependencies for just the repo(s) you need
python3 scripts/audit_repos.py
python3 scripts/install_all.py --repos heygen-com/hyperframes,jeremieLouvaert/ComfyUI-Darkroom
# Or install everything into isolated ./venvs/ and node_modules:
python3 scripts/install_all.py
```

---

## 🤖 Agent Compatibility

| AI Coding Agent | Discovery Path | Setup Command |
|---|---|---|
| **Antigravity** | `.agents/skills.json` / `~/.agents/skills` | `python3 scripts/hub.py sync-links` |
| **Claude Code** | `~/.claude/skills` | `python3 scripts/hub.py sync-links --claude` |
| **Codex CLI** | `~/.codex/skills` | `python3 scripts/hub.py sync-links --codex` |
| **Cursor** | `~/.cursor/skills` | `python3 scripts/hub.py sync-links --cursor` |
| **Custom Agent** | Any `SKILL.md` directory | `python3 scripts/hub.py sync-links --target <dir>` |

---

## 📚 Curated Directory (All 79 Repositories)

> Looking for a flat, searchable table across all 79 repositories? Open [`CATALOG.md`](./CATALOG.md) or browse by category below.
> Manager meta-skill: [`motion-skills-hub`](./skills/motion-skills-hub/SKILL.md)


### AI Video Production, Motion Graphics & Remotion (12)

Programmatic video rendering, motion graphics frameworks, shot recipes, and HTML/Canvas-to-MP4 studios.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes) | [`hyperframes`](./skills/hyperframes/SKILL.md) | 31 | Open-source AI video editor by HeyGen: write HTML, render MP4, edit and remake videos. |
| [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) | [`openmotion`](./skills/openmotion/SKILL.md) | 431 | Open-source Claude Motion & CapCut alternative: turn reference videos into editable motion graphics with brand kit, 300+ Motion.md guides. |
| [`OpenMontageInc/OpenMontage`](https://github.com/OpenMontageInc/OpenMontage) | [`openmontage`](./skills/openmontage/SKILL.md) | 141 | Open-source video production system turning plain-language prompts into complete videos (scripting, animation, voiceovers, editing, rendering). |
| [`Vincentwei1021/video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) | [`video-shotcraft`](./skills/video-shotcraft/SKILL.md) | 1 | AI video skill for cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat sync, sound design, Motion Workbench & JianYing export. |
| [`haidrrrry/claude-remotion-skill`](https://github.com/haidrrrry/claude-remotion-skill) | [`claude-remotion-skill`](./skills/claude-remotion-skill/SKILL.md) | 1 | Open-source Claude agent skill for creating and editing motion graphics videos with Remotion (B-roll, captions, sound design). |
| [`artemnovitckii/claude-animation-skills`](https://github.com/artemnovitckii/claude-animation-skills) | [`claude-animation-skills`](./skills/claude-animation-skills/SKILL.md) | 16 | Sixteen Claude Code skills that make animations for reels, no footage needed: PS2, Sims, Roblox, Anthropic, Vox, low-poly, Minecraft, Kurzgesagt and more. |
| [`charlie947/motion-graphics-skills`](https://github.com/charlie947/motion-graphics-skills) | [`charlie947-motion-graphics-skills`](./skills/charlie947-motion-graphics-skills/SKILL.md) | 15 | 15 Claude Code skills for launch-grade motion graphics. Every frame is code. No After Effects, no video generator. |
| [`Chrixtia/open-mograph`](https://github.com/Chrixtia/open-mograph) | [`open-mograph`](./skills/open-mograph/SKILL.md) | 20 | An open-source motion graphics skill for crafting fluid, production-ready animations. |
| [`mattypark/Motion-graphics-skill`](https://github.com/mattypark/Motion-graphics-skill) | [`mattypark-motion-graphics-skill`](./skills/mattypark-motion-graphics-skill/SKILL.md) | 1 | Motion graphics and video editing skill: plan, animate, edit, caption and sound-design complete videos rendered locally without After Effects. |
| [`Barty-Bart/motion-graphics`](https://github.com/Barty-Bart/motion-graphics) | [`barty-motion-graphics`](./skills/barty-motion-graphics/SKILL.md) | 6 | Motion-graphics skills for Claude Code and Codex. |
| [`Jackywxsz/motioncool`](https://github.com/Jackywxsz/motioncool) | [`motioncool`](./skills/motioncool/SKILL.md) | 1 | Art-driven, IP-ready motion graphics Agent Skill — 13 art styles (6 free open-source), local watermark-free MP4s. |
| [`kiselas/every-frame-is-code`](https://github.com/kiselas/every-frame-is-code) | [`every-frame-is-code`](./skills/every-frame-is-code/SKILL.md) | 1 | Every frame is code: Agent Skill that makes motion graphics, 3D scenes and games in HTML/JS and renders them to MP4 frame by frame (Canvas 2D, WebGL, Three.js, GLSL, Web Audio). |

### 3D Animation, Blender, Three.js & Visual Explainers (14)

Blender 5.3 procedural workflows, Three.js film pipelines, Manim math scenes, human biomechanics, and explainer engines.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`EL4CTEO/blender-skills`](https://github.com/EL4CTEO/blender-skills) | [`el4cteo-blender-skills`](./skills/el4cteo-blender-skills/SKILL.md) | 28 | Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Copilot and Cursor: modeling, UVs, PBR, baking, rigging, animation, export and QA. |
| [`remi-kailli/blender-procedural-animation-skill`](https://github.com/remi-kailli/blender-procedural-animation-skill) | [`blender-procedural-animation`](./skills/blender-procedural-animation/SKILL.md) | 13 | Agent skills to direct, animate, review and deliver short 3D films in Blender through Python, with a multi-agent quality pipeline (golden poses, 12 principles, hands, contacts). |
| [`mromidev/claude-blender-skills`](https://github.com/mromidev/claude-blender-skills) | [`claude-blender-skills`](./skills/claude-blender-skills/SKILL.md) | 3 | Free Claude skills for realistic Blender animations: full workflows + the real scripts behind YouTube videos. |
| [`systoai-design/astra-animation`](https://github.com/systoai-design/astra-animation) | [`astra-animation`](./skills/astra-animation/SKILL.md) | 1 | Free agent skill that teaches any model to make cinematic 3D product films: continuous camera, expressive characters, beat-locked motion, original sound, checked renders. |
| [`Moh4696/open-3d-skills`](https://github.com/Moh4696/open-3d-skills) | [`open-3d-skills`](./skills/open-3d-skills/SKILL.md) | 9 | Eight agent skills for 3D and animated websites: three.js scenes from code, scroll films, transparent video, cursor rigs, exploded views, AI motion assets, browser checks and 60 fps recording. |
| [`codesiddhant/3d-animator-lite`](https://github.com/codesiddhant/3d-animator-lite) | [`three-d-animator-lite`](./skills/three-d-animator-lite/SKILL.md) | 1 | 3D animation skill: type one sentence, get a cinematic 3D animation as MP4 using Three.js + shaders (ocean, clouds, rain, lightning, motion blur, seamless loops, 4K). |
| [`nocodehack/film-director`](https://github.com/nocodehack/film-director) | [`film-director`](./skills/film-director/SKILL.md) | 1 | Free Claude Code skill: direct a cinematic 3D animated film drawn only by code in seven checked steps with voice and sound. |
| [`doorlessai/explainer-video`](https://github.com/doorlessai/explainer-video) | [`explainer-video`](./skills/explainer-video/SKILL.md) | 1 | Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. |
| [`doorlessai/stickman-video-director`](https://github.com/doorlessai/stickman-video-director) | [`stickman-video-director`](./skills/stickman-video-director/SKILL.md) | 1 | AI Agent Skill: Turn any script into animated stickman videos for faceless YouTube, Shorts & TikTok. 20+ styles with voiceover, captions & SFX. |
| [`Naresh-Khatri/3d-portfolio`](https://github.com/Naresh-Khatri/3d-portfolio) | [`threejs-3d-portfolio`](./skills/threejs-3d-portfolio/SKILL.md) | Custom | Interactive 3D developer portfolio with a keyboard where every keycap is a skill. Built with Next.js, React, TypeScript, GSAP & Motion. |
| [`adithya-s-k/manim_skill`](https://github.com/adithya-s-k/manim_skill) | [`manim-skill`](./skills/manim-skill/SKILL.md) | 3 | Agent skills for Manim to create 3Blue1Brown style animations. |
| [`Aaryan1524/Visualize`](https://github.com/Aaryan1524/Visualize) | [`visualize-explainer`](./skills/visualize-explainer/SKILL.md) | 1 | An Agent Skill that turns a one-line request into a step-through visual explanation: a figure checked against a running model, a voice that explains it, and a reader who predicts and practises. |
| [`marcohildebrandmh-ops/booca-all-sports`](https://github.com/marcohildebrandmh-ops/booca-all-sports) | [`booca-all-sports`](./skills/booca-all-sports/SKILL.md) | 2 | Free 3D compendium of human movement: one muscle figure, man or woman, 414 sports, 1,928 motions with MCP + skills. |
| [`bernie-g/geckolib`](https://github.com/bernie-g/geckolib) | [`geckolib-minecraft`](./skills/geckolib-minecraft/SKILL.md) | Custom | Animation engine for Minecraft mods with complex 3D keyframe-based animations, easings, sound/particle/event keyframes. |

### DaVinci Resolve MCP, NLE Workflows, Subtitles & FFmpeg (11)

Direct MCP bridges for DaVinci Resolve (Free & Studio), on-device subtitles, Linux containers, Rust NLEs, and FFmpeg automation.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`samuelgursky/davinci-resolve-mcp`](https://github.com/samuelgursky/davinci-resolve-mcp) | [`davinci-resolve-mcp`](./skills/davinci-resolve-mcp/SKILL.md) | 41 | MCP server integration for DaVinci Resolve Studio scripting API. |
| [`emircbngl/davinci-resolve-mcp-free`](https://github.com/emircbngl/davinci-resolve-mcp-free) | [`davinci-resolve-mcp-free`](./skills/davinci-resolve-mcp-free/SKILL.md) | 10 | MCP server built for DaVinci Resolve Free edition via FCPXML export, Lua console snippets, and UI automation. |
| [`flamexnreal/davinci-resolve-ai-bridge-mcp`](https://github.com/flamexnreal/davinci-resolve-ai-bridge-mcp) | [`davinci-resolve-ai-bridge-mcp`](./skills/davinci-resolve-ai-bridge-mcp/SKILL.md) | 4 | DaVinci Resolve Free & Studio MCP bridge for timeline editing, cuts, camera zoom, and color grading. |
| [`tmoroney/auto-subs`](https://github.com/tmoroney/auto-subs) | [`auto-subs`](./skills/auto-subs/SKILL.md) | 4 | On-device subtitle generation connecting directly to DaVinci Resolve, Premiere, and After Effects. |
| [`zelikos/davincibox`](https://github.com/zelikos/davincibox) | [`davincibox`](./skills/davincibox/SKILL.md) | Custom | Linux container setup and runtime dependencies for running DaVinci Resolve via Distrobox/Podman. |
| [`EdvinNilsson/ffmpeg_encoder_plugin`](https://github.com/EdvinNilsson/ffmpeg_encoder_plugin) | [`ffmpeg-encoder-plugin`](./skills/ffmpeg-encoder-plugin/SKILL.md) | Custom | FFmpeg Encoder Plugin (C++ IOEncoder SDK) for DaVinci Resolve Studio. |
| [`fabox-os/Picasso-Suite`](https://github.com/fabox-os/Picasso-Suite) | [`picasso-suite`](./skills/picasso-suite/SKILL.md) | Custom | Non-linear video editor in Rust (egui) with DaVinci Resolve-style Cut/Edit/Deliver pages, FFmpeg support, and .drp import. |
| [`pireel/pireel`](https://github.com/pireel/pireel) | [`pireel-video-editor`](./skills/pireel-video-editor/SKILL.md) | Custom | Open-source AI video editor: captions, cuts, B-roll, export to Premiere and DaVinci, driven over MCP. |
| [`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill) | [`kajisho5-ffmpeg-skill`](./skills/kajisho5-ffmpeg-skill/SKILL.md) | 1 | FFmpeg video editing skill for AI agents: captions, vertical crop, silence/pause removal, loudness normalization. |
| [`PhiloLabs/agentic-vbench`](https://github.com/PhiloLabs/agentic-vbench) | [`agentic-vbench`](./skills/agentic-vbench/SKILL.md) | Custom | AgenticVBench Pro video editing and post-production benchmark across CapCut, DaVinci Resolve, Premiere Pro, and Kdenlive. |
| [`Volumetenrectify/ae-motion-compiler`](https://github.com/Volumetenrectify/ae-motion-compiler) | [`ae-motion-compiler`](./skills/ae-motion-compiler/SKILL.md) | Custom | Motion graphics automation framework for Adobe After Effects CC 2024+: procedural keyframes, expressions, layer automation, batch rendering. |

### Color Grading, Reverse Engineering & Visual FX (5)

Film emulation (161 Capture One stocks & H&D curves), frame-by-frame motion matching, video breakdown, and pixel effects.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`jeremieLouvaert/ComfyUI-Darkroom`](https://github.com/jeremieLouvaert/ComfyUI-Darkroom) | [`comfyui-darkroom`](./skills/comfyui-darkroom/SKILL.md) | Custom | Professional film emulation and color grading suite for ComfyUI with 161 Capture One film stocks and physics-based H&D curves. |
| [`NiazMorshed2007/reanimate`](https://github.com/NiazMorshed2007/reanimate) | [`reanimate`](./skills/reanimate/SKILL.md) | 1 | A Claude Code skill that reverse-engineers any animation frame by frame, then proves the copy moves the same. |
| [`kelano86/reverse-video`](https://github.com/kelano86/reverse-video) | [`reverse-video`](./skills/reverse-video/SKILL.md) | 1 | Take any video apart and see exactly how it's made: script, pacing, cuts, captions, animation, colour, music and sound effects. |
| [`hypit-ai/hypit`](https://github.com/hypit-ai/hypit) | [`hypit-video`](./skills/hypit-video/SKILL.md) | 3 | Clone any viral video with AI agents: swap face, words, B-roll, ship 100 variants in one command. |
| [`patch-gg/pixelfx`](https://github.com/patch-gg/pixelfx) | [`pixelfx`](./skills/pixelfx/SKILL.md) | 1 | 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own. |

### Audio, Sound Effects (SFX), Voice & AI Music (9)

Lyrics-to-song music generation (YuE2), open-weight TTS/SFX servers, procedural sound code, and CC0 audio libraries.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`multimodal-art-projection/YuE`](https://github.com/multimodal-art-projection/YuE) | [`yue-music-generation`](./skills/yue-music-generation/SKILL.md) | 2 | YuE / YuE2 frontier open-source lyrics-to-song AI music generation with symbolic planning and covers. |
| [`mirli-ai/soundbox`](https://github.com/mirli-ai/soundbox) | [`soundbox-audio-ai`](./skills/soundbox-audio-ai/SKILL.md) | 3 | Free, open-source alternative to ElevenLabs and Suno: AI sound effects, music with lyrics, TTS and voice cloning, HTTP API, 49-tool MCP server and skills. |
| [`Leonxlnx/earshot`](https://github.com/Leonxlnx/earshot) | [`earshot-sfx`](./skills/earshot-sfx/SKILL.md) | 2 | Sound effects for coding agents: ask in plain words and earshot renders the sound in code. CPU-only, no audio model. |
| [`elevenlabs/skills`](https://github.com/elevenlabs/skills) | [`elevenlabs-skills`](./skills/elevenlabs-skills/SKILL.md) | 14 | Collections of skills for building with ElevenLabs. |
| [`Robj1925/free-sfx-library`](https://github.com/Robj1925/free-sfx-library) | [`free-sfx-library`](./skills/free-sfx-library/SKILL.md) | 1 | 7,863 free sound effects (CC0 / public domain / Unlicense). |
| [`sxhzju/sfx`](https://github.com/sxhzju/sfx) | [`sxhzju-sfx`](./skills/sxhzju-sfx/SKILL.md) | 1 | Claude Code skill: find & download free sound effects from Mixkit, Kenney, Freesound. |
| [`Aaryan6/ai-video-library`](https://github.com/Aaryan6/ai-video-library) | [`ai-video-library`](./skills/ai-video-library/SKILL.md) | 1 | Open collection of 490+ live HTML/CSS/GSAP captions, animations, themes, code backgrounds, synthesized SFX, and AI instrumental music. |
| [`erwtj/IkSound`](https://github.com/erwtj/IkSound) | [`iksound-downloader`](./skills/iksound-downloader/SKILL.md) | Custom | Free Epidemic Sound preview downloader web app. |
| [`astrofox-io/astrofox`](https://github.com/astrofox-io/astrofox) | [`astrofox-visualizer`](./skills/astrofox-visualizer/SKILL.md) | Custom | Motion graphics program that turns audio into visuals. |

### Web Animation, Easing, Mobile Motion & UI/UX Design (17)

Framer Motion, Lottie, animated icons, cubic-bezier math, UI/UX taste enforcement, and SwiftUI/iOS motion libraries.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`frankxai/awesome-motion-design-agent-skills`](https://github.com/frankxai/awesome-motion-design-agent-skills) | [`awesome-motion-design-skills`](./skills/awesome-motion-design-skills/SKILL.md) | 5 | Curated motion design agent skills: GSAP, Motion, Remotion, Lottie and Rive for web animation, programmatic video and motion QA. |
| [`LottieFiles/motion-design-skill`](https://github.com/LottieFiles/motion-design-skill) | [`lottiefiles-motion-design`](./skills/lottiefiles-motion-design/SKILL.md) | 1 | Universal motion design principles for AI agents — timing, easing, choreography, and Disney animation principles adapted for UI. |
| [`ronkenx9/motion-library-skill`](https://github.com/ronkenx9/motion-library-skill) | [`motion-library-skill`](./skills/motion-library-skill/SKILL.md) | 2 | An agent skill for Claude Code and Codex: study great motion design, then invent original work instead of copying references. |
| [`199-biotechnologies/motion-dev-animations-skill`](https://github.com/199-biotechnologies/motion-dev-animations-skill) | [`motion-dev-animations`](./skills/motion-dev-animations/SKILL.md) | 1 | Claude Code skill for Motion.dev -- 120fps web animations, spring physics, scroll effects, gesture interactions. |
| [`motiondivision/motion`](https://github.com/motiondivision/motion) | [`motion-js`](./skills/motion-js/SKILL.md) | 2 | A modern animation library for React and JavaScript (Motion / Framer Motion). |
| [`mojs/mojs`](https://github.com/mojs/mojs) | [`mojs-animation`](./skills/mojs-animation/SKILL.md) | Custom | The motion graphics toolbelt for the web. |
| [`jeremyckahn/rekapi`](https://github.com/jeremyckahn/rekapi) | [`rekapi-js`](./skills/rekapi-js/SKILL.md) | Custom | A keyframe animation library for JavaScript. |
| [`gre/bezier-easing`](https://github.com/gre/bezier-easing) | [`gre-bezier-easing`](./skills/gre-bezier-easing/SKILL.md) | Custom | cubic-bezier implementation for JavaScript animation easings (MIT). |
| [`thednp/bezier-easing`](https://github.com/thednp/bezier-easing) | [`thednp-bezier-easing`](./skills/thednp-bezier-easing/SKILL.md) | Custom | TypeScript based cubic-bezier-easing class to create easing functions. |
| [`kubai087/kubai-icons`](https://github.com/kubai087/kubai-icons) | [`kubai-icons`](./skills/kubai-icons/SKILL.md) | 3 | An agent skill that draws animated icons in one consistent style; 5,300+ open-source icons for React, Vue, Svelte, Solid, SwiftUI and SVG. |
| [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) | [`taste-skill`](./skills/taste-skill/SKILL.md) | 17 | Agent skills providing art direction, reference checks, and browser UI taste. |
| [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | [`ui-ux-pro-max-skill`](./skills/ui-ux-pro-max-skill/SKILL.md) | 13 | Multi-platform AI skill providing UI/UX design intelligence and guidelines. |
| [`Nutlope/hallmark`](https://github.com/Nutlope/hallmark) | [`hallmark-design`](./skills/hallmark-design/SKILL.md) | 1 | Anti-AI-slop design skill for Claude Code, Cursor, and Codex. |
| [`signerlabs/ShipSwift`](https://github.com/signerlabs/ShipSwift) | [`shipswift-ios`](./skills/shipswift-ios/SKILL.md) | 3 | Agent skills and an AI-native SwiftUI component library for iOS apps: animations, Metal shaders, charts, components and full-stack modules. |
| [`signerlabs/shipswift-skills`](https://github.com/signerlabs/shipswift-skills) | [`shipswift-skills`](./skills/shipswift-skills/SKILL.md) | 2 | Agent skills for iOS apps: production-ready SwiftUI animations, charts, components and full-stack modules. |
| [`airbnb/lottie-ios`](https://github.com/airbnb/lottie-ios) | [`airbnb-lottie-ios`](./skills/airbnb-lottie-ios/SKILL.md) | Custom | An iOS library to natively render After Effects vector animations. |
| [`facebookarchive/Keyframes`](https://github.com/facebookarchive/Keyframes) | [`facebook-keyframes`](./skills/facebook-keyframes/SKILL.md) | Custom | Library for converting Adobe AE shape based animations to a data format and playing it back on Android and iOS devices. |

### Mega Skill Collections, Engineering, SEO & Creator Tools (11)

Large multi-domain skill collections (2,000+ indexed skills), software engineering practices, SEO, PDF workflows, and streaming.

| Repository | Skill (`SKILL.md`) | Sub-Skills | What It Does |
|---|---|---|---|
| [`ComposioHQ/awesome-claude-skills`](https://github.com/ComposioHQ/awesome-claude-skills) | [`composio-awesome-claude-skills`](./skills/composio-awesome-claude-skills/SKILL.md) | 864 | Curated list and repository of 860+ Claude Skills, resources, and tools. |
| [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) | [`alirezarezvani-claude-skills`](./skills/alirezarezvani-claude-skills/SKILL.md) | 519 | 410+ Claude Code skills, agent skills & plugins (120+ agents, references, scripts) across engineering, marketing, product, research, etc. |
| [`VoltAgent/claude-code-skills`](https://github.com/VoltAgent/claude-code-skills) | [`voltagent-claude-code-skills`](./skills/voltagent-claude-code-skills/SKILL.md) | Custom | Curated collection/index of 1000+ agent skills from official dev teams and the community. |
| [`anthropics/skills`](https://github.com/anthropics/skills) | [`anthropics-skills`](./skills/anthropics-skills/SKILL.md) | 20 | Official Anthropic public repository of Agent Skills. |
| [`mattpocock/skills`](https://github.com/mattpocock/skills) | [`mattpocock-skills`](./skills/mattpocock-skills/SKILL.md) | 41 | Matt Pocock's engineering agent skills collection from .agents directory. |
| [`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) | [`claude-seo`](./skills/claude-seo/SKILL.md) | 38 | Universal SEO skill with 30 sub-skills + 20 sub-agents (technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness, reporting). |
| [`ConardLi/garden-skills`](https://github.com/ConardLi/garden-skills) | [`garden-skills`](./skills/garden-skills/SKILL.md) | 8 | Open-source Skills collection featuring web design, knowledge retrieval, image generation, and more. |
| [`Stirling-Tools/Stirling-PDF`](https://github.com/Stirling-Tools/Stirling-PDF) | [`stirling-pdf`](./skills/stirling-pdf/SKILL.md) | 5 | Open-source self-hosted PDF workstation application for merging, splitting, OCR, converting, and editing PDFs. |
| [`SublimeText-Markdown/MarkdownEditing`](https://github.com/SublimeText-Markdown/MarkdownEditing) | [`sublime-markdown-editing`](./skills/sublime-markdown-editing/SKILL.md) | Custom | Markdown package for Sublime Text with syntax definitions and color schemes. |
| [`skyzhao1223/free-for-creators`](https://github.com/skyzhao1223/free-for-creators) | [`free-for-creators`](./skills/free-for-creators/SKILL.md) | Custom | License-documented free assets for creators — music, SFX, footage, photos, fonts, icons, palettes, LUTs, mockups & 3D. |
| [`EasyDarwin/EasyDarwin`](https://github.com/EasyDarwin/EasyDarwin) | [`easydarwin-rtsp`](./skills/easydarwin-rtsp/SKILL.md) | Custom | High performance industrial RTSP streaming server with streaming relay, KeyFrame cache, RESTful API, web management. |

---

## 🛠️ Hub CLI Usage

`scripts/hub.py` also lets you expand the hub cleanly without breaking structure:

```bash
# Add any verified GitHub repo -> updates repos.json, clones, installs deps, builds SKILL.md, syncs links
python3 scripts/hub.py add <owner/repo> --category <category> --note "<when an agent should use this>"

# Validate manifests, YAML frontmatter, relative links & script syntax
python3 scripts/validate_hub.py
```

### Folder Architecture

```text
motion-skills-hub/
├── README.md                 # Overview & curated directory by domain
├── CATALOG.md                # Flat 79-repo searchable index
├── NOTICE.md                 # Upstream attribution & detected licenses for all 79 repos
├── CONTRIBUTING.md           # Submission guidelines & security criteria
├── LICENSE                   # MIT License for hub scripts & catalog
├── repos.json                # Master list of tracked GitHub repositories
├── manifest.json             # Machine-readable catalog (repos + 2,364 sub-skills)
├── .agents/skills.json       # Auto-discovery pointer (./skills)
├── .github/workflows/        # Automated CI validation (validate_hub.py)
├── scripts/
│   ├── hub.py                # CLI: list, search, sync-links, add
│   ├── clone_all.py          # Parallel shallow cloner/updater into ./repos/
│   ├── audit_repos.py        # Manifest & SKILL.md scanner
│   ├── install_all.py        # Isolated uv/Node/Cargo/Go runtime installer
│   ├── build_skills.py       # Skill packager & catalog generator
│   └── validate_hub.py       # Integrity, link, frontmatter & hygiene checker
├── skills/                   # 80 top-level agent skills + preserved subskills/ & references/
├── repos/                    # (gitignored) Upstream git clones (<owner>__<repo>)
├── venvs/                    # (gitignored) Isolated per-repo Python virtual environments
└── tools/                    # (gitignored) Standalone binaries & browser caches
```

---

## 🛡️ Security & Curation Standards

Every repository in `repos.json` is audited prior to indexing:
- Source code and skill definitions must be publicly inspectable on GitHub.
- Closed-source `.exe`/installer droppers, obfuscated PowerShell setup pages, and synthetic star-farmed crack decoys are rejected.
- Automated `validate_hub.py` checks run in GitHub Actions to catch broken links, duplicate entries, hardcoded home paths, or accidental secrets.

---

## 🤝 Contributing & Credits

- Want to add a great animation, video, 3D, audio, or engineering skill? Read [`CONTRIBUTING.md`](./CONTRIBUTING.md) and open a Pull Request or Issue!
- Hub orchestration code (`scripts/`), CLI, and catalog metadata are released under the [**MIT License**](./LICENSE).
- All individual skills and referenced code belong to their respective open-source authors — full credits and detected licenses are listed in [**`NOTICE.md`**](./NOTICE.md).

<div align="center">
If this hub saved your agent setup hours, consider leaving a ⭐ Star!
</div>
