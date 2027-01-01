---
name: stirling-pdf
description: "Use when working with Stirling-Tools/Stirling-PDF (pdf-tools) \u2014 Open-source self-hosted PDF workstation application for merging, splitting, OCR, converting, and editing PDFs. Includes 5 skills such as comment-review, feature-walkthrough, pr-quiz, ui-before-after, ui-walkthrough."
---

# Stirling-Tools/Stirling-PDF

## Overview

Open-source self-hosted PDF workstation application for merging, splitting, OCR, converting, and editing PDFs.

- **GitHub:** `https://github.com/Stirling-Tools/Stirling-PDF`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/Stirling-Tools__Stirling-PDF`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/stirling-pdf`
- **Category:** `pdf-tools`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/Stirling-Tools__Stirling-PDF-py313` (activate or run `/home/antigravity/motion-skills-hub/venvs/Stirling-Tools__Stirling-PDF-py313/bin/python`)

### Installed Manifests & Tooling

- Node (`testing/mcp/package.json`): package `stirling-mcp-conformance`, scripts: `test, protocol, sdk-v1, eras, correctness, fixtures, check`
- Node (`testing/compose/mcp-client-check/package.json`): package `stirling-mcp-client-check`, scripts: `none`
- Node (`devTools/package.json`): package `stirling-pdf`, scripts: `lint:css:check, lint:css:fix`
- Node (`.github/scripts/package.json`): package `None`, scripts: `none`
- Node (`frontend/package.json`): package `frontend`, scripts: `docs:sync, update:minor, update:major, update:interactive, update:minor-strict, tauri:setup-dev-update, tauri:build-dev-update, tauri:serve-dev-update, tauri:test-update-e2e, tauri:test-update-e2e:install, tauri:dev-with-update`
- Python (`pyproject.toml`): installed into venv `/home/antigravity/motion-skills-hub/venvs/Stirling-Tools__Stirling-PDF-py313`
- Rust (`Cargo.toml`): crates fetched via `cargo fetch`

### Platform & Environment Notes

- Frontend TypeScript deps + Python AI engine deps installed; full Java Spring server can be built via ./gradlew.

## Included Sub-Skills (5 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/stirling-pdf/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/Stirling-Tools__Stirling-PDF`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `comment-review` | `subskills/.claude/skills/comment-review/skill.ref.md` | Review and improve the code comments a PR or branch adds, against the standard in docs/developer/CODE_COMMENTS.md: cut the ones that restate |
| `feature-walkthrough` | `subskills/.claude/skills/feature-walkthrough/skill.ref.md` | Explain the full logic and process of the current branch end-to-end so someone with no prior knowledge of the task can understand, review, a |
| `pr-quiz` | `subskills/.claude/skills/pr-quiz/skill.ref.md` | Quiz the PR author on their own branch before they request review, to prove they actually understand the change - especially code an AI wrot |
| `ui-before-after` | `subskills/.claude/skills/ui-before-after/skill.ref.md` | Analyse a branch or PR and automatically capture before/after screenshots of every UI surface its changes touch, then pixel-diff the pairs t |
| `ui-walkthrough` | `subskills/.claude/skills/ui-walkthrough/skill.ref.md` | Full UI investigation of the current branch's feature. Enumerates every view and state (empty, populated, loading, error, each dialog/menu/p |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/Stirling-Tools__Stirling-PDF/README.md`.

<p align="center">
  <img src="https://raw.githubusercontent.com/Stirling-Tools/Stirling-PDF/main/docs/stirling.png" width="80" alt="Stirling PDF logo">
</p>

<h1 align="center">Stirling PDF - The Open-Source PDF Platform</h1>

Stirling PDF is a powerful, open-source PDF editing platform. Run it as a personal desktop app, in the browser, or deploy it on your own servers with a private API. Edit, sign, redact, convert, and automate PDFs without sending documents to external services.

<p align="center">
  <a href="https://hub.docker.com/r/stirlingtools/stirling-pdf">
    <img src="https://img.shields.io/docker/pulls/frooodle/s-pdf" alt="Docker Pulls">
  </a>
  <a href="https://discord.gg/HYmhKj45pU">
    <img src="https://img.shields.io/discord/1068636748814483718?label=Discord" alt="Discord">
  </a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/Stirling-Tools/Stirling-PDF">
    <img src="https://api.scorecard.dev/projects/github.com/Stirling-Tools/Stirling-PDF/badge" alt="OpenSSF Scorecard">
  </a>
  <a href="https://github.com/Stirling-Tools/stirling-pdf">
    <img src="https://img.shields.io/github/stars/stirling-tools/stirling-pdf?style=social" alt="GitHub Repo stars">
  </a>
</p>

![Stirling PDF - Dashboard](docs/images/home-light.png)

## Key Capabilities

- **Everywhere you work** - Desktop client, browser UI, and self-hosted server with a private API.
- **50+ PDF tools** - Edit, merge, split, sign, redact, convert, OCR, compress, and more.
- **Automation & workflows** - No-code pipelines direct in UI with APIs to process millions of PDFs.
- **Enterprise‑grade** - SSO, auditing, and flexible on‑prem deployments.
- **Developer platform** - REST APIs available for nearly all tools to integrate into your existing systems.
- **Global UI** - Interface available in 40+ languages.

For a full feature list, see the docs: **https://docs.stirlingpdf.com**

## Quick Start

```bash
docker run -p 8080:8080 docker.stirlingpdf.com/stirlingtools/stirling-pdf
```

Then open: http://localhost:8080

For full installation options (including desktop and Kubernetes), see our [Documentation Guide](https://docs.stirlingpdf.com/#documentation-guide).

## Resources

- [**Documentation**](https://docs.stirlingpdf.com)
- [**Homepage**](https://stirling.com)
- [**API Docs**](https://registry.scalar.com/@stirlingpdf/apis/stirling-pdf-processing-api/)
- [**Server Plan & Enterprise**](https://docs.stirlingpdf.com/Paid-Offerings)

## Support

- **Community**: [Discord](https://discord.gg/HYmhKj45pU)
- **Bug Reports**: [GitHub Issues](https://github.com/Stirling-Tools/Stirling-PDF/issues)

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](.github/CONTRIBUTING.md) for guidelines.

This project uses [Task](https://taskfile.dev/) as a unified command runner for all build, dev, and test commands. Run `task dev` to get started running the editor, run `task` to see the most common commands, or see the [Developer Guide](docs/developer/DeveloperGuide.md) for full details.

For adding translations, see the [Translation Guide](docs/developer/HowToAddNewLanguage.md).

## License

Stirling PDF is open-core. See [LICENSE](LICENSE) for details.
