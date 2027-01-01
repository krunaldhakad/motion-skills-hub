---
name: picasso-suite
description: Use when working with fabox-os/Picasso-Suite — Rust (egui) non-linear video editor with DaVinci Resolve-style pages, FFmpeg decoding/export, and .drp/.drt/.drb project interoperability via picasso-bridge.
---

# fabox-os/Picasso-Suite

Open-source cross-platform **Non-Linear Video Editor (NLE)** written in safe Rust (`egui` + `ffmpeg-next 7.1` + pure Rust `candle` Whisper ASR), structured with **8 Resolve-style pages** (Media, Photo, Cut, Edit, Spectra, Color, Decibel, Deliver), 134 GPU/CPU effects, and CLI DaVinci Resolve `.drp` project inspection/conversion via `picasso-bridge`.

- **GitHub:** `https://github.com/fabox-os/Picasso-Suite`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/fabox-os__Picasso-Suite`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/picasso-suite`
- **Install Status:** `installed` (Rust crates prefetched via `cargo fetch`; `rustc 1.100.0` available).

## Workspace Crates & Apps

- `apps/studio` — Main GUI / WebAssembly application (`picasso-suite [--place] <project_or_media>...`).
- `apps/bridge` — Terminal CLI (`picasso-bridge`) for `.drp` / `.drt` / `.drb` / XML / AAF / OTIO / EDL conversion:
  ```sh
  picasso-bridge info project.drp       # Prints name, FPS, resolution, and media paths
  picasso-bridge convert project.drp    # Converts into .picasso SQLite project
  ```
- Core engine crates under `crates/`: `picasso-core` (command-history/project model), `picasso-color` (lift/gamma/gain, curves, scopes), `picasso-decode`, `picasso-audio` (BS.1770 loudness, FX), `picasso-export`, `picasso-render`, `picasso-drp`, `picasso-aaf`, `picasso-asr`, `picasso-track`, `picasso-ofx`.

## Building Native Binary on Linux

Desktop compilation requires FFmpeg 7.1 dev headers (`FFMPEG_DIR`), `libclang` (`LIBCLANG_PATH`, LLVM 19 recommended), and X11/Wayland/ALSA headers:
```bash
cd /home/antigravity/motion-skills-hub/repos/fabox-os__Picasso-Suite
cargo run --release -p picasso-suite
cargo test --workspace
```
See `references/README.md` and `references/Agents.md` (and `Menu-Spec.md` in the repo) for full specifications.
