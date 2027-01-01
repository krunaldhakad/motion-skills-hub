---
name: anthropics-skills
description: "Use when working with anthropics/skills (skills-collection) \u2014 Official Anthropic public repository of Agent Skills. Includes 20 skills such as academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge."
---

# anthropics/skills

## Overview

Official Anthropic public repository of Agent Skills.

- **GitHub:** `https://github.com/anthropics/skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/anthropics__skills`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/anthropics-skills`
- **Category:** `skills-collection`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/anthropics__skills` (activate or run `/home/antigravity/motion-skills-hub/venvs/anthropics__skills/bin/python`)

### Installed Manifests & Tooling

- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/anthropics__skills`

## Included Sub-Skills (20 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/anthropics-skills/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/anthropics__skills`).

Full searchable table of all 20 sub-skills: [references/ALL_SUBSKILLS.md](./references/ALL_SUBSKILLS.md)


| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `academy-guide` | `subskills/skills/academy-guide/skill.ref.md` | Stop and check this skill before finishing any reply to a question about how to use Claude or a Claude product — it recommends matching cour |
| `algorithmic-art` | `subskills/skills/algorithmic-art/skill.ref.md` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art  |
| `brand-guidelines` | `subskills/skills/brand-guidelines/skill.ref.md` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use |
| `canvas-design` | `subskills/skills/canvas-design/skill.ref.md` | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a pos |
| `claude-api` | `subskills/skills/claude-api/skill.ref.md` | Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model  |
| `discernment-nudge` | `subskills/skills/discernment-nudge/skill.ref.md` | After you give a substantive answer or draft that the user may act on — advice or recommendations, drafted artifacts such as goals, plans, p |
| `doc-coauthoring` | `subskills/skills/doc-coauthoring/skill.ref.md` | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical s |
| `docx` | `subskills/skills/docx/skill.ref.md` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Tr |
| `frontend-design` | `subskills/skills/frontend-design/skill.ref.md` | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typog |
| `internal-comms` | `subskills/skills/internal-comms/skill.ref.md` | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use  |
| `mcp-builder` | `subskills/skills/mcp-builder/skill.ref.md` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-design |
| `pdf` | `subskills/skills/pdf/skill.ref.md` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining o |
| `pptx` | `subskills/skills/pptx/skill.ref.md` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch |
| `skill-creator` | `subskills/skills/skill-creator/skill.ref.md` | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, ed |
| `slack-gif-creator` | `subskills/skills/slack-gif-creator/skill.ref.md` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use  |
| `theme-factory` | `subskills/skills/theme-factory/skill.ref.md` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set t |
| `web-artifacts-builder` | `subskills/skills/web-artifacts-builder/skill.ref.md` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, |
| `webapp-testing` | `subskills/skills/webapp-testing/skill.ref.md` | Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI be |
| `xlsx` | `subskills/skills/xlsx/skill.ref.md` | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or |
| `template-skill` | `subskills/template/skill.ref.md` | Replace with description of the skill and when Claude should use it. |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/anthropics__skills/README.md`.

> **Note:** This repository contains Anthropic's implementation of skills for Claude. For information about the Agent Skills standard, see [agentskills.io](http://agentskills.io).

[![skills.sh](https://skills.sh/b/anthropics/skills)](https://skills.sh/anthropics/skills)

# Skills
Skills are folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks. Skills teach Claude how to complete specific tasks in a repeatable way, whether that's creating documents with your company's brand guidelines, analyzing data using your organization's specific workflows, or automating personal tasks.

For more information, check out:
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)
- [Equipping agents for the real world with Agent Skills](https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

# About This Repository

This repository contains skills that demonstrate what's possible with Claude's skills system. These skills range from creative applications (art, music, design) to technical tasks (testing web apps, MCP server generation) to enterprise workflows (communications, branding, etc.).

Each skill is self-contained in its own folder with a `SKILL.md` file containing the instructions and metadata that Claude uses. Browse through these skills to get inspiration for your own skills or to understand different patterns and approaches.

Many skills in this repo are open source (Apache 2.0). We've also included the document creation & editing skills that power [Claude's document capabilities](https://www.anthropic.com/news/create-files) under the hood in the [`skills/docx`](./skills/docx), [`skills/pdf`](./skills/pdf), [`skills/pptx`](./skills/pptx), and [`skills/xlsx`](./skills/xlsx) subfolders. These are also open source (Apache 2.0), and we wanted to share them with developers as a reference for more complex skills that are actively used in a production AI application.

## Disclaimer

**These skills are provided for demonstration and educational purposes only.** While some of these capabilities may be available in Claude, the implementations and behaviors you receive from Claude may differ from what is shown in these skills. These skills are meant to illustrate patterns and possibilities. Always test skills thoroughly in your own environment before relying on them for critical tasks.

# Skill Sets
- [./skills](./skills): Skill examples for Creative & Design, Development & Technical, Enterprise & Communication, and Document Skills
- [./spec](./spec): The Agent Skills specification
- [./template](./template): Skill template

# Try in Claude Code, Claude.ai, and the API

## Claude Code
You can register this repository as a Claude Code Plugin marketplace by running the following command in Claude Code:
```
/plugin marketplace add anthropics/skills
```

Then, to install a specific set of skills:
1. Select `Browse and install plugins`
2. Select `anthropic-agent-skills`
3. Select `document-skills` or `example-skills`
4. Select `Install now`

Alternatively, directly install either Plugin via:
```
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
```

After installing the p
