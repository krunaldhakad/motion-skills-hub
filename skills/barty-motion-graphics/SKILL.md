---
name: barty-motion-graphics
description: "Use when working with Barty-Bart/motion-graphics (motion-graphics) \u2014 Motion-graphics skills for Claude Code and Codex. Includes 6 skills such as explainer-default, explainer-engaging, explainer-high-energy, motion-broll, object-separation, sound-effects."
---

# Barty-Bart/motion-graphics

## Overview

Motion-graphics skills for Claude Code and Codex.

- **GitHub:** `https://github.com/Barty-Bart/motion-graphics`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/Barty-Bart__motion-graphics`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/barty-motion-graphics`
- **Category:** `motion-graphics`
- **Install Status:** `skills-ready`

## Included Sub-Skills (6 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/barty-motion-graphics/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/Barty-Bart__motion-graphics`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `explainer-default` | `subskills/skills/explainer-default/skill.ref.md` | Make a clean 45–90 second product demo video for any software product, rendered from code to MP4 with music. Airy light canvas, short centre |
| `explainer-engaging` | `subskills/skills/explainer-engaging/skill.ref.md` | Make a 10–30 second continuous-shot explainer for any product, rendered from code to MP4 with sound. One hero element (a ball, a cursor, a f |
| `explainer-high-energy` | `subskills/skills/explainer-high-energy/skill.ref.md` | Make a 12–20 second high-energy motion-graphics promo for any product, rendered from code to MP4 with synthesised music. Fast beat-locked sc |
| `motion-broll` | `subskills/skills/motion-broll/skill.ref.md` | Turn a talking-head video and its transcript into motion-graphic B-roll timed to the speaker's words, in a continuous one-shape style (one e |
| `object-separation` | `subskills/skills/object-separation/skill.ref.md` | Separate a person, product or hand from the background in a video, on the user's own computer with SAM 2. Scans the machine first to pick th |
| `sound-effects` | `subskills/skills/sound-effects/skill.ref.md` | Add a measured sound pass to a motion-graphics video made with Claude Code (HyperFrames, Remotion, GSAP, Claude Motion or the motion-broll s |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/Barty-Bart__motion-graphics/README.md`.

# motion-graphics

Free video-editing skills for Claude Code. Each skill does one job.

## Skills

| Skill | What it does |
|---|---|
| [`motion-broll`](skills/motion-broll/README.md) | Give it a video and a transcript and it makes motion-graphic B-roll timed to your words. |
| [`object-separation`](skills/object-separation/README.md) | Separates a person, product or hand from the background in a video, on your own computer. |
| [`explainer-high-energy`](skills/explainer-high-energy/README.md) | A 12–20 s hype promo for any product: beat-locked kinetic type and shape transitions. |
| [`explainer-default`](skills/explainer-default/README.md) | A clean 45–90 s product demo: your product's UI rebuilt and filmed up close while it's used. |
| [`explainer-engaging`](skills/explainer-engaging/README.md) | A 10–30 s one-take story: one element travels through your product's workflow. |
| [`sound-effects`](skills/sound-effects/README.md) | Adds real sound effects timed to the beat and measured, so it doesn't sound like cheap beeps. |

> **Want the full course?** I teach my entire AI video editing process step by step in my community: **[Join Bart's AI Workshop on Skool](https://www.skool.com/barts-ai-workshop-4507/about)**

## Install

```
npx skills add Barty-Bart/motion-graphics
```

Pick the skills you want. It works in Claude Code and other agents that read skills. Or copy a skill's folder from `skills/` into `.claude/skills/`.

## Examples

### motion-broll

<p align="center"><img src="docs/demo-cutaway.gif" width="80%" alt="Motion B-roll cutaway timed to speech"></p>

[Full guide →](skills/motion-broll/README.md)

### object-separation

<p align="center"><img src="docs/object-separation.gif" width="80%" alt="Original footage beside the same footage with the speaker separated onto a new background"></p>

[Full guide →](skills/object-separation/README.md)

### explainer-high-energy

<p align="center"><img src="docs/explainer-high-energy.gif" width="80%" alt="A brief turning into a hype promo"></p>

[Full guide →](skills/explainer-high-energy/README.md)

### explainer-default

<p align="center"><img src="docs/explainer-default.gif" width="80%" alt="A brief turning into a clean product demo"></p>

[Full guide →](skills/explainer-default/README.md)

### explainer-engaging

<p align="center"><img src="docs/explainer-engaging.gif" width="80%" alt="A brief turning into a one-take product story"></p>

[Full guide →](skills/explainer-engaging/README.md)

### sound-effects

<p align="center"><img src="docs/sound-effects.gif" width="80%" alt="A silent clip, then the same clip with sound effects"></p>

[Full guide →](skills/sound-effects/README.md)

## Licence

MIT. Geist fonts: SIL Open Font License. Icon paths adapted from Lucide (ISC). Sound effects in `skills/sound-effects/sfx/`: CC0 1.0 (see that skill's [`LICENSES.md`](skills/sound-effects/LICENSES.md)). Sound-pass method by Vox ([@Voxyz_ai](https://x.com/Voxyz_ai/status/2109358372873183564)); full credits are in each skill's README.
