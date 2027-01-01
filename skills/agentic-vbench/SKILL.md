---
name: agentic-vbench
description: Use when working with PhiloLabs/agentic-vbench — running or analyzing AgenticVBench Pro video editing and post-production agent benchmarks across DaVinci Resolve, Premiere Pro, Kdenlive, CapCut, and CLI workflows.
---

# PhiloLabs/agentic-vbench

**AgenticVBench Pro** benchmark suite evaluating whether AI coding & GUI agents can execute real end-to-end video post-production across **53 real production tasks** (in DaVinci Resolve, Premiere Pro, Kdenlive, CapCut, and app-independent no-app CLI tracks).

- **GitHub:** `https://github.com/PhiloLabs/agentic-vbench`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/PhiloLabs__agentic-vbench`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/agentic-vbench`
- **Python Venv:** `/home/antigravity/motion-skills-hub/venvs/PhiloLabs__agentic-vbench`
- **Install Status:** `installed`

## Architecture & Key Paths

- `./avb` → forwards to `scripts/avb.py` (Harbor-backed task runner).
- `tasks/agentic_vbench_pro/` — Task briefs, starter projects, reference criteria, and evaluation scripts (5 open tasks + benchmark guide in `tasks/agentic_vbench_pro/README.md`).
- `scripts/understanding/freedoom_checkpoint_pilot/` — Python scripts with installed `uv` virtualenv (`venvs/PhiloLabs__agentic-vbench`).
- `AGENTS.md` & `CLAUDE.md` — Agent execution conventions and harness expectations preserved in `references/`.

## Quick Start

1. Inspect open tasks and evaluation rules:
   ```bash
   ls /home/antigravity/motion-skills-hub/repos/PhiloLabs__agentic-vbench/tasks/agentic_vbench_pro/
   ```
2. Run a benchmark task locally via Docker (`-e docker`) or Modal once model API keys are configured:
   ```bash
   cd /home/antigravity/motion-skills-hub/repos/PhiloLabs__agentic-vbench
   ./avb run kdenlive-history-cold-open -a claude-code -m anthropic/claude-opus-5-5
   ```
3. Consult `references/README.md`, `references/AGENTS.md`, and `references/CLAUDE.md` for scoring metrics and per-NLE post-production skills.
