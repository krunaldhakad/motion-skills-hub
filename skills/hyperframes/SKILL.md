---
name: hyperframes
description: "Use when working with heygen-com/hyperframes (video-editor) \u2014 Open-source AI video editor by HeyGen: write HTML, render MP4, edit and remake videos. Includes 31 skills such as captions-overlay, changelog-video, cut-the-curve, motion-doctrine, oversized-cursor, seam-craft."
---

# heygen-com/hyperframes

## Overview

Open-source AI video editor by HeyGen: write HTML, render MP4, edit and remake videos.

- **GitHub:** `https://github.com/heygen-com/hyperframes`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/heygen-com__hyperframes`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/hyperframes`
- **Category:** `video-editor`
- **Install Status:** `installed`

### Installed Manifests & Tooling

- Node (`package.json`): package `hyperframes-monorepo`, scripts: `dev, build, build:core, build:lambda-handler, build:typecheck, build:producer, studio, build:hyperframes-runtime, build:hyperframes-runtime:modular, verify:packed-manifests, validate:release-channel, set-version, release:prepare, changelog:draft, changelog:weekly`
- Node (`packages/core/package.json`): package `@hyperframes/core`, scripts: `build, build:fonts, test, test:watch, test:coverage, test:runtime-coverage, typecheck, typecheck:runtime, lint:runtime-preview-guards, build:audio-fx-worklets, check:audio-fx-worklets, build:audio-fx-runtime, build:hyperframes-runtime, build:position-edits-render, check:position-edits-render`
- Node (`packages/studio-server/package.json`): package `@hyperframes/studio-server`, scripts: `build, test, test:acorn-writer, test:watch, typecheck, report:gsap-writers, prepublishOnly`
- Node (`packages/producer/package.json`): package `@hyperframes/producer`, scripts: `build, build:hf-early-stub, typecheck, parity:check, parity:fixtures, parity:fixtures:ci, parity:check:ci, perf:gate, check:runtime-conformance, benchmark, bench:hdr, test, test:classification, test:unit, test:unit:bun`
- Node (`packages/aws-lambda/package.json`): package `@hyperframes/aws-lambda`, scripts: `build, build:types, build:zip, probe:beginframe, probe:beginframe:docker, test, typecheck, verify:zip-size`
- Node (`packages/sdk-playground/package.json`): package `@hyperframes/sdk-playground`, scripts: `dev, build, typecheck, test`
- Node (`packages/gcp-cloud-run/package.json`): package `@hyperframes/gcp-cloud-run`, scripts: `test:dockerfile-workspaces, build, build:types, start, test, typecheck`
- Node (`packages/player/package.json`): package `@hyperframes/player`, scripts: `build, build:types, typecheck, test, test:browser-security, test:browser-sealed-media, test:browser-sealed-runtime, test:browser-raster, test:browser-video-return, test:browser-box, test:browser-sealed-audio, perf, playbench`
- Node (`packages/studio/package.json`): package `@hyperframes/studio`, scripts: `dev, build, build:app, build:lib, typecheck, test, test:edit-accuracy, test:edit-accuracy:timings, test:browser-timings, test:edit-accuracy:frames, test:filmstrip-controls, test:webmcp-edit-loop, test:thumbnail-save, bench:timeline-bulk-actions, test:timeline-virtualization`
- Node (`packages/studio/frontend/package.json`): package `None`, scripts: `none`
- Node (`packages/share/package.json`): package `@hyperframes/share`, scripts: `build, build:types, typecheck, test, prepare`
- Node (`packages/lint/package.json`): package `@hyperframes/lint`, scripts: `build, test, test:watch, typecheck, prepublishOnly`
- Node (`packages/inspector/package.json`): package `@hyperframes/inspector`, scripts: `build, build:types, test, typecheck, serve, test:egress, test:service-worker, test:timeline, test:timeline-compositions, test:live, test:live-scenes, test:source-release, serve:node`
- Node (`packages/cli/package.json`): package `@hyperframes/cli`, scripts: `test, dev, build, build:fonts, build:runtime, build:copy, typecheck, gen:skills-manifest, pin:chrome, gen:agent-dirs, bench:startup`
- Node (`packages/parsers/package.json`): package `@hyperframes/parsers`, scripts: `build, test, test:watch, typecheck, prepublishOnly`
- Node (`packages/sdk/package.json`): package `@hyperframes/sdk`, scripts: `build, test, test:watch, typecheck, typecheck:examples`
- Node (`packages/shader-transitions/package.json`): package `@hyperframes/shader-transitions`, scripts: `build, typecheck, test`
- Node (`packages/engine/package.json`): package `@hyperframes/engine`, scripts: `build, test, typecheck`

## Included Sub-Skills (31 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/hyperframes/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/heygen-com__hyperframes`).

