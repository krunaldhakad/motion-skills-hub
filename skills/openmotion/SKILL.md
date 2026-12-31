---
name: openmotion
description: "Use when working with nexu-io/openmotion (motion-studio) \u2014 Open-source Claude Motion & CapCut alternative: turn reference videos into editable motion graphics with brand kit, 300+ Motion.md guides. Includes 431 skills such as add-byok-provider, desktop-client-dev, odui-apply, odui-build, odui-check, odui-dev."
---

# nexu-io/openmotion

## Overview

Open-source Claude Motion & CapCut alternative: turn reference videos into editable motion graphics with brand kit, 300+ Motion.md guides.

- **GitHub:** `https://github.com/nexu-io/openmotion`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/nexu-io__openmotion`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/openmotion`
- **Category:** `motion-studio`
- **Install Status:** `installed`

### Installed Manifests & Tooling

- Node (`package.json`): package `openmotion`, scripts: `predev, dev, studio:dev, start, worker:media, worker:render, catalog:sync, test, test:cloud, check, build:studio, build:tracking, build:observability, typecheck:studio, design:tokens`
- Node (`tracking/package.json`): package `@openmotion/tracking`, scripts: `none`
- Node (`desktop/package.json`): package `@openmotion/desktop`, scripts: `typecheck, icons, build, test, dev, pack:dir, pack:mac:arm64, pack:mac:x64, pack:mac:local, pack:win:x64`
- Node (`integrations/dsh/package.json`): package `openmotion-dsh-integration`, scripts: `start, build, typecheck, pack, test`
- Node (`integrations/dsh/plugin/package.json`): package `openmotion-dsh`, scripts: `none`
- Node (`packages/open-design-ui/package.json`): package `open-design-ui`, scripts: `build, prepack`
- Node (`packages/design-system/package.json`): package `@openmotion/design-system`, scripts: `dev, test`
- Node (`packages/observability/package.json`): package `@openmotion/observability`, scripts: `none`
- Node (`packages/motion-package/package.json`): package `@openmotion/motion-package`, scripts: `none`
- Node (`.github/maintainability/package.json`): package `openmotion-maintainability-checks`, scripts: `none`

### MCP Server Configuration

- `.mcp.json`:
```json
{
  "mcpServers": {
    "openmotion": {
      "type": "http",
      "url": "http://127.0.0.1:4173/mcp"
    }
  }
}
```

### Platform & Environment Notes

- openmotion root + tracking + plugins installed; desktop/ Electron wrapper skipped (requires git+ssh electron/node-gyp).

## Included Sub-Skills (431 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/openmotion/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/nexu-io__openmotion`).

