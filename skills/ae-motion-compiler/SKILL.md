---
name: ae-motion-compiler
description: "Use when working with Volumetenrectify/ae-motion-compiler — procedural After Effects CC 2024+ keyframe automation, expression builders, layer management, and ExtendScript batch render workflows."
---

# Volumetenrectify/ae-motion-compiler

## Overview

Documentation and reference specification for `ae-motion-compiler` (v2.4.2), a procedural motion-graphics automation framework targeting Adobe After Effects CC 2024+ on macOS and Windows. Automates keyframe generation, expression templates (`wiggle`, etc.), multi-layer stagger/batching (`slide`, `scale`, `rotate`, `color`, `morph`, `stagger`, `bounce`, `wave`), and render queue automation.

- **GitHub:** `https://github.com/Volumetenrectify/ae-motion-compiler`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/Volumetenrectify__ae-motion-compiler`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/ae-motion-compiler`
- **Platform & Repo Note:** The cloned repository contains documentation and landing page (`README.md`, `index.html`). Executing After Effects `.jsx` ExtendScript panels requires Adobe After Effects CC 2024+ on Windows or macOS (not runnable natively on headless Linux).

## Core Workflow & Config Patterns (From `README.md`)

1. **YAML Config Schema:**
   - `core`: `version`, `auto_update`, `undo_groups`
   - `keyframes`: `default_easing` (`ease-in-out`), `keyframe_spacing` (`uniform`), `auto_bezier`, `preserve_velocity`
   - `expressions`: `validation`, `error_reporting`, `performance_mode` (`balanced`)
   - `layers`: `batch_limit` (`500`), `hierarchy_preserve`, `naming_convention` (`kebab-case`)
   - `render`: `queue_management`, `output_format` (`mp4`), `render_settings` (`high-quality`)

2. **Conceptual API Patterns:**
   - **Keyframe Generation:** `animationEngine.generateKeyframes({ layer, property, startValue, endValue, duration, easing })`
   - **Expression Builder:** `expressionBuilder.create({ type: "wiggle", frequency: 2, amplitude: 10, apply_to: "rotation" })`
   - **Batch Stagger Animator:** `batchAnimator.apply({ layers: ["all"], template: "slide", offset: 100, duration: 2000, stagger: true })`

## Linux Alternative Inside This Hub

When targeting programmatic motion graphics and MP4 rendering on headless Linux without After Effects, combine this spec with:
- `charlie947-motion-graphics-skills`
- `openmotion` / `hyperframes` / `claude-remotion-skill`
- `mattypark-motion-graphics-skill`
