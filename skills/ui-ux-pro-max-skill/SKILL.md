---
name: ui-ux-pro-max-skill
description: "Use when working with nextlevelbuilder/ui-ux-pro-max-skill (web-design-skill) \u2014 Multi-platform AI skill providing UI/UX design intelligence and guidelines. Includes 13 skills such as banner-design, brand, design-system, design, slides, ui-styling."
---

# nextlevelbuilder/ui-ux-pro-max-skill

## Overview

Multi-platform AI skill providing UI/UX design intelligence and guidelines.

- **GitHub:** `https://github.com/nextlevelbuilder/ui-ux-pro-max-skill`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/nextlevelbuilder__ui-ux-pro-max-skill`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/ui-ux-pro-max-skill`
- **Category:** `web-design-skill`
- **Install Status:** `installed`

### Installed Manifests & Tooling

- Node (`stack/package.json`): package `claude-website-design-stack`, scripts: `setup, audit, audit:file`
- Node (`gallery/package.json`): package `style-gallery`, scripts: `dev, build, test, start`
- Node (`cli/package.json`): package `ui-ux-pro-max-cli`, scripts: `build, dev, sync:assets, check:assets, validate:csv, validate:semantic, validate:agent-guide, validate:catalog-summary, test:python, evaluate:relevance, evaluate:relevance:calibration, evaluate:relevance:held-out, smoke:domains, smoke:stacks, smoke:tarball`

### MCP Server Configuration

- `stack/.mcp.json`:
```json
{
  "$schema": "https://json.schemastore.org/mcp.json",
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    },
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    },
    "shadcn": {
      "command": "npx",
      "args": ["-y", "shadcn@latest", "mcp"]
    }
  }
}
```

## Included Sub-Skills (13 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/ui-ux-pro-max-skill/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/nextlevelbuilder__ui-ux-pro-max-skill`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `banner-design` | `subskills/.claude/skills/banner-design/skill.ref.md` | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or  |
| `brand` | `subskills/.claude/skills/brand/skill.ref.md` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, market |
| `design-system` | `subskills/.claude/skills/design-system/skill.ref.md` | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacin |
| `design` | `subskills/.claude/skills/design/skill.ref.md` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or MartLLM AI |
| `slides` | `subskills/.claude/skills/slides/skill.ref.md` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| `ui-styling` | `subskills/.claude/skills/ui-styling/skill.ref.md` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, a |
| `ui-ux-pro-max` | `subskills/.claude/skills/ui-ux-pro-max/skill.ref.md` | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, |
| `banner-design` | `subskills/cli/assets/skills/banner-design/skill.ref.md` | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or  |
| `brand` | `subskills/cli/assets/skills/brand/skill.ref.md` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, market |
| `design-system` | `subskills/cli/assets/skills/design-system/skill.ref.md` | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacin |
| `design` | `subskills/cli/assets/skills/design/skill.ref.md` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or MartLLM AI |
| `slides` | `subskills/cli/assets/skills/slides/skill.ref.md` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| `ui-styling` | `subskills/cli/assets/skills/ui-styling/skill.ref.md` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, a |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/nextlevelbuilder__ui-ux-pro-max-skill/README.md`.

# [UI UX Pro Max](https://uupm.cc)

<p align="center">
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.az.md">🇦🇿 Azərbaycanca</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.ar.md">🇸🇦 العربية</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.id.md">🇮🇩 Bahasa Indonesia</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.ja.md">🇯🇵 日本語</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.ko.md">🇰🇷 한국어</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.vi.md">🇻🇳 Tiếng Việt</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.zh.md">🇨🇳 简体中文</a> |
  <a href="README.zh-Hant.md">🇭🇰 繁體中文</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md">🇺🇸 English</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.uk.md">🇺🇦 Українська</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.fr.md">🇫🇷 Français</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.fa.md">🇮🇷 فارسی</a> |
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.tr.md">🇹🇷 Türkçe</a>
</p>

<p align="center">
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/releases"><img src="https://img.shields.io/github/v/release/nextlevelbuilder/ui-ux-pro-max-skill?style=for-the-badge&color=blue" alt="GitHub Release"></a>
  <img src="https://img.shields.io/badge/reasoning_rules-194-green?style=for-the-badge" alt="194 Reasoning Rules">
  <img src="https://img.shields.io/badge/UI_styles-80_searchable-purple?style=for-the-badge" alt="80 searchable UI styles">
  <img src="https://img.shields.io/badge/python-3.x-yellow?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x">
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/LICENSE"><img src="https://img.shields.io/github/license/nextlevelbuilder/ui-ux-pro-max-skill?style=for-the-badge&color=green" alt="License"></a>
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/ui-ux-pro-max-cli"><img src="https://img.shields.io/npm/v/ui-ux-pro-max-cli?style=flat-square&logo=npm&label=CLI" alt="npm"></a>
  <a href="https://www.npmjs.com/package/ui-ux-pro-max-cli"><img src="https://img.shields.io/npm/dm/ui-ux-pro-max-cli?style=flat-square&label=downloads" alt="npm downloads"></a>
  <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/stargazers"><img src="https://img.shields.io/github/stars/nextlevelbuilder/ui-ux-pro-max-skill?style=flat-square&logo=github" alt="GitHub stars"></a>
  <a href="https://paypal.me/uiuxpromax"><img src="https://img.shields.io/badge/PayPal-Support%20Development-00457C?style=flat-square&logo=paypal&logoColor=white" alt="PayPal"></a>
</p>

An AI skill that provides design intelligence for building professional UI/UX across multiple platforms and frameworks.

<p align="center">
  <a href="https://uupm.cc">
    <img src="screenshots/website.png" alt="UI UX Pro Max" width="800">
  </a>
</p>

<p align="center">
  <b>If you find this useful, consider supporting the project:</b><br><br>
  <a href="https://paypal.me/uiuxpromax"><img src="https://img.shields.io/badge/PayPal-Donate-00457C?style=for-the-badge&logo=paypal&logoColor=