Full searchable table of all 431 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `add-byok-provider` | `subskills/.agents/skills/add-byok-provider/skill.ref.md` | Add or maintain a built-in BYOK media provider in the OpenMotion repository, including official API research, credentials, model discovery,  |
| `desktop-client-dev` | `subskills/.agents/skills/desktop-client-dev/skill.ref.md` | Develop, extend, test and release the OpenMotion / OpenDesign Next cloud-first Electron desktop client, universal host bridge, local atomic  |
| `odui-apply` | `subskills/.agents/skills/odui-apply/skill.ref.md` | Apply an existing Open Design UI component in OpenMotion Studio. Use when wiring a shared control into a Studio feature, replacing a native  |
| `odui-build` | `subskills/.agents/skills/odui-build/skill.ref.md` | Create or evolve an Open Design UI component and its catalogue entry. Use when a designer or developer adds a control, changes its API, stat |
| `odui-check` | `subskills/.agents/skills/odui-check/skill.ref.md` | Audit Open Design UI usage and component contributions before review. Use when checking design tokens, component boundaries, native controls |
| `odui-dev` | `subskills/.agents/skills/odui-dev/skill.ref.md` | Run and use the local Open Design UI catalogue while designing or reviewing components. Use when a designer or developer needs live previews |
| `openmotion-onboarding` | `subskills/.codex-plugin/onboarding/skill.ref.md` | Guide cloud MCP login, open the template library, and show the welcome and three curated template preview cards; accept current-chat MCP act |
| `8-bit-orbit-video-template` | `subskills/library/design/skills/8-bit-orbit-video-template/skill.ref.md` | Hyperframes-based video template for retro pixel deck motion design. Use when users want a high-fidelity, multi-scene HTML-to-video composit |
| `ad-creative` | `subskills/library/design/skills/ad-creative/skill.ref.md` | Generate and iterate ad creative including headlines, descriptions, and primary text. Useful for paid social and search ad iteration. |
| `after-hours-editorial-template` | `subskills/library/design/skills/after-hours-editorial-template/skill.ref.md` | Luxury dark-editorial HyperFrames template for three-page cinematic storyboards, inspired by haute couture title cards and magazine chapter  |
| `agent-browser` | `subskills/library/design/skills/agent-browser/skill.ref.md` | Browser automation CLI for AI agents. Use when the user needs to inspect, test, or automate browser behavior: navigating pages, filling form |
| `ai-music-album` | `subskills/library/design/skills/ai-music-album/skill.ref.md` | Full-lifecycle AI music album production — concept, lyric drafting, track sequencing, and export. Useful for indie album experiments and bra |
| `algorithmic-art` | `subskills/library/design/skills/algorithmic-art/skill.ref.md` | Create generative art using p5.js with seeded randomness so every render is reproducible. Useful for procedural posters, motion-style stills |
| `animate` | `subskills/library/design/skills/animate/skill.ref.md` | Implement purposeful interface animations: easing, springs, interruption, exits, and reduced motion. Use on existing components or an accept |
| `apple-hig` | `subskills/library/design/skills/apple-hig/skill.ref.md` | Apple Human Interface Guidelines as 14 agent skills covering platforms, foundations, components, patterns, inputs, and technologies for iOS, |
| `article-magazine` | `subskills/library/design/skills/article-magazine/skill.ref.md` | Huashu / huashu-md-html-inspired magazine article layout for turning Markdown or notes into a polished long-form HTML essay. |
| `artifacts-builder` | `subskills/library/design/skills/artifacts-builder/skill.ref.md` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, |
| `brainstorming` | `subskills/library/design/skills/brainstorming/skill.ref.md` | Transform rough ideas into fully-formed designs through structured questioning and alternative exploration. Useful early in concept work. |
| `brand-extract` | `subskills/library/design/skills/brand-extract/skill.ref.md` | Extract a complete Brand Kit from a live website by driving the in-app browser. Use when a brand-extraction project opens with a site in the |
| `brand-guidelines` | `subskills/library/design/skills/brand-guidelines/skill.ref.md` | Apply Anthropic's official brand colors and typography to artifacts for consistent visual identity and professional design standards. A refe |
| `brandkit` | `subskills/library/design/skills/brandkit/skill.ref.md` | Premium brand-kit image generation skill for creating high-end brand-guidelines boards, logo systems, identity decks, and visual-world prese |
| `industrial-brutalist-ui` | `subskills/library/design/skills/brutalist-skill/skill.ref.md` | Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilit |
| `canvas-design` | `subskills/library/design/skills/canvas-design/skill.ref.md` | Create beautiful visual art in PNG and PDF documents using design philosophy and aesthetic principles for posters, illustrations, and static |
| `card-twitter` | `subskills/library/design/skills/card-twitter/skill.ref.md` | Twitter quote or data card designed to pair with a post. |
| `card-xiaohongshu` | `subskills/library/design/skills/card-xiaohongshu/skill.ref.md` | Xiaohongshu-style knowledge cards, arranged as a swipeable multi-card carousel. |
| `chat-motion-overlay` | `subskills/library/design/skills/chat-motion-overlay/skill.ref.md` | Generate configurable chat motion overlays from a transcript or screenshot, including plain bubble scenes, app-style chat containers, option |
| `color-expert` | `subskills/library/design/skills/color-expert/skill.ref.md` | Color science expert skill with 286K words of reference material covering OKLCH/OKLAB, palette generation, accessibility/contrast, color nam |
| `competitive-ads-extractor` | `subskills/library/design/skills/competitive-ads-extractor/skill.ref.md` | Extract and analyze competitors' ads from ad libraries to understand messaging and creative approaches that resonate. |
| `copywriting` | `subskills/library/design/skills/copywriting/skill.ref.md` | Write and rewrite marketing copy for landing pages, homepages, and ads. Useful as a copy chief partner during launches. |
| `creative-director` | `subskills/library/design/skills/creative-director/skill.ref.md` | AI creative director with recursive self-assessment: 20+ methodologies (SIT, TRIZ, Bisociation, SCAMPER, Synectics), 3-axis evaluation calib |
| `d3-visualization` | `subskills/library/design/skills/d3-visualization/skill.ref.md` | Teaches the agent to produce D3 charts and interactive data visualizations. A comprehensive D3.js skill with examples across chart types and |
| `data-report` | `subskills/library/design/skills/data-report/skill.ref.md` | Turns CSV, Excel, or JSON data into a polished visual report page. |
| `deck-guizang-editorial` | `subskills/library/design/skills/deck-guizang-editorial/skill.ref.md` | Editorial magazine meets e-ink: 10 layouts and 5 palettes (Ink, Indigo Porcelain, Forest Ink, Kraft Paper, Dune). |
| `deck-open-slide-canvas` | `subskills/library/design/skills/deck-open-slide-canvas/skill.ref.md` | Locked 1920x1080 canvas deck with React component-level free composition, not bound to a fixed template. |
| `deck-swiss-international` | `subskills/library/design/skills/deck-swiss-international/skill.ref.md` | 16-column grid, one saturated accent, and 22 locked layouts (Klein Blue, Lemon, Mint, Safety Orange). |
| `design-brief` | `subskills/library/design/skills/design-brief/skill.ref.md` | Parse a structured design brief written in I-Lang protocol format into a concrete design spec. Eliminates ambiguity from vague requests like |
| `design-consultation` | `subskills/library/design/skills/design-consultation/skill.ref.md` | Build a complete design system from scratch with creative risks and realistic product mockups. Useful for kickoff workshops and brand-from-z |
| `design-md` | `subskills/library/design/skills/design-md/skill.ref.md` | Create and manage DESIGN.md files. Useful for capturing design direction, tokens, and visual rules in a single source of truth. |
| `design-review` | `subskills/library/design/skills/design-review/skill.ref.md` | Designer Who Codes: visual audit then fixes with atomic commits and before/after screenshots. Useful for tightening shipped UI before launch |
| `digits-fintech-swiss-template` | `subskills/library/design/skills/digits-fintech-swiss-template/skill.ref.md` | Swiss-grid fintech deck template in black / warm paper / neon-lime contrast. Use when users ask for premium data-story slides with strict mo |

