---
name: blender-procedural-animation
description: "Use when working with remi-kailli/blender-procedural-animation-skill (3d-blender) \u2014 Agent skills to direct, animate, review and deliver short 3D films in Blender through Python, with a multi-agent quality pipeline (golden poses, 12 principles, hands, contacts). Includes 13 skills such as procedural-blender-animation, three-d-body-animation, three-d-character-modeling, three-d-face-modeling, three-d-finishing, three-d-hands-contacts."
---

# remi-kailli/blender-procedural-animation-skill

## Overview

Agent skills to direct, animate, review and deliver short 3D films in Blender through Python, with a multi-agent quality pipeline (golden poses, 12 principles, hands, contacts).

- **GitHub:** `https://github.com/remi-kailli/blender-procedural-animation-skill`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/remi-kailli__blender-procedural-animation-skill`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/blender-procedural-animation`
- **Category:** `3d-blender`
- **Install Status:** `skills-ready`

## Included Sub-Skills (13 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/blender-procedural-animation/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/remi-kailli__blender-procedural-animation-skill`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `procedural-blender-animation` | `subskills/skills/procedural-blender-animation/skill.ref.md` | Use when producing 3D animation. Brief, preview, verify. |
| `three-d-body-animation` | `subskills/skills/three-d-body-animation/skill.ref.md` | Use when animating body action and performance. |
| `three-d-character-modeling` | `subskills/skills/three-d-character-modeling/skill.ref.md` | Use when modeling a full 3D character. Sheets to handoff. |
| `three-d-face-modeling` | `subskills/skills/three-d-face-modeling/skill.ref.md` | Use when modeling a stylized 3D face. Smooth, gate, act. |
| `three-d-finishing` | `subskills/skills/three-d-finishing/skill.ref.md` | Use when finishing 3D films. Edit, mix, deliver. |
| `three-d-hands-contacts` | `subskills/skills/three-d-hands-contacts/skill.ref.md` | Use when animating hands, grips and surface contacts. |
| `three-d-lookdev` | `subskills/skills/three-d-lookdev/skill.ref.md` | Use when developing 3D materials, light and render look. |
| `three-d-mise-en-scene` | `subskills/skills/three-d-mise-en-scene/skill.ref.md` | Use when directing camera, cuts, timing. Measure, audit. |
| `three-d-modeling` | `subskills/skills/three-d-modeling/skill.ref.md` | Use when building 3D meshes for a defined use. |
| `three-d-motion-principles` | `subskills/skills/three-d-motion-principles/skill.ref.md` | Use when a motion feels wrong. Doubt, sheet, before/after. |
| `three-d-quality-review` | `subskills/skills/three-d-quality-review/skill.ref.md` | Use when reviewing 3D work. Inspect, evidence, gate. |
| `three-d-rigging` | `subskills/skills/three-d-rigging/skill.ref.md` | Use when building or validating animation rigs. |
| `three-d-staging` | `subskills/skills/three-d-staging/skill.ref.md` | Use when designing 3D story, staging and cameras. |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/remi-kailli__blender-procedural-animation-skill/README.md`.

# Blender Procedural Animation Skill

**Agent skills that let an LLM agent direct, build, animate, review and deliver short 3D films in Blender, entirely through Python: no GUI, no keyframing by hand.**

Give it a brief and references (and a voice line for a character). A small team of agents shares a rough mock-up of the scene, then each one owns a component from shape to motion, while others handle directing, lighting and titles. The hardest moment is proven at final quality before the rest of the film is built. Four productions are shown here: a cartoon series for children, a character film for a brand mascot, a photoreal product commercial, and a clockwork bird that turns into a living one.

<p align="center">
  <a href="https://www.youtube.com/shorts/sXWUyX5rsxw"><img src="media/lolo_preview.gif" alt="Lolo Capi & Tuki: an alarm clock rings on the capybara's head and his friends panic, from a 71 s cartoon episode" width="300"></a>
</p>

<p align="center"><b><a href="https://www.youtube.com/shorts/sXWUyX5rsxw">▶ Watch a full episode of Lolo Capi & Tuki (71 s, vertical, English voices, on YouTube)</a></b></p>

<p align="center">
  <img src="media/octet_preview.gif" alt="Octet, the Kailli mascot: 30 s character film produced with this suite" width="600">
</p>

<p align="center"><b><a href="media/octet_final.mp4">▶ Watch the Octet film (30 s, 1080p, French voice)</a></b><br>Made with <b>Claude Opus 5.6</b></p>

<p align="center">
  <img src="media/noir_braise_preview.gif" alt="Noir Braise: 10 s photoreal burger commercial produced with this suite" width="600">
</p>

<p align="center"><b><a href="media/noir_braise_ad.mp4">▶ Watch the Noir Braise commercial (10 s, 1080p, silent)</a></b><br>Made with <b>Claude Opus 5.6</b></p>

<p align="center">
  <img src="media/colibri_preview.gif" alt="Colibri: 12 s short in which a clockwork hummingbird grows real feathers and takes off, produced with this suite" width="600">
</p>

<p align="center"><b><a href="media/colibri_film.mp4">▶ Watch the Colibri short (12 s, 1080p, silent)</a></b><br>Made with <b>Claude Opus 5.6</b></p>

---

## Contents

- [What it is](#what-it-is)
- [Results: the Lolo Capi & Tuki series](#results-the-lolo-capi--tuki-series)
- [Results: the Noir Braise commercial](#results-the-noir-braise-commercial)
- [Results: the Colibri film](#results-the-colibri-film)
- [Results: the Octet film](#results-the-octet-film)
- [How it works](#how-it-works)
- [The agent workflow](#the-agent-workflow)
- [Example: the first Octet short, step by step](#example-the-first-octet-short-step-by-step)
- [Quality bar: golden poses and the 12 principles](#quality-bar-golden-poses-and-the-12-principles)
- [Limitations](#limitations)
- [Visual quality contract, gates and checks](#visual-quality-contract-gates-and-checks)
- [Installation](#installation)
- [Repository layout](#repository-layout)
- [Versions](#versions)
- [License](#license)

---

## What it is

This repository holds a family of **agent skills**: Markdown playbooks (`SKILL.md` plus references, templates and scripts) that an LLM agent loads when a task matches. They were written for [Hermes Agent](https://hermes-agent.nousresearch.com/), and the format is the open `SKILL.md` convention, so they also work with other skill-aware agents such as Claude Code.

| Skill | Role |
|---|---|
| [`procedural-blender-animation`](skills/procedural-blender-animation) | **Pilot.** The production frame: short intake, tool check, six gates, one owner per compo
