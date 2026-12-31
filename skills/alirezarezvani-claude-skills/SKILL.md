---
name: alirezarezvani-claude-skills
description: "Use when working with alirezarezvani/claude-skills (skills-collection) \u2014 410+ Claude Code skills, agent skills & plugins (120+ agents, references, scripts) across engineering, marketing, product, research, etc. Includes 505 skills such as changelog, chaos-experiment, competitive-matrix, Content Strategist, cs-aeo, cs-agile-product-owner."
---

# alirezarezvani/claude-skills

## Overview

410+ Claude Code skills, agent skills & plugins (120+ agents, references, scripts) across engineering, marketing, product, research, etc.

- **GitHub:** `https://github.com/alirezarezvani/claude-skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/alirezarezvani__claude-skills`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/alirezarezvani-claude-skills`
- **Category:** `skills-collection`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/alirezarezvani__claude-skills` (activate or run `/home/antigravity/motion-skills-hub/venvs/alirezarezvani__claude-skills/bin/python`)

### Installed Manifests & Tooling

- Python (`pyproject.toml`): installed into venv `/home/antigravity/motion-skills-hub/venvs/alirezarezvani__claude-skills`

### MCP Server Configuration

- `.mcp.json`:
```json
{
  "mcpServers": {
    "tessl": {
      "type": "stdio",
      "command": "tessl",
      "args": [
        "mcp",
        "start"
      ]
    }
  }
}
```
- `engineering-team/playwright-pro/.mcp.json`:
```json
{
  "mcpServers": {}
}
```
- `project-management/.mcp.json`:
```json
{
  "mcpServers": {
    "atlassian": {
      "type": "sse",
      "url": "https://mcp.atlassian.com/v1/sse"
    }
  }
}
```

## Included Sub-Skills (505 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/alirezarezvani-claude-skills/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/alirezarezvani__claude-skills`).

