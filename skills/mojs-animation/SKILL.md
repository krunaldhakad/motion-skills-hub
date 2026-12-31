---
name: mojs-animation
description: "Use when working with mojs/mojs (@mojs/core) — declarative web motion graphics with Shape, ShapeSwirl, Burst, Html, Stagger, Spriter, MotionPath, Tween, and Timeline."
---

# mojs/mojs

## Overview

Fast, retina-ready declarative JavaScript motion graphics toolbelt (`@mojs/core`) providing built-in geometric/particle primitives (`Shape`, `ShapeSwirl`, `Burst`, `Html`, `MotionPath`, `Spriter`, `stagger`) and composable `Timeline` / `Tween` orchestration.

- **GitHub:** `https://github.com/mojs/mojs`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/mojs__mojs`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/mojs-animation`
- **Source Modules:** `src/mojs.babel.js`, `src/shape.babel.js`, `src/shape-swirl.babel.js`, `src/burst.babel.js`, `src/html.babel.js`, `src/motion-path.coffee`, `src/stagger.babel.js`, `src/spriter.babel.js`, `src/tween/`

## Core Primitives & API

```javascript
import mojs from '@mojs/core';

// 1. Burst particle explosion
const burst = new mojs.Burst({
  radius:   { 0: 100 },
  count:    10,
  children: {
    shape:        'polygon',
    points:       5,
    fill:         { 'cyan': 'yellow' },
    radius:       20,
    rotate:       { 360: 0 },
    duration:     1200,
    delay:        'stagger(0, 40)'
  }
});

// 2. Shape / ShapeSwirl with delta syntax { start: end }
const circle = new mojs.Shape({
  shape:        'circle',
  scale:        { 0: 1.5 },
  stroke:       '#FF69B4',
  strokeWidth:  { 10: 0 },
  fill:         'none',
  duration:     800,
  easing:       'cubic.out'
});

// 3. Html DOM element animation
const card = new mojs.Html({
  el:       '#card',
  x:        { [-100]: 0 },
  opacity:  { 0: 1 },
  duration: 600
});

// 4. Timeline sequencing
const timeline = new mojs.Timeline({ repeat: 0 })
  .add(circle, burst)
  .append(card);

timeline.play();
```

### Key Features

- **Delta Objects:** `{ from: to }` animates any numeric, color, or unit property smoothly.
- **Built-in Shapes:** `circle`, `rect`, `polygon`, `line`, `cross`, `equal`, `zigzag`, `curve` (plus `mojs.addShape()` for custom SVG shapes).
- **Tools & Modifiers:** `mojs.stagger(...)`, `mojs.easing` (cubic, quad, sin, back, elastic, bounce, bezier, path), `mojs.MotionPath` (SVG path following), `mojs.Spriter` (frame-by-frame sprite playback).

## Local Scripts

Run from `/home/antigravity/motion-skills-hub/repos/mojs__mojs`:

```bash
npm test
npm run build
```
