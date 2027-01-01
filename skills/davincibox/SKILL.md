---
name: davincibox
description: Use when working with zelikos/davincibox — installing, containerizing, or troubleshooting DaVinci Resolve and Studio runtime dependencies on Linux using Podman, Distrobox, and NVIDIA/AMD/Intel GPUs.
---

# zelikos/davincibox

Linux container image (`quay.io/fedora/fedora-toolbox:45`) and setup scripts providing all Fedora/RPM runtime dependencies for Blackmagic DaVinci Resolve & Studio on Linux (especially atomic/immutable desktops like Fedora Silverblue/Kinoite, GNOME OS, or Ubuntu/Debian via Distrobox + Podman).

- **GitHub:** `https://github.com/zelikos/davincibox` (Mirror: `https://codeberg.org/zelikos/davincibox`)
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/zelikos__davincibox`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/davincibox`
- **Install Status:** `source-ready` (container build / host `podman` + `distrobox` tool)

## Key Files

- `Containerfile` — Two-stage image (`davincibox` base with CUDA/NVIDIA runtime env + `davincibox-opencl` adding `intel-compute-runtime` and `rocm-opencl` while removing conflicting `mesa-libOpenCL`).
- `davinci-dependencies` — Full list of Fedora packages required by DaVinci Resolve on Linux.
- `setup.sh` — Legacy host installation helper (note: upstream recommends pairing with `davincibox-cli` for newer setups).
- `system_files/` & `host_files/` — Library wrappers and container desktop integrations.

## Host Prerequisites & Workflow

1. Ensure the host Linux machine has **Podman**, **Distrobox**, and the `crun` OCI runtime (`runc` causes container failures on some distros like Linux Mint).
2. Add the desktop user to GPU device groups: `usermod -aG render,video <USERNAME>`.
3. Download the official Linux DaVinci Resolve installer `.zip` from Blackmagic Design, extract it, and inspect `setup.sh` or `Containerfile` inside `/home/antigravity/motion-skills-hub/repos/zelikos__davincibox`.
4. Choose `davincibox` for NVIDIA GPUs or `davincibox-opencl` for AMD/Intel OpenCL acceleration.
5. Keep Linux codec constraints in mind: DaVinci Resolve Free on Linux excludes H.264/H.265/AAC natively unless paired with transcoding or Studio + `EdvinNilsson/ffmpeg_encoder_plugin`.