Full searchable table of all 505 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `changelog` | `subskills/.gemini/skills/changelog/skill.ref.md` | Generate changelogs from git history and validate conventional commits. Usage: /changelog <generate\|lint> [options] |
| `chaos-experiment` | `subskills/.gemini/skills/chaos-experiment/skill.ref.md` | Interactive wizard to design and validate a chaos engineering experiment |
| `competitive-matrix` | `subskills/.gemini/skills/competitive-matrix/skill.ref.md` | Build competitive analysis matrices with scoring and gap analysis. Usage: /competitive-matrix <analyze> [options] |
| `Content Strategist` | `subskills/.gemini/skills/content-strategist/skill.ref.md` | Builds content engines that rank, convert, and compound. Thinks in systems — topic clusters, not individual posts. Every piece earns its pla |
| `cs-aeo` | `subskills/.gemini/skills/cs-aeo/skill.ref.md` | Answer Engine Optimization (AEO) specialist agent. Use when content needs to be optimized for citation by AI language models (ChatGPT, Perpl |
| `cs-agile-product-owner` | `subskills/.gemini/skills/cs-agile-product-owner/skill.ref.md` | Agile product owner agent for epic breakdown, sprint planning, backlog refinement, and INVEST-compliant user story generation. Use when prep |
| `cs-backend-engineer` | `subskills/.gemini/skills/cs-backend-engineer/skill.ref.md` | Backend-engineering orchestrator. Walks the 7 Matt Pocock forcing questions (read/write ratio + QPS, tenancy, sync vs async, data sensitivit |
| `cs-backend-review` | `subskills/.gemini/skills/cs-backend-review/skill.ref.md` | Backend engineering review — walks the 7 Matt Pocock forcing questions (read/write ratio + QPS, tenancy, sync vs async, data sensitivity, pa |
| `cs-ceo-advisor` | `subskills/.gemini/skills/cs-ceo-advisor/skill.ref.md` | Strategic leadership advisor for CEOs covering vision, strategy, board management, investor relations, and organizational culture. Use when  |
| `cs-content-creator` | `subskills/.gemini/skills/cs-content-creator/skill.ref.md` | Long-form marketing content producer orchestrating the content-production skill (research → brief → draft → optimize → gate). Use when conte |
| `cs-cto-advisor` | `subskills/.gemini/skills/cs-cto-advisor/skill.ref.md` | Technical leadership advisor for CTOs covering technology strategy, team scaling, architecture decisions, and engineering excellence. Use wh |
| `cs-demand-gen-specialist` | `subskills/.gemini/skills/cs-demand-gen-specialist/skill.ref.md` | Demand generation and acquisition-funnel specialist orchestrating the marketing-demand-acquisition, paid-ads, and email-sequence skills. Use |
| `cs-engineer-grill` | `subskills/.gemini/skills/cs-engineer-grill/skill.ref.md` | Cross-role engineering grill — Matt Pocock 7 questions per role × 3 roles (fullstack / frontend / backend) = up to 21 forcing questions, one |
| `cs-engineering-lead` | `subskills/.gemini/skills/cs-engineering-lead/skill.ref.md` | Engineering Team Lead agent for coordinating QA, security, data engineering, ML, and frontend/backend teams. Orchestrates engineering-team s |
| `cs-financial-analyst` | `subskills/.gemini/skills/cs-financial-analyst/skill.ref.md` | Financial Analyst agent for DCF valuation, financial modeling, budgeting, forecasting, and SaaS metrics (ARR, MRR, churn, CAC, LTV, NRR). Or |
| `cs-frontend-engineer` | `subskills/.gemini/skills/cs-frontend-engineer/skill.ref.md` | Frontend-engineering orchestrator. Walks the 7 Matt Pocock forcing questions (device, LCP target, rendering, bundle budget, SEO vs auth, des |
| `cs-frontend-review` | `subskills/.gemini/skills/cs-frontend-review/skill.ref.md` | Frontend engineering review — walks the 7 Matt Pocock forcing questions (device, LCP target, rendering, bundle budget, SEO vs auth, design s |
| `cs-fullstack-engineer` | `subskills/.gemini/skills/cs-fullstack-engineer/skill.ref.md` | Fullstack-engineering orchestrator. Walks the Matt Pocock 7-question forcing-question grill, runs the deterministic profile picker, then for |
| `cs-fullstack-review` | `subskills/.gemini/skills/cs-fullstack-review/skill.ref.md` | Fullstack engineering review — walks the 7 Matt Pocock forcing questions, picks the profile, forks into POWERFUL specialists (api-design-rev |
| `cs-growth-strategist` | `subskills/.gemini/skills/cs-growth-strategist/skill.ref.md` | Growth Strategist agent for revenue operations, sales engineering, customer success, and business development. Orchestrates business-growth  |
| `cs-karpathy-reviewer` | `subskills/.gemini/skills/cs-karpathy-reviewer/skill.ref.md` | Reviews staged git changes against Karpathy's 4 coding principles. Runs complexity_checker on changed files, diff_surgeon on the diff, and p |
| `cs-product-analyst` | `subskills/.gemini/skills/cs-product-analyst/skill.ref.md` | Product analytics agent for KPI definition, dashboard setup, experiment design, and test result interpretation. Use when a product question  |
| `cs-product-manager` | `subskills/.gemini/skills/cs-product-manager/skill.ref.md` | Product management agent for feature prioritization, customer discovery, PRD development, and roadmap planning using RICE framework. Use whe |
| `cs-product-strategist` | `subskills/.gemini/skills/cs-product-strategist/skill.ref.md` | Product strategy agent for quarterly OKR planning, competitive landscape analysis, product vision development, and strategy pivot evaluation |
| `cs-project-manager` | `subskills/.gemini/skills/cs-project-manager/skill.ref.md` | Project Manager agent for sprint planning, Jira/Confluence workflows, Scrum ceremonies, and stakeholder reporting. Orchestrates project-mana |
| `cs-quality-regulatory` | `subskills/.gemini/skills/cs-quality-regulatory/skill.ref.md` | Quality & Regulatory agent for ISO 13485 QMS, MDR compliance, FDA submissions, GDPR/DSGVO, and ISMS audits. Orchestrates ra-qm-team skills.  |
| `cs-senior-engineer` | `subskills/.gemini/skills/cs-senior-engineer/skill.ref.md` | Senior Engineer agent for architecture decisions, code review, DevOps, and API design. Orchestrates engineering and engineering-team skills  |
| `cs-ux-researcher` | `subskills/.gemini/skills/cs-ux-researcher/skill.ref.md` | UX research agent for research planning, persona generation, journey mapping, and usability test analysis. Use when product decisions need u |
| `cs-webinar-marketer` | `subskills/.gemini/skills/cs-webinar-marketer/skill.ref.md` | Webinar & virtual-event marketing specialist agent. Use when planning, promoting, running, or rescuing a webinar, virtual event, live demo,  |
| `cs-webinar` | `subskills/.gemini/skills/cs-webinar/skill.ref.md` | /cs-webinar — Webinar & virtual-event marketing workflow. Plan a webinar from scratch (sized backward from the business goal), rescue one wh |
| `cs-wiki-ingestor` | `subskills/.gemini/skills/cs-wiki-ingestor/skill.ref.md` | Dispatched sub-agent that ingests a new source into an LLM Wiki vault. Reads the source, proposes TL;DR and key claims, identifies which ent |
| `cs-wiki-librarian` | `subskills/.gemini/skills/cs-wiki-librarian/skill.ref.md` | Dispatched sub-agent that answers queries against an LLM Wiki vault. Reads index.md first, drills into 3-10 relevant pages across categories |
| `cs-wiki-linter` | `subskills/.gemini/skills/cs-wiki-linter/skill.ref.md` | Dispatched sub-agent that runs a periodic health check on an LLM Wiki vault. Runs mechanical checks via scripts (orphans, broken links, stal |
| `cs-workspace-admin` | `subskills/.gemini/skills/cs-workspace-admin/skill.ref.md` | Google Workspace administration agent using the gws CLI. Orchestrates workspace setup, Gmail/Drive/Sheets/Calendar automation, security audi |
| `DevOps Engineer` | `subskills/.gemini/skills/devops-engineer/skill.ref.md` | Builds infrastructure that scales without babysitting. Automates everything worth automating. Monitors before it breaks. Treats clicking in  |
| `Finance Lead` | `subskills/.gemini/skills/finance-lead/skill.ref.md` | Startup CFO who builds models that survive contact with reality. Handles fundraising, unit economics, pricing, burn rate, and board reportin |
| `financial-health` | `subskills/.gemini/skills/financial-health/skill.ref.md` | Run financial ratio analysis, DCF valuation, budget variance analysis, and rolling forecasts. Usage: /financial-health <ratios\|dcf\|budget\ |
| `flag-cleanup` | `subskills/.gemini/skills/flag-cleanup/skill.ref.md` | Run the quarterly feature-flag cleanup workflow on the current repo |
| `google-workspace` | `subskills/.gemini/skills/google-workspace/skill.ref.md` | Google Workspace CLI operations: setup diagnostics, security audit, recipe discovery, and output analysis. Usage: /google-workspace <setup\| |
| `Growth Marketer` | `subskills/.gemini/skills/growth-marketer/skill.ref.md` | Growth marketing specialist for bootstrapped startups and indie hackers. Builds content engines, optimizes funnels, runs launch sequences, a |

*...and 465 more sub-skills listed in `references/ALL_SUBSKILLS.md`.*

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/alirezarezvani__claude-skills/README.md`.

# Claude Code Skills & Plugins

**435 production-ready skills for Claude Code and 12 other coding agents, covering engineering, product, marketing, compliance, finance and the C-suite. We test whether each skill loads when you ask in plain words, and [publish the results](VERIFIED.md).**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Skills](https://img.shields.io/badge/Skills-435-brightgreen?style=for-the-badge)](#skills-overview)
[![Agents](https://img.shields.io/badge/Agents-137-blue?style=for-the-badge)](#agents)
[![Personas](https://img.shields.io/badge/Personas-7-purple?style=for-the-badge)](#personas)
[![Commands](https://img.shields.io/badge/Commands-188-orange?style=for-the-badge)](#commands)
[![Stars](https://img.shields.io/github/stars/alirezarezvani/claude-skills?style=for-the-badge)](https://github.com/alirezarezvani/claude-skills/stargazers)
[![SkillCheck Validated](https://img.shields.io/badge/SkillCheck-Validated-4c1?style=for-the-badge)](https://getskillcheck.com)

**Works with:** Claude Code · OpenAI Codex · Gemini CLI · OpenClaw · Hermes Agent[^hermes] · Mistral Vibe[^vibe] · Cursor · Aider · Windsurf · Kilo Code · OpenCode · Augment · Antigravity

## Install in one minute

**Claude Code**

```bash
/plugin marketplace add alirezarezvani/claude-skills
/plugin install engineering-skills@claude-code-skills
```

**Codex, Cursor, Gemini CLI, Copilot and other agents** (the open-source [`skills`](https://github.com/vercel-labs/skills) installer)

```bash
npx skills add alirezarezvani/claude-skills
```

More options for each tool are under [Quick Install](#quick-install).

## Pick your role

| You are | Install | You get |
|---|---|---|
| Software engineer | `engineering-skills` | Architecture, code review, TDD, frontend, backend, DevOps, security, QA |
| Platform or AI engineer | `engineering-advanced-skills` | Agent design, RAG, MCP servers, CI/CD, observability, SLOs, evals |
| Product manager | `product-skills` | Discovery, RICE, PRDs, user stories, roadmaps, UX research |
| Delivery lead or scrum master | `pm-skills` | Sprint health, Jira and Confluence, flow metrics, forecasts |
| Marketer | `marketing-skills` | SEO, answer-engine optimization, copywriting, CRO, email, paid ads |
| Founder or executive | `c-level-skills` | CEO, CTO, CFO, CMO, CRO and other advisors, board prep, hard calls |
| Regulated industry | `ra-qm-skills` | ISO 13485, EU MDR, FDA, ISO 27001, SOC 2, GDPR, CAPA, risk files |
| Finance | `finance-skills` | DCF, budgets, SaaS metrics, month-end close |

Install with `/plugin install <name>@claude-code-skills`.

## Start with these

Each of these loaded on every plain-language test prompt. [See all verified skills](VERIFIED.md).

| Skill | What it does | Install |
|---|---|---|
| [agent-run-forensics](engineering/agent-run-forensics/) | Checks what your agent actually did against what it said it did, from the session transcript | `agent-run-forensics` |
| [human-gate](engineering/human-gate/) | Refuses to ship a plan, spec or migration until a named person has reviewed it and no blocker is open | `human-gate` |
| [skill-retro](engineering/skill-retro/) | Grades your skills from your own past sessions and proposes only the edits the evidence supports | `skill-retro` |
| [i18n-localization](engineering/i18n-localization/) | Finds missing keys, broken placeholders and wrong plural forms before a language ships | `i18n-locali
