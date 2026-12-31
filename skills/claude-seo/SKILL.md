---
name: claude-seo
description: "Use when working with AgriciDaniel/claude-seo (seo-skills) \u2014 Universal SEO skill with 30 sub-skills + 20 sub-agents (technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness, reporting). Includes 38 skills such as seo-image-gen, seo-bing, seo-dataforseo, seo-firecrawl, seo-matomo, seo-posthog."
---

# AgriciDaniel/claude-seo

## Overview

Universal SEO skill with 30 sub-skills + 20 sub-agents (technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness, reporting).

- **GitHub:** `https://github.com/AgriciDaniel/claude-seo`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/AgriciDaniel__claude-seo`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/claude-seo`
- **Category:** `seo-skills`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/AgriciDaniel__claude-seo` (activate or run `/home/antigravity/motion-skills-hub/venvs/AgriciDaniel__claude-seo/bin/python`)

### Installed Manifests & Tooling

- Python (`pyproject.toml`): installed into venv `/home/antigravity/motion-skills-hub/venvs/AgriciDaniel__claude-seo`
- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/AgriciDaniel__claude-seo`

## Included Sub-Skills (38 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/claude-seo/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/AgriciDaniel__claude-seo`).

Full searchable table of all 38 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `seo-image-gen` | `subskills/extensions/banana/skills/seo-image-gen/skill.ref.md` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, infographics. Powered by |
| `seo-bing` | `subskills/extensions/bing-webmaster/skills/seo-bing/skill.ref.md` | Bing Webmaster Tools + IndexNow extension. Microsoft Copilot citations are fed by the Bing index; this skill makes Bing visibility, link dat |
| `seo-dataforseo` | `subskills/extensions/dataforseo/skills/seo-dataforseo/skill.ref.md` | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink profiles, on-page an |
| `seo-firecrawl` | `subskills/extensions/firecrawl/skills/seo-firecrawl/skill.ref.md` | Full-site crawling, scraping, and site mapping via Firecrawl MCP. Use when user says "crawl site", "map site", "full crawl", "find all pages |
| `seo-matomo` | `subskills/extensions/matomo/skills/seo-matomo/skill.ref.md` | Matomo Reporting API extension. Self-hosted or Matomo Cloud analytics as a GA4 alternative or complement. Organic traffic, landing pages, de |
| `seo-posthog` | `subskills/extensions/posthog/skills/seo-posthog/skill.ref.md` | PostHog MCP extension. PostHog analytics as a GA4 alternative or complement. Organic traffic, landing pages, device / country breakdowns, re |
| `seo-shopify` | `subskills/extensions/shopify/skills/seo-shopify/skill.ref.md` | Uncapped, sitemap-complete crawl of a Shopify storefront using the merchant's Crawler Access signature from a project-local .shopify-env, fe |
| `seo-unlighthouse` | `subskills/extensions/unlighthouse/skills/seo-unlighthouse/skill.ref.md` | Multi-page Lighthouse audit via the MIT-licensed Unlighthouse CLI. Free-tier alternative to running PageSpeed against every URL on a site, n |
| `seo-agentic` | `subskills/skills/seo-agentic/skill.ref.md` | Audit and fix agent readiness: the Lighthouse Agentic Browsing fraction, accessibility tree for agents, robots.txt and Content-Signal for AI |
| `seo-audit` | `subskills/skills/seo-audit/skill.ref.md` | Run a full-site SEO audit and return a scored, prioritized report. Use only for site-wide checks; use seo-page for one URL or seo-technical  |
| `seo-backlinks` | `subskills/skills/seo-backlinks/skill.ref.md` | Analyze a site's backlink profile, anchors, toxic signals, competitors, gaps, and disavow candidates. Use only when links or referring domai |
| `seo-bing` | `subskills/skills/seo-bing/skill.ref.md` | Bing Webmaster Tools + IndexNow extension. Microsoft Copilot citations are fed by the Bing index; this skill makes Bing visibility, link dat |
| `seo-cluster` | `subskills/skills/seo-cluster/skill.ref.md` | Cluster keywords by SERP overlap and design hub-and-spoke content architecture with internal links. Use for planning; `/seo cluster execute` |
| `seo-competitor-pages` | `subskills/skills/seo-competitor-pages/skill.ref.md` | Generate SEO-optimized competitor comparison and alternatives pages. Covers "X vs Y" layouts, "alternatives to X" pages, feature matrices, s |
| `seo-content-brief` | `subskills/skills/seo-content-brief/skill.ref.md` | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword placement guidance, and page-type template |
| `seo-content` | `subskills/skills/seo-content/skill.ref.md` | Evaluate page content for usefulness, E-E-A-T, readability, thinness, and AI citation readiness, plus last-mile draft cleanup (AI-typical ph |
| `seo-dataforseo` | `subskills/skills/seo-dataforseo/skill.ref.md` | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink profiles, on-page an |
| `seo-drift` | `subskills/skills/seo-drift/skill.ref.md` | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over time. Git for SEO: baseline, di |
| `seo-ecommerce` | `subskills/skills/seo-ecommerce/skill.ref.md` | Analyze ecommerce SEO across product pages, product schema, Shopping visibility, marketplace signals, and keyword gaps. Use only for stores, |
| `seo-flow` | `subskills/skills/seo-flow/skill.ref.md` | FLOW framework integration: evidence-led SEO using the Find → Leverage → Optimize → Win loop. Surfaces stage-specific AI prompts from the FL |
| `seo-geo` | `subskills/skills/seo-geo/skill.ref.md` | Audit and improve content for AI Overviews and answer engines, including citability, entity clarity, crawler access, brand signals, and pass |
| `seo-google` | `subskills/skills/seo-google/skill.ref.md` | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data with 25-week history, I |
| `seo-hreflang` | `subskills/skills/seo-hreflang/skill.ref.md` | Hreflang and international SEO audit, validation, and generation. Detects common mistakes, validates language/region codes, and generates co |
| `seo-image-gen` | `subskills/skills/seo-image-gen/skill.ref.md` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, infographics. Powered by |
| `seo-images` | `subskills/skills/seo-images/skill.ref.md` | Image optimization analysis for SEO and performance. Checks alt text, file sizes, formats, responsive images, lazy loading, CLS prevention,  |
| `seo-local` | `subskills/skills/seo-local/skill.ref.md` | Audit local SEO, including Google Business Profile, NAP consistency, citations, reviews, local schema, location pages, and multi-location st |
| `seo-maps` | `subskills/skills/seo-maps/skill.ref.md` | Maps intelligence for local SEO: geo-grid rank tracking, GBP profile auditing via API, review intelligence across Google/Tripadvisor/Trustpi |
| `seo-page` | `subskills/skills/seo-page/skill.ref.md` | Analyze one supplied URL across on-page, content, technical metadata, schema, images, and performance. Use only for a single-page review. |
| `seo-plan` | `subskills/skills/seo-plan/skill.ref.md` | Strategic SEO planning for new or existing websites. Industry-specific templates, competitive analysis, content strategy, and implementation |
| `seo-posthog` | `subskills/skills/seo-posthog/skill.ref.md` | PostHog MCP extension. PostHog analytics as a GA4 alternative or complement. Organic traffic, landing pages, device / country breakdowns, re |
| `seo-programmatic` | `subskills/skills/seo-programmatic/skill.ref.md` | Programmatic SEO planning and analysis for pages generated at scale from data sources. Covers template engines, URL patterns, internal linki |
| `seo-publish` | `subskills/skills/seo-publish/skill.ref.md` | Last step for a blog article that already exists as a Markdown or MDX file: run this plugin's pre-publish SEO and MDX checks, place the file |
| `seo-schema` | `subskills/skills/seo-schema/skill.ref.md` | Detect, validate, or generate Schema.org JSON-LD for a supplied page or entity. Use only when structured data or rich-result markup is reque |
| `seo-shopify` | `subskills/skills/seo-shopify/skill.ref.md` | Uncapped, sitemap-complete crawl of a Shopify storefront using the merchant's Crawler Access signature from a project-local .shopify-env, fe |
| `seo-sitemap` | `subskills/skills/seo-sitemap/skill.ref.md` | Analyze existing XML sitemaps or generate new ones with industry templates. Validates format, URLs, and structure. Use when user says "sitem |
| `seo-sxo` | `subskills/skills/seo-sxo/skill.ref.md` | Diagnose search-experience and intent mismatches using SERP page types, user stories, and persona scoring. Use when ranking problems appear  |
| `seo-technical` | `subskills/skills/seo-technical/skill.ref.md` | Audit technical SEO across crawlability, indexability, security, URLs, mobile, Core Web Vitals, rendering, structured data, and IndexNow. Us |
| `seo` | `subskills/skills/seo/skill.ref.md` | Comprehensive SEO analysis for any website or business type. Full site audits, single-page analysis, technical SEO (crawlability, indexabili |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/AgriciDaniel__claude-seo/README.md`.

<!--
  Claude SEO (claude-seo): free, open-source SEO audit plugin for Claude Code by Agrici Daniel.
  Technical SEO, Core Web Vitals, E-E-A-T, Schema.org, AI search (GEO), local SEO, e-commerce and international SEO.
  30 sub-skills and 20 specialist agents. MIT licensed.
-->

<img src="assets/readme/v3/hero.svg" width="1200" height="420" alt="Claude SEO: rank in Google, get cited by AI. Three bots climb from #48 to #1 by fixing crawl, speed, schema, AI access and authority, then Google, ChatGPT, Perplexity, Gemini and Claude cite the site." />

<h1 align="center">Claude SEO</h1>

<p align="center">
  <b>Free, open-source SEO audits inside <a href="https://claude.com/product/claude-code">Claude Code</a>.</b><br />
  Rank higher in Google and get cited by AI search.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#see-it-in-action">Demo</a> ·
  <a href="#real-results">Results</a> ·
  <a href="#meet-the-team">Team</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#pricing">Pricing</a> ·
  <a href="#faq">FAQ</a>
</p>

<p align="center">
  <a href="https://github.com/AgriciDaniel/claude-seo/actions/workflows/ci.yml"><img src="https://github.com/AgriciDaniel/claude-seo/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://claude.com/product/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-Plugin-blue" alt="Claude Code plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <a href="https://github.com/AgriciDaniel/claude-seo/releases"><img src="https://img.shields.io/github/v/release/AgriciDaniel/claude-seo" alt="Version" /></a>
  <a href="tests/"><img src="https://img.shields.io/badge/tests-4773%20passing-brightgreen" alt="Tests" /></a>
  <a href="https://github.com/AgriciDaniel/claude-seo"><img src="https://img.shields.io/github/stars/AgriciDaniel/claude-seo?style=flat" alt="GitHub stars" /></a>
  <a href="https://www.skool.com/ai-marketing-hub-pro"><img src="https://img.shields.io/badge/AI%20Marketing%20Hub-Pro%20community-purple" alt="AI Marketing Hub Pro community" /></a>
</p>

<p align="center">
  <a href="https://trendshift.io/repositories/21053"><img src="https://trendshift.io/api/badge/repositories/21053" alt="AgriciDaniel/claude-seo on Trendshift: GitHub Trending #12 Repository Of The Day" width="250" height="55" /></a>
</p>

**Claude SEO is a free SEO plugin for Claude Code.** Give it any website and it runs a full SEO audit in 10 to 15 minutes, then hands you a clear action plan, sorted by what matters most.

It checks everything a good SEO consultant would:

- **Technical SEO.** Crawlability, indexing, sitemaps, robots.txt, redirects, page speed and Core Web Vitals.
- **Content quality.** E-E-A-T (experience, expertise, authority and trust), thin pages and topic coverage.
- **Structured data.** Finds, validates and writes Schema.org markup for rich results.
- **AI search (GEO).** How likely Google AI Overviews, AI Mode, ChatGPT, Perplexity and Gemini are to cite your pages.
- **Local and e-commerce SEO.** Google Business Profile, reviews, map pack, product pages and international sites.

Claude SEO is built from 30 sub-skills and 20 specialist agents, and up to 18 agents work on your site at the same time. Every recommendation explains why it matters and how you will know it worked.

## See it in action

Two videos. The tour takes under four minutes: Coral, Violet and Red install Claude SEO, audit a