*...and 391 more sub-skills listed in `references/ALL_SUBSKILLS.md`.*

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/nexu-io__openmotion/README.md`.

<p align="center"><img src="docs/readme/openmotion-logo.svg" width="420" alt="OpenMotion"></p>

<p align="center"><strong>The open-source Claude Motion &amp; CapCut alternative</strong></p>

> [!TIP]
> **☁️ No Node.js, FFmpeg, or API keys needed — use [OpenMotion on OpenDesign Cloud](https://open-design.ai/studio/motion?utm_source=github&utm_medium=referral&utm_campaign=repo_to_cloud&utm_content=openmotion_top_en) directly in your browser.**
> Remix reference videos, apply your brand kit, and export ready-to-post MP4s in minutes. **[Launch Motion Studio →](https://open-design.ai/studio/motion?utm_source=github&utm_medium=referral&utm_campaign=repo_to_cloud&utm_content=openmotion_top_en)**

<p align="center">
  <picture>
    <source type="image/webp" srcset="docs/readme/capcut-claude-motion-cover.webp">
    <source media="(max-width: 600px)" srcset="https://releases.open-design.ai/open-motion/media/sha256/730e1d6235820d39ba8adde42810d1165377992136a3b20290ad5d504abb527b.jpg">
    <img src="https://releases.open-design.ai/open-motion/media/sha256/730e1d6235820d39ba8adde42810d1165377992136a3b20290ad5d504abb527b.jpg" width="100%" alt="OpenMotion — the open-source Claude Motion and CapCut alternative. Dan Martell’s original and an OpenMotion remake with Riya appear beside each other above the editable Studio timeline.">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/nexu-io/openmotion"><img src="docs/readme/badges/stars.svg" alt="GitHub Stars · 9.5k (2026-11-09)"></a>
  <a href="package.json"><img src="docs/readme/badges/node.svg" alt="Node.js 22.18+"></a>
  <a href="LICENSE"><img src="docs/readme/badges/license.svg" alt="Apache 2.0 license"></a>
  <a href="https://github.com/nexu-io/open-design"><img src="docs/readme/badges/built-by-opendesign.svg" alt="Built by OpenDesign"></a>
</p>

<p align="center">
  <a href="https://open-design.ai/motion/"><img src="docs/readme/badges/website.svg" alt="OpenMotion website" /></a>
  <a href="https://go.open-design.ai/?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=openmotion&amp;utm_content=readme_en"><img src="docs/readme/badges/opendesign-go.svg" alt="OpenDesign Go model subscriptions" /></a>
  <a href="https://discord.com/invite/M7NnHS9gNa"><img src="docs/readme/badges/discord.svg" alt="Join the OpenMotion Discord" /></a>
  <a href="https://applink.feishu.cn/client/chat/chatter/add_by_link?link_token=693u7bdb-f9f2-42b3-8622-03c0ce94e9c2"><img src="docs/readme/badges/feishu.svg" alt="Join the OpenMotion Feishu group" /></a>
  <a href="https://x.com/OpenDesignHQ"><img src="docs/readme/badges/x-opendesignhq.svg" alt="OpenDesign on X (@OpenDesignHQ)" /></a>
  <a href="https://x.com/OpenDesignDevs"><img src="docs/readme/badges/x-opendesigndevs.svg" alt="OpenDesign Developers on X (@OpenDesignDevs)" /></a>
  <a href="https://www.youtube.com/channel/UChtshixMhvtgBWzoD9R_Qfg"><img src="docs/readme/badges/youtube.svg" alt="OpenDesign on YouTube" /></a>
</p>

<p align="center"><a href="#desktop-app">Desktop app</a> · <a href="#quick-start">Install</a> · <a href="#agent-wall">Agents</a> · <a href="#showcase">Use cases &amp; remakes</a> · <a href="#features">Why OpenMotion</a> · <a href="#technical-guide">Setup & architecture</a> · <a href="#community">Community</a></p>

<div align="center">

**English** · [简体中文](docs/README.zh-CN.md) · [日本語](docs/README.ja.md)

</div>

# OpenMotion

OpenMotion is a **full-stack agentic video** studio and an **open-source alternative to Claude Mot
