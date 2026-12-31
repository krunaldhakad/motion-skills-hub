---
name: garden-skills
description: "Use when working with ConardLi/garden-skills (skills-collection) \u2014 Open-source Skills collection featuring web design, knowledge retrieval, image generation, and more. Includes 8 skills such as beautiful-article, figure-studio, gpt-image-2, kb-retriever, motion-showreel, sound-studio."
---

# ConardLi/garden-skills

## Overview

Open-source Skills collection featuring web design, knowledge retrieval, image generation, and more.

- **GitHub:** `https://github.com/ConardLi/garden-skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/ConardLi__garden-skills`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/garden-skills`
- **Category:** `skills-collection`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/ConardLi__garden-skills` (activate or run `/home/antigravity/motion-skills-hub/venvs/ConardLi__garden-skills/bin/python`)

### Installed Manifests & Tooling

- Node (`package.json`): package `@conardli/garden-skills`, scripts: `release, release:dry, list, pack, pack:all, readme:sync, readme:check, test:release, validate`
- Node (`website/web-design-website/package.json`): package `my-app`, scripts: `dev, build, lint, preview`
- Node (`website/gpt-image2-website/package.json`): package `gpt-image-2-gallery`, scripts: `build:data, clean:case-images, predev, prebuild, dev, build, lint, preview`
- Node (`skills/gpt-image-2/scripts/package.json`): package `gpt-image-2`, scripts: `none`
- Node (`skills/motion-showreel/scripts/package.json`): package `motion-showreel-tools`, scripts: `test`
- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/ConardLi__garden-skills`

## Included Sub-Skills (8 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/garden-skills/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/ConardLi__garden-skills`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `beautiful-article` | `subskills/skills/beautiful-article/skill.ref.md` | 把用户提供的素材（网页 URL / PDF / DOCX / Markdown / 纯文本 / 截图 / 粘贴材料）编辑、设计成一篇美丽的、可离线打开和分享的**单文件 HTML 网页文章**。基于 reacticle 组件协议：不手写裸 HTML/CSS，而用语义组件 + 受主 |
| `figure-studio` | `subskills/skills/figure-studio/skill.ref.md` | 用代码画图，一份结构文件出三种交付物：可点击探索的单文件交互 HTML、按期刊栏宽/幻灯片/小红书排好版的出版图（SVG、PDF、PNG），以及连线吸附在形状上、能直接改的 PPTX、draw.io、Excalidraw。覆盖系统架构图、C4、泳道流程、时序图、数据流、状态机、E |
| `gpt-image-2` | `subskills/skills/gpt-image-2/skill.ref.md` | 面向 GPT Image 2 的图像生成 / 编辑技能。可在 3 种环境下使用：(A) Garden 本地模式，通过 OpenAI 兼容接口直接出图并落盘；(B) Host-Native 模式，把本 Skill 当作提示词工程指引，把渲染好的 prompt 交给宿主 Agent  |
| `kb-retriever` | `subskills/skills/kb-retriever/skill.ref.md` | 面向本地知识库目录的检索和问答助手。核心流程：(1)分层索引导航 (2)遇到PDF/Excel时必须先读取references学习处理方法 (3)处理文件后再检索。按文件类型组合使用 grep、Read、pdfplumber、pandas 进行渐进式检索，避免整文件加载。用户问题 |
| `motion-showreel` | `subskills/skills/motion-showreel/skill.ref.md` | 用代码制作图形、文字或界面动画视频，输出 MP4 和可编辑源码，最长 20 分钟。适用于动效作品集、产品片、UI 动效、动态排版、Logo 片头、生成艺术与讲解视频；支持独立选择 BGM/音效来源、用户口播，以及用用户提供的口播稿通过 TTS 合成语音。不用于实拍制作、写实人物生 |
| `sound-studio` | `subskills/skills/sound-studio/skill.ref.md` | 生成、查找、混音和交付音频文件：离线合成音效、UI 提示音、游戏音效包、转场 whoosh/riser/impact、片头 stinger、可无缝循环的环境声和短配乐；从 Pixabay、Freesound、Mixkit、Kenney 搜索免费音效，下载后测量并记录授权与署名；用 |
| `web-design-engineer` | `subskills/skills/web-design-engineer/skill.ref.md` | Build or redesign polished browser-rendered visual artifacts with HTML/CSS/JavaScript/React: pages, dashboards, prototypes, slide decks, ani |
| `web-video-presentation` | `subskills/skills/web-video-presentation/skill.ref.md` | 把一篇文章或口播稿，做成"看起来像视频"的点击驱动 16:9 网页演示，可选合成口播音频。流程：原始文章 → **一次产出**口播稿 + outline 开发计划 → 用户**一次对齐** 5 件事（稿子 / outline / 主题 / 素材 / 开发模式）→ 网页开发（逐章  |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/ConardLi__garden-skills/README.md`.

<div align="center">

# Garden Skills

**A curated collection of production-ready [Agent Skills](https://support.claude.com/en/articles/12512176-what-are-skills) for Claude Code, Cursor, Codex, and other AI coding agents.**

<a id="skills-gallery"></a>

<table>
<tr>
<td width="50%" valign="top">
<a href="#motion-showreel"><img src="./dist/imgs/covers/motion-showreel.webp" alt="Motion Showreel Skill" width="100%"></a>
<br/><a href="#motion-showreel"><strong>motion-showreel</strong></a>
<br/><sub>Code-rendered short video</sub>
</td>
<td width="50%" valign="top">
<a href="#web-video-presentation"><img src="./dist/imgs/covers/web-video-presentation.webp" alt="Web Video Presentation Skill" width="100%"></a>
<br/><a href="#web-video-presentation"><strong>web-video-presentation</strong></a>
<br/><sub>Web video / presentation</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="#web-design-engineer"><img src="./dist/imgs/covers/web-design-engineer.webp" alt="Web Design Skill" width="100%"></a>
<br/><a href="#web-design-engineer"><strong>web-design-engineer</strong></a>
<br/><sub>Design / frontend</sub>
</td>
<td width="50%" valign="top">
<a href="#gpt-image-2"><img src="./dist/imgs/covers/gpt-image-2.webp" alt="GPT Image 2 Skill" width="100%"></a>
<br/><a href="#gpt-image-2"><strong>gpt-image-2</strong></a>
<br/><sub>Image generation / prompting</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="#beautiful-article"><img src="./dist/imgs/covers/beautiful-article.webp" alt="Beautiful Article Skill" width="100%"></a>
<br/><a href="#beautiful-article"><strong>beautiful-article</strong></a>
<br/><sub>Any source → beautiful article</sub>
</td>
<td width="50%" valign="top">
<a href="#kb-retriever"><img src="./dist/imgs/covers/kb-retriever.webp" alt="KB Retriever Skill" width="100%"></a>
<br/><a href="#kb-retriever"><strong>kb-retriever</strong></a>
<br/><sub>Local knowledge retrieval</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="#figure-studio"><img src="./dist/imgs/covers/figure-studio.webp" alt="Figure Studio Skill" width="100%"></a>
<br/><a href="#figure-studio"><strong>figure-studio</strong></a>
<br/><sub>Diagrams as code, three deliverables</sub>
</td>
<td width="50%" valign="top">
<a href="#sound-studio"><img src="./dist/imgs/covers/sound-studio.webp" alt="Sound Studio Skill" width="100%"></a>
<br/><a href="#sound-studio"><strong>sound-studio</strong></a>
<br/><sub>Make, find, mix and deliver sound</sub>
</td>
</tr>
</table>

[![License: MIT](https://img.shields.io/github/license/ConardLi/garden-skills?style=flat-square&color=blue)](./LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/ConardLi/garden-skills?style=flat-square)](https://github.com/ConardLi/garden-skills/stargazers)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](#contributing)
[![Skills count](https://img.shields.io/badge/skills-8-orange?style=flat-square)](#skills-gallery)
[![Spec](https://img.shields.io/badge/spec-SKILL.md-black?style=flat-square)](https://agentskills.io)

[English](./README.md) · [中文文档](./README.zh-CN.md) · [日本語](./README.ja-JP.md)

</div>

> **🌸 Model API service: [Token Secret Garden](https://gpt.mmh1.top/)**
>
> API access to GPT, Claude, Gemini, and other leading models at discounted rates, with direct access from mainland China, Alipay top-ups, and invoicing.

---

## Table of contents

| Install | Use | Contribute |
|---|---|---|
| [Install](#install)<br>[`skills` CLI
