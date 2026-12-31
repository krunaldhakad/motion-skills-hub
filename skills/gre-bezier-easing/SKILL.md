---
name: gre-bezier-easing
description: "Use when working with gre/bezier-easing — implementing CSS cubic-bezier(x1, y1, x2, y2) timing functions in JavaScript with high-precision Newton-Raphson and binary subdivision lookup."
---

# gre/bezier-easing

## Overview

Lightweight MIT-licensed JavaScript library implementing CSS `cubic-bezier(P1.x, P1.y, P2.x, P2.y)` easing functions using sample table precomputation, Newton-Raphson iteration, and binary subdivision fallback. Used inside React Native, Motion, Popmotion, lottie-web, Velocity.js, and Cytoscape.js.

- **GitHub:** `https://github.com/gre/bezier-easing`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/gre__bezier-easing`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/gre-bezier-easing`
- **Core Source:** `/home/antigravity/motion-skills-hub/repos/gre__bezier-easing/src/index.js`

## Usage Pattern

```javascript
import BezierEasing from 'bezier-easing';

// Equivalent to CSS: transition-timing-function: cubic-bezier(0.42, 0, 0.58, 1)
const easeInOut = BezierEasing(0.42, 0, 0.58, 1);

console.log(easeInOut(0.0)); // 0.0
console.log(easeInOut(0.5)); // 0.5
console.log(easeInOut(1.0)); // 1.0
```

### Parameter Rules

- `BezierEasing(mX1, mY1, mX2, mY2)`: `mX1` and `mX2` MUST be in `[0, 1]` (throws an error otherwise, matching CSS Easing specification).
- `mY1` and `mY2` can exceed `[0, 1]` for anticipation/overshoot back-easing curves (e.g. `BezierEasing(0.68, -0.55, 0.265, 1.55)`).
- Inputs `x` outside `[0, 1]` clamp cleanly to `0` or `1` (note: linear shortcut when `mX1 === mY1 && mX2 === mY2`).

## Local Verification & Benchmarks

Run from `/home/antigravity/motion-skills-hub/repos/gre__bezier-easing`:

```bash
npm test
npm run benchmark
```

## Common Pitfalls

- Do not pass `x1` or `x2` outside `[0, 1]`; CSS cubic-bezier requires monotonic `X(t)` so `t` can be inverted uniquely.
- Pre-instantiate `BezierEasing(...)` outside animation frame loops so the 11-element spline sample array (`Float32Array`) is computed once rather than per frame.
