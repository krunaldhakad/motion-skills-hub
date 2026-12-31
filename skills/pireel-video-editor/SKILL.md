---
name: pireel-video-editor
description: "Use when working with pireel/pireel — embedding or running the open-source AI video editor workbench (canvas, timeline, captions, rough cuts, B-roll, SFX, MP4 export, Premiere/DaVinci XML export, and MCP bridge)."
---

# pireel/pireel

## Overview

Open-source React/TypeScript AI video editor workbench (`@pireel/studio-ui`, `@pireel/studio-engine`, `@pireel/studio-kit`, `@pireel/ui`) with canvas editing, timeline, transcript/captions, editing-skill flags, MP4 export, Premiere Pro XML (`xmeml`), DaVinci Resolve (`fcpxml`), SRT export, and external agent connection via `bridgeUrl`.

- **GitHub:** `https://github.com/pireel/pireel`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/pireel__pireel`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/pireel-video-editor`

## Running & Embedding

### Run Local Workbench (`apps/studio-oss`)

From `/home/antigravity/motion-skills-hub/repos/pireel__pireel`:

```bash
pnpm dev
```

### Embed `<PireelEditor />` in React

```tsx
import { PireelEditor } from '@pireel/studio-ui/editor';
import { unavailableProviders } from '@pireel/studio-engine/providers';

const providers = {
  ...unavailableProviders(),
  chatEndpoint: '/api/editor/chat',
  request: (input: RequestInfo | URL, init?: RequestInit) => fetch(input, init),
};

export function EditorPage() {
  return <PireelEditor projectId="local" locale="en" providers={providers} className="h-screen w-full" />;
}
```

Load Tailwind v4 plus `@pireel/ui/theme.css` and `@pireel/studio-ui/studio.css`. Pass `bridgeUrl` to connect an external agent over MCP.

## Key Engine Modules (`packages/studio-engine/src/`)

- **Editing Skill Switches (`editing-skills.ts`):** `cover`, `graphics`, `captions`, `rough-cut`, `voice-cleanup`, `b-roll`, `sound` (`BRAND_EDITING_SKILL_IDS`, `OPT_IN_EDITING_SKILL_IDS`).
- **NLE Exports (`nle-export/`):** `fcpxml.ts` (DaVinci/Final Cut), `xmeml.ts` (Premiere Pro), `srt.ts`, `timeline.ts`.
- **External Self-Hosted Assets:** Configure `setWebFontBase(base)` (`font-library`), `setSfxPackBase(base)` (`sfx-library`), and `setMatteAssetBase(base)` (`@pireel/studio-ui/matte-assets` for ONNX/RVM/DeepFilterNet3).
- **Caption & Transition Engines:** `caption-animations.ts`, `caption-presets.ts`, `transition-gl.ts`, `loudness-lufs.ts`, `whiteboard-workflow.ts`.
