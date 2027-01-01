---
name: comfyui-darkroom
description: Use when working with jeremieLouvaert/ComfyUI-Darkroom — 59 ComfyUI film emulation and DaVinci-level color grading nodes, 161 film stocks, spectral LUTs, halation, grain, lens optics, ACES, and CMYK print workflows.
---

# jeremieLouvaert/ComfyUI-Darkroom

Complete physics-based **film emulation, color grading, RAW pipeline, lens simulation, and CMYK print suite** for ComfyUI (**59 custom nodes**, **161 color & B&W film stocks**, **35 negative×print spectral `.cube` LUTs**, **102 real lens profiles**, **Lift/Gamma/Gain & Log Wheels**, **OkLab/OkLch**, **Reference Color Match**, **Vectorscope/Histogram**).

- **GitHub:** `https://github.com/jeremieLouvaert/ComfyUI-Darkroom`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/jeremieLouvaert__ComfyUI-Darkroom`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/comfyui-darkroom`
- **Python Venv:** `/home/antigravity/motion-skills-hub/venvs/jeremieLouvaert__ComfyUI-Darkroom` (`scipy`, `opensimplex`, `rawpy`, `exifread`, `Pillow`, `opencv-python` installed)
- **Install Status:** `installed`

## Key Capabilities & Standalone Scripts

1. **ComfyUI Integration (`AKURATE/Darkroom/`):** Symlink or clone `/home/antigravity/motion-skills-hub/repos/jeremieLouvaert__ComfyUI-Darkroom` inside `ComfyUI/custom_nodes/ComfyUI-Darkroom`.
2. **One-Pass `.cube` LUT Baking (`LUT Bake Inject` / `LUT Bake Extract`):**
   - Grade any image + identity lattice cleanly in linear light and export a valid `.cube` LUT (`workflows/lut_bake_and_apply.json`).
   - **Rule:** Use only per-pixel color transforms inside the bake loop (`Film Stock`, `Spectral Film Stock`, `Tone Curve`, `Lift Gamma Gain`, `Log Wheels`, `Hue vs X`, `Color Warper`, `ACES Tonemap`); apply spatial nodes (`Halation`, `Film Grain Pro`, `Lens Profile`, `Light Leak`, `Vignette`, `Water Refraction`) **after** `LUT Bake Extract`.
3. **Standalone CLI / LUT & DCP Builders (`tools/`):** Run with `/home/antigravity/motion-skills-hub/venvs/jeremieLouvaert__ComfyUI-Darkroom/bin/python`:
   - `tools/bake_spectral_luts.py` — Bakes negative×print `.cube` LUTs (`spectral_film_lut` engine).
   - `tools/build_fuji_bw_dcps.py` / `tools/build_fuji_dcps.py` — Synthesizes Fujifilm `.dcp` Camera Look profiles.
4. **Security Confines:** Create `darkroom_allowed_folders.json` beside ComfyUI's `main.py` to whitelist custom RAW/LUT folders outside `input/`, `output/`, `temp/`, `models/`.
