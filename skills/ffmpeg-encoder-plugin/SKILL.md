---
name: ffmpeg-encoder-plugin
description: Use when working with EdvinNilsson/ffmpeg_encoder_plugin — building, configuring, or installing the C++ FFmpeg IOEncoder plugin for DaVinci Resolve Studio (x264, x265, SVT-AV1, VAAPI, Vulkan, NVENC, AAC).
---

# EdvinNilsson/ffmpeg_encoder_plugin

C++20 IOEncoder plugin for **DaVinci Resolve Studio** that adds hardware- and CPU-accelerated **H.264 (x264, VAAPI, Vulkan, NVENC)**, **H.265 (x265, VAAPI, Vulkan, NVENC)**, **AV1 (SVT-AV1, VAAPI, Vulkan, NVENC)**, and **AAC** export natively inside Resolve's Deliver page via FFmpeg.

- **GitHub:** `https://github.com/EdvinNilsson/ffmpeg_encoder_plugin`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/EdvinNilsson__ffmpeg_encoder_plugin`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/ffmpeg-encoder-plugin`
- **Install Status:** `source-ready` (C++20 CMake plugin targeting workstation DaVinci Resolve Studio `IOPlugins/`).

## Supported Encoders

- **Video:** `X264`, `X265`, `SVT-AV1`, plus GPU `VAAPI`, `Vulkan`, and `NVENC`.
- **Audio:** Native FFmpeg `AAC` encoder (especially valuable on Linux where Resolve omits AAC export).

## Build & Installation Reference

- **Build requirements on Linux:** GCC or Clang (C++20), `cmake >= 3.20`, and FFmpeg development headers (`libavcodec`, `libavutil`, `libswresample`, plus `libva` / `vulkan` / static or shared `x264`, `x265`, `SvtAv1Enc`).
  ```bash
  mkdir build && cd build && cmake .. && make
  ```
- **Plugin Deployment Paths:**
  - **Linux:** Extract/copy bundle to `/opt/resolve/IOPlugins/ffmpeg_encoder_plugin.dvcp.bundle/Contents/Linux-x86-64/`. Verify VAAPI drivers via `vainfo`.
  - **Windows:** `%ProgramData%\Blackmagic Design\DaVinci Resolve\Support\IOPlugins\ffmpeg_encoder_plugin.dvcp.bundle\Contents\Win64\` (alongside `avcodec`/`avutil`/`swresample` DLLs).
  - **macOS:** `/Library/Application Support/Blackmagic Design/DaVinci Resolve/IOPlugins/` (or Mac App Store container equivalent); remove quarantine (`xattr -rd com.apple.quarantine ffmpeg_encoder_plugin.dvcp.bundle`).
- Inspect full `CMakeLists.txt` and C++ encoder sources (`x264_encoder.cpp`, `nvenc`, `vaapi`, `vulkan`, `aac_encoder.cpp`) in `/home/antigravity/motion-skills-hub/repos/EdvinNilsson__ffmpeg_encoder_plugin`.
