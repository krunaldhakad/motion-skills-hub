---
name: rekapi-js
description: "Use when working with jeremyckahn/rekapi — JavaScript keyframe animation timelines, Actor tracks, custom renderers, HTML DOM/CSS or 2D Canvas keyframe playback, and JSON timeline serialization."
---

# jeremyckahn/rekapi

## Overview

Renderer-agnostic JavaScript keyframe animation library exposing `Rekapi` timelines and `Actor` entities with bundled renderers (`DOMRenderer`, `CanvasRenderer`) and `shifty` easing support (named curves or `[x1, y1, x2, y2]` cubic-bezier arrays).

- **GitHub:** `https://github.com/jeremyckahn/rekapi`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/jeremyckahn__rekapi`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/rekapi-js`
- **Source Modules:** `src/main.js`, `src/rekapi.js`, `src/actor.js`, `src/keyframe-property.js`, `src/renderers/`

## Core API & Workflow

```javascript
import { Rekapi, Actor } from 'rekapi';

const rekapi = new Rekapi(document.body);
const actor = rekapi.addActor({
  context: document.getElementById('box')
});

actor
  .keyframe(0, { x: 0, y: 0 }, 'linear')
  .keyframe(1000, { x: 300, y: 120 }, 'easeOutQuad')
  .keyframe(2000, { x: 0, y: 0 }, [0.42, 0, 0.58, 1]);

rekapi.on('animationComplete', () => console.log('done'));
rekapi.play(); // or rekapi.play(1) for 1 loop, rekapi.pause(), rekapi.stop(), rekapi.update(ms)
```

### Key Concepts

- **`Rekapi` Timeline:** Manages actors, playback (`play`, `pause`, `stop`, `update`), events (`animationComplete`, `playStateChange`, `play`, `pause`, `stop`, `beforeUpdate`, `afterUpdate`), and JSON serialization (`exportTimeline()` / `importTimeline()`).
- **`Actor`:** Owns keyframe property tracks (`keyframe(ms, state, easing)`), custom `render(context, state)` callbacks, and `wait(ms)` / `moveKeyframe()` timeline manipulation.
- **Renderers (`src/renderers/`):** Bundled `DOMRenderer` (maps CSS/transform properties) and `CanvasRenderer`, plus custom `context` + `render(context, state)` support for headless/Node or WebGL rendering.

## Local Build & Tests

Run from `/home/antigravity/motion-skills-hub/repos/jeremyckahn__rekapi`:

```bash
npm run build   # Builds dist/rekapi.js
npm test        # Runs unit test suite
npm run doc     # Generates documentation in dist/doc
```
