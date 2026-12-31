---
name: voltagent-claude-code-skills
description: "Use when working with VoltAgent/claude-code-skills — browsing or locating 1,000+ official team and community Agent Skills (Remotion, GSAP, Figma, Vercel, Anthropic, Google, Cloudflare, Firebase, Flutter, security, testing) from the local catalog."
---

# VoltAgent/claude-code-skills

## Overview

Master curated directory (`README.md`, 2,200+ lines) indexing 1,000+ official Agent Skills maintained by engineering teams and the open-source community. Note: this repository is an index/catalog with external links to each skill's source repository rather than hosting all skill bodies directly inside the repo.

- **GitHub:** `https://github.com/VoltAgent/claude-code-skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/VoltAgent__claude-code-skills`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/voltagent-claude-code-skills`

## Key Sections Inside `README.md`

- **Official Claude (Anthropic) Skills:** `docx`, `pptx`, `xlsx`, `pdf`, `algorithmic-art`, `canvas-design`, `frontend-design`, `slack-gif-creator`, `mcp-builder`, `webapp-testing`, `skill-creator` (many also mirrored locally in `composio-awesome-claude-skills`!).
- **Motion & Frontend Teams:** **Remotion**, **GSAP (GreenSock)**, **Figma**, **Vercel**, **Google Labs (Stitch)**, **Addy Osmani (Web Quality)**, **Flutter**, **Expo**, **Angular**.
- **AI, Media & Infrastructure:** **Google Gemini**, **fal.ai**, **Replicate**, **Hugging Face**, **MiniMax**, **OpenAI**, **Browserbase**, **Firecrawl**, **Supabase**, **Neon**, **Cloudflare**, **Netlify**, **Firebase**, **Auth0**, **Stripe**, **Sentry**, **Trail of Bits**, **TestMu AI**.

## Searching & Adding Skills From This Index

1. Search the local catalog directly:
   ```bash
   rg -i "remotion|gsap|three|webgl|canvas|animation" \
     /home/antigravity/motion-skills-hub/repos/VoltAgent__claude-code-skills/README.md
   ```
2. To install any discovered GitHub skill repository directly into this same unified hub folder:
   ```bash
   motion-hub add <owner/repo> --category <category> --note "<description>"
   ```
