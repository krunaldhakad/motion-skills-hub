---
name: thednp-bezier-easing
description: "Use when working with thednp/bezier-easing (@thednp/bezier-easing) — TypeScript ESM-only cubic-bezier easing factory, named function cache, and built-in Penner easing presets for Three.js, GSAP, D3, Tween.js, and KUTE.js."
---

# thednp/bezier-easing

## Overview

TypeScript cubic-bezier easing function factory (`@thednp/bezier-easing`) built around Apple's UnitBezier algorithm. Returns a typed `(t: number) => number` function with a `name` property and built-in presets.

- **GitHub:** `https://github.com/thednp/bezier-easing`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/thednp__bezier-easing`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/thednp-bezier-easing`

## API & Entry Points (ESM-Only)

1. **Factory (`@thednp/bezier-easing`):**
   ```ts
   import BezierEasing, { version, type BezierEasingFunction } from "@thednp/bezier-easing";

   // Do NOT use `new` in v2+
   const easeCubicOut = BezierEasing(0.215, 0.61, 0.355, 1, "myCubicOut");
   const linear = BezierEasing(); // calling without params returns linear
   ```
   - Functions are **cached by `name`** (default name: `cubic-bezier(x1,y1,x2,y2)`). Supply unique names when defining distinct curves.
   - Overshoot `y1`/`y2` values (`1.275`, `-0.55`, etc.) are supported.
   - Browser IIFE global bundle is at `dist/index.js` (`window.BezierEasing(0.25, 0.1, 0.25, 1)`).

2. **Built-in Presets (`@thednp/bezier-easing/presets`):**
   ```ts
   import {
     linear, ease, easeIn, easeOut, easeInOut,
     bezierSinusoidalIn, bezierSinusoidalOut, bezierSinusoidalInOut,
     bezierQuadraticIn, bezierQuadraticOut, bezierQuadraticInOut,
     bezierCubicIn, bezierCubicOut, bezierCubicInOut,
     bezierQuarticIn, bezierQuarticOut, bezierQuarticInOut,
     bezierQuinticIn, bezierQuinticOut, bezierQuinticInOut,
     bezierExponentialIn, bezierExponentialOut, bezierExponentialInOut,
     bezierCircularIn, bezierCircularOut, bezierCircularInOut,
     bezierBackIn, bezierBackOut, bezierBackInOut
   } from "@thednp/bezier-easing/presets";
   ```

## Upgrading from v1.x

- Call `BezierEasing(...)` directly (no `new CubicBezier(...)`).
- `CubicBezier.version` moved to named export `version`.
- Internal curve sampling fields (`cx`, `bx`, `ax`, `sampleCurveX`, `solveCurveX`) are private in v2+.

## Local Development

Run from `/home/antigravity/motion-skills-hub/repos/thednp__bezier-easing` (uses Vite+ `vp` or npm scripts if configured):

```bash
npm test || vp test
```
