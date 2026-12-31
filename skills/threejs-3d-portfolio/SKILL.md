---
name: threejs-3d-portfolio
description: "Use when working with Naresh-Khatri/3d-portfolio — building or customizing an interactive 3D developer portfolio with Next.js 16, React 19, TypeScript, GSAP, Framer Motion, Three.js / React Three Fiber, and Chibi3D interactive keyboard keycaps."
---

# Naresh-Khatri/3d-portfolio

## Overview

Interactive 3D developer portfolio featuring a programmatically generated 3D keyboard where each keycap represents a skill, paired with GSAP + Framer Motion scroll/reveal animations, particle background, light/dark themes, and optional realtime multiplayer cursor/chat integration.

- **GitHub:** `https://github.com/Naresh-Khatri/3d-portfolio`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/Naresh-Khatri__3d-portfolio`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/threejs-3d-portfolio`
- **Stack:** Next.js 16.2, React 19.2, TypeScript, Tailwind CSS, Shadcn UI, GSAP, Framer Motion, `@chibi3d/runtime`, Three.js, React Three Fiber, Lenis, Zod, Resend.

## Setup & Commands

Run from `/home/antigravity/motion-skills-hub/repos/Naresh-Khatri__3d-portfolio`:

```bash
cp .env.example .env.local
# Optional vars: RESEND_API_KEY, NEXT_PUBLIC_WS_URL, UMAMI_DOMAIN, UMAMI_SITE_ID
pnpm dev         # Start dev server on http://localhost:3000
pnpm build       # Production Next.js build
pnpm lint        # ESLint CLI check (Next 16 does not run lint during build)
pnpm typecheck   # TypeScript verification
```

## Key Customization Points

1. **Personal Identity & Socials (`src/data/config.ts`):**
   - Centralizes `title`, `description.{long,short}`, `keywords`, `author`, `email`, `site`, `githubUsername`, `githubRepo`, and `social` links.
2. **Skills & 3D Keycaps (`src/data/constants.ts`):**
   - Edit `SKILLS` entries: `label`, `shortDescription`, `keyboardColor` (hex string), `keyboardIcon` (SVG URL or local path under `public/assets/keyboard/logos/`), and optional `shortcut` (`"KeyQ"`, etc.).
   - Default keyboard grid is 6 columns (`createKeyboardScene` in `src/components/keyboard/keyboard-scene.tsx`); pass a second argument to adjust column count.
3. **Projects & Media (`src/data/projects.tsx` & `public/assets/`):**
   - Add project entries, screenshots, and tech stacks.
4. **Blog Posts:**
   - Frontmatter requires `title`, `summary`, and `publishedAt` (`YYYY-MM-DD`).

## Notes & Troubleshooting

- Realtime multiplayer cursors/chat require `NEXT_PUBLIC_WS_URL`; without it, the portfolio runs cleanly as a static/client site.
- Always run `pnpm lint && pnpm typecheck` after modifying React Three Fiber or GSAP animation components (note React Compiler hook-ordering rules).
