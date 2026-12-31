---
name: iksound-downloader
description: "Use when working with erwtj/IkSound — inspecting, running, or customizing the Vue web app that previews Epidemic Sound tracks (for non-commercial preview listening only; commercial use requires an Epidemic Sound license)."
---

# erwtj/IkSound

## Overview

Vue 3 + Vite web application (`iksound-vue/`) plus static site assets (`IkSound/`) that queries open Epidemic Sound preview endpoints via a configurable CORS proxy (`corsSetting.js`) so tracks can be previewed locally.

- **GitHub:** `https://github.com/erwtj/IkSound`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/erwtj__IkSound`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/iksound-downloader`

## Important Licensing Notice

Per `README.md`, files fetched via Epidemic Sound preview endpoints are **low-quality preview versions with NO commercial or project license**. Do not use preview downloads in published or monetized projects; use CC0/royalty-free audio (`free-sfx-library`, `earshot-sfx`, `free-for-creators`) or a paid Epidemic Sound subscription for shipped assets.

## Project Structure & Commands

- Vue source: `/home/antigravity/motion-skills-hub/repos/erwtj__IkSound/iksound-vue/`
  - `src/api.js` — Axios client reading `import.meta.env.VITE_EPIDEMIC_URL` and routing through `corsSetting.js`
  - `src/player.js`, `src/tags.js`, `src/pages/`, `src/components/`, `src/router.js`

```bash
cd /home/antigravity/motion-skills-hub/repos/erwtj__IkSound/iksound-vue
npm run dev     # Start Vue dev server
npm run build   # Build production static bundle
```
