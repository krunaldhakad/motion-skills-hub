---
name: free-for-creators
description: "Use when working with skyzhao1223/free-for-creators — searching license-checked, monetization-verified free music, SFX, stock footage, stock photos, fonts, icons, palettes, LUTs, mockups, and 3D assets."
---

# skyzhao1223/free-for-creators

## Overview

Curated, weekly link-checked directory of creator assets where every single resource records **License**, **Attribution requirement**, **Monetization safety**, and **Sign-up requirement** across 11 categories, stored both as Markdown (`README.md`) and structured JSON files in `data/`.

- **GitHub:** `https://github.com/skyzhao1223/free-for-creators`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/skyzhao1223__free-for-creators`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/free-for-creators`

## Structured JSON Data (`data/`)

Query local JSON directly with `jq` or Python instead of scraping websites:
- `data/music.json` — 24 royalty-free & CC music libraries (e.g. FreePD, Incompetech, Mixkit, Scott Buckley, Pixabay, StreamBeats)
- `data/sound-effects.json` — 20 SFX packs/libraries (Freesound, Kenney Audio CC0, Sonniss GDC, Mixkit, SFXMint, 99Sounds)
- `data/stock-footage.json` — 19 free HD/4K/public-domain video sources (Pexels, Pixabay, Mixkit, NASA, Prelinger)
- `data/stock-photos.json` — 33 stock & museum public-domain photo archives (Unsplash, Pexels, Smithsonian, Met, Rawpixel)
- `data/fonts.json` — 21 commercial-free font families including CJK
- `data/graphics-icons.json` — 52 vector, icon, and illustration sources
- `data/colors.json` — 7 palette and gradient tools
- `data/video-production.json` — 12 LUTs, transitions, and NLE template sites
- `data/mockups-templates.json` — 12 mockup and social template libraries
- `data/3d-assets.json` — 33 3D models, HDRIs, PBR textures, and game packs
- `data/search-engines.json` — 9 CC/open media meta-search engines

## Quick Search Command

```bash
jq '.[] | select(.monetization == "allowed" or (.monetization // "" | test("allowed|💚"; "i")))' \
  /home/antigravity/motion-skills-hub/repos/skyzhao1223__free-for-creators/data/sound-effects.json | head -n 60
```

## Notes

- Always verify the current license terms on the destination site before publishing monetized or client work.
- Also pair locally with `/home/antigravity/motion-skills-hub/repos/Robj1925__free-sfx-library` (7,863 offline CC0/public-domain `.wav`/`.mp3` files already cloned on disk!).
