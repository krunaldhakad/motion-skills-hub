---
name: easydarwin-rtsp
description: "Use when working with EasyDarwin/EasyDarwin — building, configuring, or operating the Go RTSP/RTMP/HLS/HTTP-FLV/WebRTC streaming media server and its RESTful API."
---

# EasyDarwin/EasyDarwin

## Overview

High-performance open-source Go streaming media server (`lalmax` + `lal` + `gin` + `gorm` + `sqlite` + `pion` WebRTC) supporting RTSP/RTMP stream ingest and multi-protocol distribution (RTSP, RTMP, HLS, HTTP-FLV, WebSocket-FLV, WebRTC), on-demand pull playback, KeyFrame caching, and a Vue web admin dashboard (`web-src/`).

- **GitHub:** `https://github.com/EasyDarwin/EasyDarwin`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/EasyDarwin__EasyDarwin`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/easydarwin-rtsp`
- **Go Dependencies:** Downloaded via `go mod download` (`go.mod` in root).

## Directory Structure

- `cmd/server/` — Main Go server entrypoint
- `configs/config.toml` — Server ports, streaming, DB, and TLS configuration (`cert.pem`, `key.pem`)
- `internal/conf/`, `internal/core/`, `internal/data/`, `internal/web/api/` — Business logic and RESTful API
- `web-src/` — Frontend admin UI (`package.json`)
- `deploy/install.sh`, `Makefile`, `Dockerfile` — Build and deployment scripts

## Building & Running on Linux

From `/home/antigravity/motion-skills-hub/repos/EasyDarwin__EasyDarwin`:

```bash
# Build Linux binary via Makefile (requires Go 1.23+)
make build/linux
# Output directory: build/EasyDarwin-lin-<version>-<build-time>/easydarwin

# Or run directly in development:
go run ./cmd/server -conf ./configs/config.toml
```

### Streaming Examples

- **Web Console & API:** `http://localhost:10086`
- **RTMP Push with FFmpeg:**
  ```bash
  ffmpeg -re -i ./video.flv -c copy -f flv -y "rtmp://localhost:21935/live/stream_1?sign=5F9ZgWP6fN"
  ```
- **RTSP Pull:** Configure IP camera URL (`rtsp://user:pass@host:port/...`) in the web dashboard or REST API (`internal/web/api/`).
- **System Service Flags:** `easydarwin -service {install|start|restart|stop|uninstall}`.