Full searchable table of all 31 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `captions-overlay` | `subskills/.agents/skills/captions-overlay/skill.ref.md` | Overlay doctrine for captions in HyperFrames videos — the caption MODEL (drop / rail / embed) and the rule that captions are an OVERLAY comp |
| `changelog-video` | `subskills/.agents/skills/changelog-video/skill.ref.md` | Turn a weekly changelog .md into a finished branded changelog video (square 1080, ~45-60s, Annie VO, animated brand background, mock-UI visu |
| `cut-the-curve` | `subskills/.agents/skills/cut-the-curve/skill.ref.md` | The technique catalog: five velocity-matched SEAMS (zoom-through, INVERSE zoom-through, cut-the-curve, waterfall cut, rack-focus blur-cut) p |
| `motion-doctrine` | `subskills/.agents/skills/motion-doctrine/skill.ref.md` | GATEWAY — load FIRST before composing any HyperFrames animation or video. The high-level motion law that makes a multi-scene video feel like |
| `oversized-cursor` | `subskills/.agents/skills/oversized-cursor/skill.ref.md` | House-style oversized macOS cursor technique for HyperFrames launch videos. Load whenever a scene involves cursors or a pointer-led action,  |
| `seam-craft` | `subskills/.agents/skills/seam-craft/skill.ref.md` | Render-correctness doctrine for scene-to-scene seams in HyperFrames launch videos — the prerequisites that make transitions composite correc |
| `captions-overlay` | `subskills/.claude/skills/captions-overlay/skill.ref.md` | Overlay doctrine for captions in HyperFrames videos — the caption MODEL (drop / rail / embed) and the rule that captions are an OVERLAY comp |
| `changelog-video` | `subskills/.claude/skills/changelog-video/skill.ref.md` | Turn a weekly changelog .md into a finished branded changelog video (square 1080, ~45-60s, Annie VO, animated brand background, mock-UI visu |
| `cut-the-curve` | `subskills/.claude/skills/cut-the-curve/skill.ref.md` | The technique catalog: five velocity-matched SEAMS (zoom-through, INVERSE zoom-through, cut-the-curve, waterfall cut, rack-focus blur-cut) p |
| `motion-doctrine` | `subskills/.claude/skills/motion-doctrine/skill.ref.md` | GATEWAY — load FIRST before composing any HyperFrames animation or video. The high-level motion law that makes a multi-scene video feel like |
| `oversized-cursor` | `subskills/.claude/skills/oversized-cursor/skill.ref.md` | House-style oversized macOS cursor technique for HyperFrames launch videos. Load whenever a scene involves cursors or a pointer-led action,  |
| `seam-craft` | `subskills/.claude/skills/seam-craft/skill.ref.md` | Render-correctness doctrine for scene-to-scene seams in HyperFrames launch videos — the prerequisites that make transitions composite correc |
| `hyperframes-docs` | `subskills/docs/.mintlify/skills/hyperframes-docs/skill.ref.md` | Find answers in the HyperFrames documentation (HTML rendered to video). Use to look up how a HyperFrames feature, CLI command or composition |
| `canopy-part-title` | `subskills/registry/blocks/canopy-part-title/skill.ref.md` | Leaves sweep through the frame and part to reveal the headline. HyperFrames block, 1920×1080, 12s, 11 variables. |
| `code-slice-hero` | `subskills/registry/blocks/code-slice-hero/skill.ref.md` | A tiled headline surface flips cell by cell under a sweeping depth field to reveal the rear headline. HyperFrames block, 1920×1080, 8s, 18 v |
| `cuboid-carousel` | `subskills/registry/blocks/cuboid-carousel/skill.ref.md` | A chain of bevelled cuboids rides a travelling wave as a content carousel. HyperFrames block, 1920×1080, 6.666666666666667s, 40 variables. |
| `frost-sequence-camera-orbit` | `subskills/registry/blocks/frost-sequence-camera-orbit/skill.ref.md` | An orbiting camera follows an ice logo as it breaks apart, reforms into two text moments, and fades. HyperFrames block, 1920×1080, 22.5s, 21 |
| `glass-shard-title` | `subskills/registry/blocks/glass-shard-title/skill.ref.md` | Glass shards fly in through fog and tile themselves into the headline. HyperFrames block, 1920×1080, 12.16s, 19 variables. |
| `orbit-card` | `subskills/registry/blocks/orbit-card/skill.ref.md` | A single feature card orbits a dot sphere on approved Blender camera motion. HyperFrames block, 1920×1080, 10s, 4 variables. |
| `wireframe-portal-title` | `subskills/registry/blocks/wireframe-portal-title/skill.ref.md` | A wireframe portal bursts open, the title comes through, then its letters swap into a second phrase. HyperFrames block, 1920×1080, 8s, 9 var |
| `registry-pinned-command` | `subskills/scripts/fixtures/registry-pinned-command/skill.ref.md` |  |
| `agent-wrapped` | `subskills/skills/community/agent-wrapped/skill.ref.md` | Make a personal Wrapped video from local agent history, memories or supplied notes. Use for “make my Wrapped”, Claude Wrapped, Claude Code W |
| `figma` | `subskills/skills/figma/skill.ref.md` | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as  |
| `hyperframes-cli` | `subskills/skills/hyperframes-cli/skill.ref.md` | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. |
| `hyperframes-registry` | `subskills/skills/hyperframes-registry/skill.ref.md` | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, |
| `hyperframes` | `subskills/skills/hyperframes/skill.ref.md` | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music v |
| `media-use` | `subskills/skills/media-use/skill.ref.md` | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcrip |
| `remotion-to-hyperframes` | `subskills/skills/remotion-to-hyperframes/skill.ref.md` | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas |
| `reverse-any-video` | `subskills/skills/reverse-any-video/skill.ref.md` | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked ag |
| `slideshow` | `subskills/skills/slideshow/skill.ref.md` | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served b |
| `style-sampling` | `subskills/skills/style-sampling/skill.ref.md` | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True C |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/heygen-com__hyperframes/README.md`.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/logo/light.svg">
    <img alt="HyperFrames" src="docs/logo/light.svg" width="300">
  </picture>
</p>

<p align="center">
  <a href="https://skills.sh/heygen-com/hyperframes"><img src="https://img.shields.io/endpoint?style=flat&url=https%3A%2F%2Fskills.sh%2Fapi%2Fbadge%2Fheygen-com%2Fhyperframes" alt="Skills downloads"></a>
  <a href="https://www.star-history.com/heygen-com/hyperframes"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/badge?repo=heygen-com/hyperframes&type=rank&theme=dark"><img alt="GitHub top repository global rank" src="https://api.star-history.com/badge?repo=heygen-com/hyperframes&type=rank" height="36"></picture></a>
  <a href="https://www.npmjs.com/package/hyperframes"><img src="https://img.shields.io/npm/v/hyperframes.svg?style=flat" alt="npm version"></a>
  <a href="https://www.npmjs.com/package/hyperframes"><img src="https://img.shields.io/npm/dm/hyperframes.svg?style=flat" alt="npm downloads"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-blue.svg" alt="License"></a>
  <a href="https://nodejs.org"><img src="https://img.shields.io/badge/node-%3E%3D22.19-brightgreen" alt="Node.js"></a>
  <a href="https://discord.gg/fzbdWyjphr"><img src="https://img.shields.io/badge/Discord-Join-5865F2?logo=discord&logoColor=white" alt="Discord"></a>
</p>

<p align="center"><b>The open-source AI video editor: create, edit, remake.</b></p>

<p align="center">Write HTML. Render video. Built for agents.</p>

<p align="center">
  <a href="https://hyperframes.studio/agent?src=github-readme-top&utm_source=github&utm_medium=readme&utm_content=top"><img src="docs/readme/try-in-browser.svg" height="56" alt="Try it free in your browser"></a>&nbsp;&nbsp;
  <a href="https://hyperframes.studio/studio/download?src=github-readme-download-top&utm_source=github&utm_medium=readme&utm_content=download-top"><img src="docs/readme/download-app.svg" height="56" alt="Download for Mac, Windows and Linux"></a>
</p>

<p align="center">
  <a href="https://hyperframes.heygen.com/quickstart?utm_source=github&utm_medium=readme">Quickstart</a> ·
  <a href="https://hyperframes.heygen.com/examples?utm_source=github&utm_medium=readme">Showcase</a> ·
  <a href="https://hyperframes.heygen.com/catalog/blocks/data-chart?utm_source=github&utm_medium=readme">Catalog</a> ·
  <a href="https://hyperframes.heygen.com/introduction?utm_source=github&utm_medium=readme">Docs</a> ·
  <a href="https://discord.gg/fzbdWyjphr">Discord</a> ·
  <a href="https://x.com/HyperFrames_">X</a> ·
  <a href="https://www.youtube.com/@HyperFrames_Official">YouTube</a>
</p>

<p align="center"><a href="https://static.heygen.ai/hyperframes-oss/site/studio-launch-nib-sf-audio.mp4"><picture><source type="image/avif" srcset="https://static.heygen.ai/hyperframes-oss/readme/2026-11/hero-studio-intro-26s-v3.avif"><img src="https://static.heygen.ai/hyperframes-oss/readme/2026-11/hero-studio-intro-v1.webp" width="800" alt="HyperFrames Studio, the AI video editor: ask for a launch video, get an editable project, then mark one word and the agent changes just that"></picture></a></p>

HyperFrames is HeyGen's AI video editor for people and agents. Describe a video, bring your own footage, or remake a video you love, and get a real project you can change down to the
