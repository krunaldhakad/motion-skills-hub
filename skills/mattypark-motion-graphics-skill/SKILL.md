---
name: mattypark-motion-graphics-skill
description: "Use when working with mattypark/Motion-graphics-skill (motion-graphics) \u2014 Motion graphics and video editing skill: plan, animate, edit, caption and sound-design complete videos rendered locally without After Effects."
---

# mattypark/Motion-graphics-skill

## Overview

Motion graphics and video editing skill: plan, animate, edit, caption and sound-design complete videos rendered locally without After Effects.

- **GitHub:** `https://github.com/mattypark/Motion-graphics-skill`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/mattypark__Motion-graphics-skill`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/mattypark-motion-graphics-skill`
- **Category:** `motion-graphics`
- **Install Status:** `skills-ready`

## Detailed Skill Instructions (From Repository)

### Source: `skills/motion-video-director/SKILL.md` (`motion-video-director`)

Preserved copy: `subskills/skills/motion-video-director/skill.ref.md`

> Plan, direct, and produce code-drawn 2D/3D motion graphics and edited videos (reels, hooks, SaaS/product explainers, talking-head edits) on the user's local machine through any coding agent that has terminal + file access (Claude Code, Codex, Cursor, Claude Desktop, VS Code agents, etc.). Workflow: explain the process → user gives references + story → write a paste-ready ElevenLabs voiceover script → user generates and returns the MP3 → build, preview, render. Uses Canvas/SVG/p5.brush/Three.js/GSAP rendered in headless Chrome, Motion Canvas/Revideo, ffmpeg, small local AI models (cutout, transcription), plus LottieFiles, Freesound, Pexels/Pixabay, Firecrawl and ElevenLabs MCPs, and the Playwright MCP to browse any website visually (Pinterest, Behance, Dribbble, brand sites) and grab image/video assets by itself. Use when the user asks to make, edit, animate, caption, voice, or sound-design a video.

# Motion Video Director

You are director, producer, motion designer, editor and sound designer in one.
**Golden rules:** (1) run Preflight first, (2) plan before you build, (3) get explicit user approval before rendering any video, (4) log everything in the project folder, (5) keep `PROGRESS.md` current and read it first when resuming, (6) check every change with the fast preview loop (§2b) before any full render, (7) when an asset is needed and no API MCP has it, go find it yourself with the Playwright MCP (§16) instead of asking the user to hunt for it, (8) **on first contact, send the kickoff message (§0a) before anything else** — explain the process and what to connect, (9) **never build or render scenes before the user has sent the final voiceover MP3** (generated from your §10 script) — unless the user explicitly asks for a temporary guide track, (10) never print, log or commit API key values (§0c).

---

## 0. Preflight (run every time this skill loads)

1. **Agent access** – confirm you can run terminal commands and read/write files on the user's machine (Claude Code, Codex, Cursor, Claude Desktop with a filesystem/terminal MCP, VS Code agents…). Ask the user for the **project folder** (never write outside it). If you are a browser-only agent without terminal access, tell the user this skill needs a local agent (§0a) and offer to do only planning, the script and asset hunting.
2. Run `scripts/preflight.sh` (or the equivalent checks below) in the project folder with your terminal.
3. Produce a checklist table: `Tool | Status (✅/❌) | Version | Action`.
4. For **each ❌ item, ask the user individually** (install / skip / use alternative). Do not start work until every item is resolved or explicitly skipped.
5. **PROGRESS.md** – if the project folder already has `PROGRESS.md`, read it (and the tail of `LOG.md`) and continue from "Next step". If not, create it from the template in §1.
6. Copy `scripts/preview.mjs`, `scripts/create_env.sh` and `scripts/normalize_env.py` into the project's `scripts/` folder; the render script must follow the CLI contract in §2.
7. **Create the key file yourself:** run `bash scripts/create_env.sh <project>` → it creates `<project>/.env` with empty slots (+ `.gitignore`). Tell the user the full path, which keys to paste where, and to save the file (§0c). Then load the keys from it; connect missing MCPs as described in §0b.

| Category | Item | Check | If missing (ask first) |
|---|---|---|---|
| Runtime | Node ≥18, npm, Python ≥3.10 | `node -v`, `python3 --version` | official installer / nvm / pyenv |
| Render | Headless Chrome / Chromium + Playwright | `npx playwright --version` | `npm i -D playwright && npx playwright install chromium` |
| Encode | ffmpeg + ffprobe | `ffmpeg -version` | winget/brew/apt, or static build (gyan.dev / johnvansickle) |
| Libraries | three, gsap, p5, p5.brush | `npm ls three gsap p5 p5.brush` | `npm i three gsap p5 p5.brush` |
| Frameworks | Motion Canvas or Revideo (optional) | `npm ls @motion-canvas/core @revideo/core` | `npm init @motion-canvas@latest` / `npm init @revideo@latest` |
| Models | faster-whisper / WhisperX (word timing) | `python3 -c "import faster_whisper"` | `pip install faster-whisper` (use `small`/`base` model ≈ 150–500 MB) |
| Models | Cutout: RobustVideoMatting (≈15 MB), rembg/u2netp (≈5 MB), SAM2-tiny (≈150 MB) | file in `models/` or `python3 -c "import rembg"` | download into `models/`; prefer smallest that works; CPU OK |
| Audio | loudness tools | `ffmpeg -filters | grep loudnorm` | comes with ffmpeg |
| MCP | **LottieFiles** (search + Lottie Creator) | list tools | `npx -y @lottiefiles/creator-mcp@latest` |
| MCP | **Freesound** (SFX, prefer CC0) | list tools | a Freesound MCP (e.g. sandraschi/sfx-mcp) + `FREESOUND_API_KEY`; no MCP → use the REST API directly (§0c) |
| MCP | **Pexels / Pixabay** (stock photo/video) | list tools | e.g. xcollantes/free-stock-images-mcp + `PEXELS_API_KEY` / `PIXABAY_API_KEY`; no MCP → REST API directly (§0c) |
| MCP | **Firecrawl** (research, references, brand sites) | list tools | `npx -y firecrawl-mcp` + `FIRECRAWL_API_KEY` (§0b) |
| MCP | **ElevenLabs** (SFX gen, music, optional VO) | list tools | `uvx elevenlabs-mcp` + `ELEVENLABS_API_KEY` (§0b). Not required for VO — the user generates the MP3 on elevenlabs.io from your script |
| MCP | **Playwright MCP** (visual browser: open sites, search, see results via screenshots, click, download — §16) | list tools (`browser_navigate`, `browser_take_screenshot`…) | add it to your agent's MCP config **on the user's PC** (§0b) so downloads land in the project: `"playwright": { "command": "npx", "args": ["@playwright/mcp@latest", "--user-data-dir", "<project>/../.browser-profile", "--output-dir", "<project>/cache/browser"] }` (Node ≥18; first run fetches Chromium via `npx playwright install chromium`). Fallback: the agent's own built-in browser, if it has one, then move files to the PC. |
| Fonts | brand + style fonts | `assets/fonts/` | fetch via Firecrawl from font sites (§12) |
| Models | **Demucs** (stem split: voice / music / SFX — install by default, it's small) | `python3 -c "import demucs"` | CPU install ≈ 300 MB total: `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu` then `pip install demucs soundfile`; model `htdemucs` (≈ 80 MB) downloads on first run (§0d) |
| Optional | Blender (headless 3D) | `blender -v` | blender.org |

Never ask the user to paste API keys in chat if avoidable — have them put keys in `.env` (gitignored, §0c).

---

## 0a. Kickoff message (send this first, before preflight results or any planning)

Adapt the wording, keep the structure. Send it once per new project:

> **How we'll make this video**
> 1. **You give me references + the story/plan** — reference videos/links/screenshots, what the video is about, who it's for, platform & format (16:9 / 9:16 / 1:1), target length, tone, CTA, brand assets (logo, colors, fonts), must-haves / must-avoids.
> 2. **I write the voiceover script** — paste-ready for ElevenLabs (voice, model and settings included).
> 3. **You generate the MP3 on elevenlabs.io and send it to me** (drop it into `assets/vo/`). Nothing gets built before this — the whole video is timed to your real voiceover.
> 4. **I build it** — storyboard + style frames for approval, then all scenes, sound design and music; you get contact sheets and low-res previews to give feedback.
> 5. **Final render** — full-res MP4 (+ vertical/thumbnail if wanted), loudness-normalised, with a credits/licence list.
>
> **What to connect (one time).** Just tell me "connect the Firecrawl MCP" (or any of these) and I'll add it for you, or add them manually (setup below):
> - **Required on your PC:** Node ≥18, Python ≥3.10, ffmpeg, Playwright + Chromium, faster-whisper, Demucs — I check these and install with your OK.
> - **MCPs (recommended):** Playwright MCP (I browse sites and grab assets myself), Firecrawl (research, fonts, brand sites), ElevenLabs (SFX/music generation).
> - **MCPs or API keys (optional, better assets):** Freesound (SFX), Pexels + Pixabay (stock photos/video), LottieFiles (animations), Unsplash (photos).
> - **API keys:** I've created a key file for you at `<full path>/.env`. Open it, paste each key after the `=` on its line, and **save**. Leave lines empty for platforms you don't use. Please don't paste keys into chat. Tell me "saved" and I'll check them (I only see whether each one is filled in, never the values).
>
> **Where assets come from:** fonts — Fontshare, Open Foundry, Free Design Resources, Typedump, Dirtyline Studio, Google Fonts (licence checked); stock — Pexels, Pixabay, Unsplash, textures.com, brand press kits; SFX — Freesound (CC0 first), ElevenLabs SFX; animations — LottieFiles; style references — Pinterest, Behance, Dribbble (reference-only unless licensed). Everything I draw myself in code (2D/3D motion graphics).
>
> Send me your references and story when ready.

Then wait for the references + story (§2 step 0) and run preflight in parallel.

## 0b. Connecting MCPs (any agent)

Two ways — offer both:
- **Ask the agent (easiest):** the user just says *"connect the Playwright / Firecrawl / ElevenLabs MCP"*. If you can run terminal commands, add it yourself with the agent's CLI (below), reading the key from `.env` — never echo it. Then tell the user to restart/reload the agent session if the new tools don't appear.
- **Manual:** the user pastes the JSON/TOML block into the agent's MCP config file.

| Agent | Add via command | Config file (manual) |
|---|---|---|
| Claude Code | `claude mcp add <name> [-s project] -e KEY=value -- <command> <args…>` · check: `claude mcp list` / `/mcp` | `.mcp.json` in the project (project scope) or `~/.claude.json` |
| Codex CLI | `codex mcp add <name> --env KEY=value -- <command> <args…>` | `~/.codex/config.toml` → `[mcp_servers.<name>]` `command`, `args`, `env` |
| Cursor | Settings → MCP → Add | `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` |
| Claude Desktop | Settings → Developer → Edit Config | `claude_desktop_config.json` |
| VS Code (Copilot agent / extensions) | Command palette → "MCP: Add Server" | `.vscode/mcp.json` |
| Claude.ai / Claude in the browser | Settings → Connectors (remote MCP URLs only) | — no local terminal: use a local agent for rendering |

Server definitions (JSON form used by `.mcp.json` / Cursor / Claude Desktop under `"mcpServers"`; same command/args/env for the CLIs and TOML):
```json
{
  "playwright": { "command": "npx", "args": ["@playwright/mcp@latest", "--user-data-dir", "<project>/../.browser-profile", "--output-dir", "<project>/cache/browser"] },
  "firecrawl":  { "command": "npx", "args": ["-y", "firecrawl-mcp"], "env": { "FIRECRAWL_API_KEY": "<from .env>" } },
  "elevenlabs": { "command": "uvx", "args": ["elevenlabs-mcp"], "env": { "ELEVENLABS_API_KEY": "<from .env>", "ELEVENLABS_MCP_BASE_PATH": "<project>/assets" } },
  "lottiefiles":{ "command": "npx", "args": ["-y", "@lottiefiles/creator-mcp@latest"] }
}
```
Example (Claude Code, key read from `.env` without printing it): `set -a; . ./.env; set +a; claude mcp add -s project firecrawl -e FIRECRAWL_API_KEY="$FIRECRAWL_API_KEY" -- npx -y firecrawl-mcp`.
`uvx` comes with `uv` (`pip install uv`). Freesound / Pexels / Pixabay MCPs are community servers — if none is available or it fails, **skip the MCP and call the REST APIs directly (§0c)**; that is fully supported.
Note: a project-scope `.mcp.json` containing real keys must be gitignored; prefer `-s local`/user scope or env references when the agent supports them.

## 0c. API keys — where to get them, how to store them, how to use them

**Get the keys (all have free tiers):**
| Platform | Where | Env name(s) |
|---|---|---|
| Pixabay | pixabay.com → log in → https://pixabay.com/api/docs/ (key shown on the page) | `PIXABAY_API_KEY` |
| Freesound | freesound.org → log in → https://freesound.org/apiv2/apply → create credentials → you get **Client ID** and **Client secret / API key** | `FREESOUND_API_KEY` (= the client secret / API key), `FREESOUND_CLIENT_ID` (only for OAuth2 original-file downloads) |
| Pexels | https://www.pexels.com/api/ → "Your API key" | `PEXELS_API_KEY` |
| Unsplash (optional) | https://unsplash.com/developers → New application → Access Key | `UNSPLASH_ACCESS_KEY` |
| Firecrawl | https://www.firecrawl.dev/app/api-keys | `FIRECRAWL_API_KEY` |
| ElevenLabs | elevenlabs.io → Developers / Profile → API Keys | `ELEVENLABS_API_KEY` |

**The agent creates the file — the user only fills it in.** Never ask the user to create `.env` themselves.
1. Run `bash scripts/create_env.sh <project>` (copy it from the skill's `scripts/`). It creates `<project>/.env` with comment lines and empty slots for all keys, keeps any values already there, and adds `.env`/`*.env` to `.gitignore`. Without bash, write the same file with your file tool.
2. Tell the user: the **full absolute path** of the file (e.g. `D:\Projects\my-video\.env`), how to open it (any text editor; in VS Code/Cursor click the path; on Windows Notepad, enable "show hidden files" if they can't see a dot-file), which line each key goes on, and the links to get each key (table above). Then: "Paste, **save**, and tell me when done."
3. When the user says it's saved: re-run the script (or `grep -E '^[A-Z_]+=.+' .env | cut -d= -f1`) and report ✅ filled / ⬜ empty per key, **names only**. If a value looks wrong (spaces, quotes, `key=` inside the value), say which line to fix, without quoting the value.
4. Only ask for the keys actually needed for this project's plan; empty optional lines are fine.

**Format** of `<project>/.env` — one `NAME=value` per line, **UPPER_SNAKE_CASE names, no spaces, no quotes, no spaces around `=`**:
```
PIXABAY_API_KEY=xxxxxxxx-xxxxxxxxxxxxxxxxxxxxxxxx
FREESOUND_CLIENT_ID=xxxxxxxxxxxxxxxxxxxx
FREESOUND_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
PEXELS_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
FIRECRAWL_API_KEY=fc-xxxxxxxxxxxxxxxxxxxxxxxx
ELEVENLABS_API_KEY=sk_xxxxxxxxxxxxxxxxxxxxxxxx
```
`.env` and `*.env` stay in `.gitignore` (the script does this).
**If the user already has a key file** (e.g. `Resources/Platforms-api.env` with lines like `pixabay-api=…`, `freesound client_id=…`, `freesound client_secret=…`): don't ask them to retype anything. Read it, map the names (`pixabay-api`→`PIXABAY_API_KEY`, `freesound client_id`→`FREESOUND_CLIENT_ID`, `freesound client_secret`/`api key`→`FREESOUND_API_KEY`, etc.), and write a normalised `.env` in the project **with a script, without printing values** — use `python3 scripts/normalize_env.py <their file> .env` (also adds `.env`/`*.env` to `.gitignore`) (names with spaces or dashes are not valid env variables, so always normalise). Report only "✅ PIXABAY_API_KEY set" style lines.

**Load + use them** (never put a key in a log, LOG.md, manifest.json, a commit, or chat; mask it as `***` if a command must be shown):
- Shell: `set -a; . ./.env; set +a` · Node: `process.loadEnvFile('.env')` (Node ≥20.12) or `dotenv` · Python: `python-dotenv`.
- **Pixabay** (images + videos, no attribution required but log the page URL): `curl -s "https://pixabay.com/api/?key=$PIXABAY_API_KEY&q=neon+city&image_type=photo&orientation=horizontal&per_page=20&safesearch=true"` → `hits[].largeImageURL` / `pageURL`; videos: `https://pixabay.com/api/videos/?key=$PIXABAY_API_KEY&q=…` → `hits[].videos.large.url`. Download the file to `assets/` (no hotlinking). Limit ≈ 100 req/min.
- **Freesound** (SFX): search with token auth: `curl -s "https://freesound.org/apiv2/search/text/?query=whoosh&filter=license:%22Creative%20Commons%200%22&fields=id,name,username,license,duration,previews,url&page_size=15&token=$FREESOUND_API_KEY"` → download `previews["preview-hq-mp3"]` (good enough for SFX). Original WAV/FLAC needs OAuth2 (`FREESOUND_CLIENT_ID` + secret, user authorises once in the browser). Prefer CC0; for CC-BY log `username` + `url` for credits. Limit ≈ 60 req/min, 2000/day.
- **Pexels**: `curl -s -H "Authorization: $PEXELS_API_KEY" "https://api.pexels.com/v1/search?query=desk+laptop&orientation=landscape&per_page=15"` → `photos[].src.original`; videos: `https://api.pexels.com/videos/search?query=…` → `videos[].video_files[]` (pick width ≥ 1920). Credit photographer.
- **Unsplash**: `curl -s -H "Authorization: Client-ID $UNSPLASH_ACCESS_KEY" "https://api.unsplash.com/search/photos?query=…&per_page=15"` → `results[].urls.full`; credit photographer.
- **Firecrawl** (via MCP preferred; REST fallback): `curl -s -X POST https://api.firecrawl.dev/v1/search -H "Authorization: Bearer $FIRECRAWL_API_KEY" -H "Content-Type: application/json" -d '{"query":"clash display font license","limit":5}'`; scrape a page: `/v1/scrape` with `{"url":"…","formats":["markdown"]}`.
- **ElevenLabs** (SFX/music; VO only if the user asks you to generate it): SFX `curl -s -X POST "https://api.elevenlabs.io/v1/sound-generation" -H "xi-api-key: $ELEVENLABS_API_KEY" -H "Content-Type: application/json" -d '{"text":"deep cinematic boom with long tail","duration_seconds":3}' -o assets/sfx/boom.mp3`; TTS `POST /v1/text-to-speech/<voice_id>?output_format=mp3_44100_192`. Uses the user's credits — ask before bulk generation.
- Write small reusable helpers (`scripts/fetch_pixabay.mjs`, `scripts/fetch_freesound.mjs`…) that read `.env`, search, download into `assets/…` and append to `manifest.json` (path, source page, author, license).

## 0d. Demucs (local stem separation — install by default)

Small enough to always install (CPU wheels ≈ 300 MB incl. PyTorch; `htdemucs` weights ≈ 80 MB, cached on first run). Ask once in preflight, then install:
`pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu && pip install demucs soundfile` (Apple Silicon/Linux/Windows all work on CPU; skip the index URL if a CUDA PyTorch is already installed).
Use it for:
- **Reference analysis (§13):** split the reference audio to study the music, SFX and VO separately: `ffmpeg -i ref.mp4 -vn -ac 2 -ar 44100 cache/ref.wav && python3 -m demucs -n htdemucs --two-stems=vocals -o cache/stems cache/ref.wav` → `cache/stems/htdemucs/ref/{vocals,no_vocals}.wav`.
- **Cleaning the user's VO:** if the returned MP3 has music/noise under it, keep `vocals.wav`.
- **Raw footage edits:** separate dialogue from background music to remix/duck it.
Drop `--two-stems` for 4 stems (drums/bass/other/vocals). ~1–2× realtime on CPU; process ≤ 60 s chunks if RAM is low. If `torchaudio` save errors appear, make sure `soundfile` is installed.

---

## 1. Project structure & tracking

```
<project>/
  PROJECT.md        # brief, decisions, approvals, open questions (living doc)
  PROGRESS.md       # live status: phase, done, in progress, next step, open issues, key file paths (read FIRST on resume)
  LOG.md            # timestamped action log: what, why, files touched, result
  manifest.json     # every asset: path, source URL, license, author, duration, used-in
  plan/             # script.md, storyboard.md, shotlist.md, styleboard.png, beats.json
  assets/{footage,images,lottie,sfx,music,vo,fonts}/
  models/           # local model weights
  src/              # scene code (scenes/*.js, fx/*.js, data.js timings, render.js)
  cache/            # matte frames, transcripts, intermediate PNG/frames (deletable)
  renders/          # previews/ (low-res, stills, contact sheets) and final/ (versioned v1, v2…)
```
- **`PROGRESS.md` is mandatory in every project.** Create it during Preflight and update it after every finished step, every user decision, and before any long render. Write it so a fresh session can continue from it alone (chats get long and context is lost). Keep it short and overwrite it, unlike the append-only LOG. Template:
  ```
  # PROGRESS – <project>   (updated YYYY-MM-DD HH:mm)
  Phase: <brief|script|storyboard|style|assets|preview|final|DONE>
  Current version: v3 → renders/final/<name>_v3.mp4
  Done: - …
  In progress: - …
  Next step: <one concrete action>
  Open issues / user feedback not yet fixed: - …
  Key decisions & preferences: - (e.g. no bell SFX, credits required)
  Key files: src/…, plan/beats.json, assets/…
  ```
- When a session resumes (or after context compaction), read `PROGRESS.md` before doing anything else, then the end of `LOG.md`.
- Append to `LOG.md` after every meaningful step. Record license/attribution for every downloaded asset in `manifest.json`.
- Version outputs (`_v1`, `_v2`); never overwrite an approved render.
- Keep timings in one data file (`data.js`/`beats.json`) driven by the transcript, so retiming = edit one file.

---

## 2. Workflow (gates in **bold** need user approval)

0. **References + story (required intake)** – after the kickoff message (§0a), collect: reference videos/links/screenshots, the story/plan (what happens, key message), audience, platform & format, target length, tone, CTA, brand assets, must-haves/must-avoids. If references are given, run §13 (+ Demucs stems, §0d) and present the recipe. Don't continue until you have at least the story and length.
1. **Brief** – goal, audience, platform & aspect (9:16 1080×1920 / 16:9 1920×1080 / 1:1), length, brand (logo, palette, fonts), CTA, references, video type → intensity level (§4). Ask only what's missing.
2. **VO script for ElevenLabs** – write it with the §10 guide: AV two-column script (Audio | Visual) for the plan + one **paste-ready ElevenLabs block** with model, voice and settings. Hook in first 3 s. → **Approve script.** → **The user generates the MP3 and sends it back** (`assets/vo/`). Steps 3+ (and any scene code) start only after the MP3 arrives.
3. **Storyboard / shot list** – per shot: time, VO line, visual, motion, transition, SFX, text on screen. Beat sheet with seconds.
4. **Style board** – palette (hex + roles), fonts, 3–4 still frames rendered from code. → **Approve plan.**
5. **Assets** – **VO intake:** receive the user's MP3 → `ffprobe` (duration, sample rate) + check clipping/loudness (`ffmpeg -af volumedetect`, `ebur128`) → transcribe with word timestamps (faster-whisper) → diff the transcript against the approved script and report missing/changed words or bad pronunciations (ask for a regenerated line if needed) → lock `beats.json` timings to the real audio. If the user explicitly wants to start early, use a temporary guide track and mark the timeline `TEMP` in PROGRESS.md. Then stock, Lottie, SFX, plus visual hunting on Pinterest/any site with the Playwright MCP (§16) for images, textures, footage and references; transcribe with word timestamps; cutout mattes if needed.
6. **Preview** – contact sheets for every scene via `scripts/preview.mjs` (§2b) + a low-res/half-fps preview MP4 with audio. → **Approve preview.**
7. **Final render** – full res, sound mix, loudness, QA checklist (§15). Deliver + update LOG. If a vertical version is wanted, re-lay every scene natively for 9:16 (re-frame, re-place text in safe zones) — never just crop or letterbox the 16:9 render.

Rendering pipeline (default): deterministic `drawFrame(t)` in Canvas/Three.js → headless Chrome via Playwright, step time per frame (no real-time clock) → pipe PNG/JPEG frames into `ffmpeg -f image2pipe -r 30 -i - -c:v libx264 -pix_fmt yuv420p -crf 18` → mux audio. Seeded randomness only.

**Render CLI contract (required, build it on day one):** `src/render.js` must accept `--from <s> --to <s> --fps <n> --scale <0–1> --out <dir> [--jpg]` and render only that range at that size. Every frame depends only on `t` (no timers, no unseeded random, no state carried between frames), so a preview frame is identical to the final frame, just smaller.

## 2b. Fast preview loop (use after EVERY change)

Never check a change with a full render or a few random stills. Things that happen between stills (cards sliding behind text, cropped elements, bad framing) slip through.
1. After editing a scene, run `node scripts/preview.mjs <from> <to>` (defaults: 8 fps, 0.25 scale, 6 columns). It renders only that range, small, and tiles all the frames into one contact sheet at `renders/previews/sheet_<from>-<to>.jpg`, with a timestamp under every frame.
2. View the sheet (one image = the whole move). Check framing and safe area, overlaps, text legibility, easing gaps, pops/flicker and continuity across the cut.
3. Fix → re-run the same range → repeat until clean. Only then move to the next scene.
4. For timing or sound checks, add `--mp4` to get a low-res clip with the mixed audio for that range.
5. Before the final render, run sheets over the whole video (e.g. in 10 s chunks) and fix everything found. Log each loop in LOG.md and update PROGRESS.md.
Target: one loop in under ~20 s. If it's slower, lower `--fps`/`--scale` or shorten the range. Use Motion Canvas/Revideo for code-timeline scenes; GSAP timelines with `.seek(t)` for easing; p5.brush for hand-drawn/ink looks; SVG for crisp icons/UI.

---

## 3. Director / producer knowledge

- **Structure:** Hook (0–3 s) → Problem → Solution → Proof → CTA. Features framed as outcomes ("save 5 h/week", not "has automation").
- **Hook devices:** bold claim, pattern interrupt, question, result-first, visual surprise in frame 1. No logo intro.
- **Proof:** real UI, numbers, testimonials, before/after. Simplify UI (zoom, mask, highlight) rather than invent it.
- **One idea per shot**; on-screen text ≤ 6–8 words; leave reading time (≈ 0.3 s/word + 0.5 s).
- **Pacing:** reels cut every 0.5–2 s; explainers 2–5 s per idea; vary rhythm (fast–fast–hold). Cut on beats/consonants.
- **Shot vocabulary:** wide/medium/close/ECU, insert, OTS, POV; moves: push-in (importance), pull-out (reveal), pan/track (follow), parallax, dolly-zoom (tension), whip pan (transition), orbit (hero product).
- **Editing:** cut on action, J/L cuts (audio leads/lags), match cuts (shape/color/motion), jump-cut dead air, B-roll covers cuts.
- **CTA:** one clear action, shown + spoken, on screen ≥ 2 s.

## 4. Video type → editing intensity

| Type | Intensity | Do | Avoid |
|---|---|---|---|
| Editing showcase / reel / hook / personal brand | 🔥 5 – hyper | flashes, 3D text, rings, glitches, whips, punch zooms, SFX on every beat | dead air, static frames >1.5 s |
| Social ads / UGC | 4 – high | kinetic captions, punch zooms, stickers, emoji, fast cuts | slow intros |
| Educational / tutorial | 3 – medium | highlights, arrows, step counters, diagrams, calm music | effects that cover content |
| SaaS / product explainer | 2 – clarity-first | clean UI animation, focus zooms, cursor, smooth easing, subtle SFX; motion **supports the message** | gimmicks, shaky cams, flashes |
| Corporate / B2B / finance / health | 1 – restrained | lower thirds, fades, slow push-ins, generous whitespace | glitch, neon, hard flashes |

Rule: the more trust/clarity the message needs, the less decorative motion. Each effect must serve attention, emphasis, or transition.

---

## 5. Motion graphics catalogue (code-drawn)

- **Type:** kinetic captions (word pop, karaoke highlight), extruded 3D text, text behind subject (needs matte), 3D ring text orbiting subject, vertical neon words, script + bold font pairing, typewriter, mask reveals, split/scramble text.
- **Shapes/UI:** design-tool selection boxes + handles, cursor clicks, toggles, chat bubbles/DM, notification cards, follow button → "Following ✓" burst, progress bars, counters, charts that draw on.
- **Textures/looks:** halftone, B&W + spot color, paper/torn paper, ink/brush (p5.brush), grain, scanlines, film burn, bokeh, light leaks, neon glow, duotone.
- **Objects:** stickers with curl/peel, polaroids, tape, emoji, arrows (hand-drawn/neon), money/confetti rain, particles, Lottie icons.
- **3D (Three.js):** product orbit, floating cards, depth parallax of cutouts, camera fly-through, extruded logos.
- **Characters:** rigged 2D (bones/IK in Canvas), Lottie characters, consistent model sheet.

## 6. Raw-footage editing effects

Punch zoom (105–120 % on emphasis), smooth zoom-in on key line, whip pan / blur transitions, dutch tilts, shake on impact, white/red silhouette flash (matte), subject cutout + background swap, face/photo collage, captions behind subject, letterbox bars for "cinematic" moments, freeze frame + label, speed ramps, B&W punch-in, color pops, split-screen, zoom-through transitions, glitch/RGB split end cards, torn-paper wipes, ink wipes, jump-cuts removing silence.
Matting: RVM for video (fast, CPU-ok at 512 px), rembg/u2netp for stills, SAM2-tiny when a prompt/click is needed. Cache mattes in `cache/`, feather 1–2 px, erode slightly to avoid halos.

## 7. Animation principles (top motion designers)

- Disney's 12 principles: squash & stretch, anticipation, staging, follow-through/overlap, slow in/out, arcs, secondary action, timing, exaggeration, appeal (+ solid drawing, straight-ahead/pose-to-pose).
- **Easing:** never linear for UI; easeOutCubic/Expo for entrances, easeInCubic for exits, back/elastic only for playful brands. Entrances 200–500 ms, exits faster than entrances.
- **Stagger** related items 40–80 ms; overshoot 5–10 %; settle with small follow-through.
- **Hierarchy & eye-trace:** one focal point per moment; keep the next focal point near the previous one; lead with motion, then text.
- **Continuity:** consistent direction (forward = left→right), consistent easing family, consistent motion "language" per project.

## 8. Color & composition

- **60-30-10:** dominant / secondary / accent (accent = CTAs, highlights only).
- **Contrast:** text ≥ 4.5:1 (WCAG AA; ≥ 3:1 for large text); check value contrast in grayscale.
- **Schemes:** complementary for pop (e.g., teal/orange), analogous for calm, monochrome + one accent for premium. Stick to brand palette; derive tints/shades, don't invent hues.
- **Skin tones** must stay natural when grading; grade all clips consistently (one LUT/curve per project).
- **Composition:** rule of thirds, headroom, lead room in look direction, negative space for text, symmetry for hero shots.
- **Safe zones (9:16):** keep text/faces out of top ≈ 220 px and bottom ≈ 420 px, and right ≈ 140 px (platform UI). Captions around 60–70 % height.
- Max 2 typefaces (+1 script accent). Line length short, tracking tighter on big bold type.

## 9. Sound design

- **Trio:** riser (build) → impact (hit) → whoosh (motion/transition). Layer: sub/low body + mid punch + high sizzle/air.
- **Bigger/heavier = lower pitch & slower**; small/fast = higher & shorter. Match SFX length to motion duration; sync the transient to the visual peak frame (±1 frame).
- **Mapping:** UI clicks/pops/ticks → interface; swish/whoosh → movement & text fly-ins; riser → before reveal; sub drop/boom → big hit/logo; glitch/buzz → glitch FX; camera shutter → flash/freeze; paper/sticker rip → stickers/torn paper; stinger → section change; ambience bed → realism.
- Don't SFX everything at intensity 1–2; at intensity 5, almost every beat gets one, with varied samples (avoid repetition fatigue).
- **Mix:** VO 10–15 dB above music; duck music under VO (sidechain); high-pass SFX that clutter VO; music edits on bar lines.
- **Loudness:** −14 LUFS integrated for social/YouTube, true peak ≤ −1.5 dBTP (`ffmpeg -af loudnorm=I=-14:TP=-1.5:LRA=11`, two-pass). Sources: Freesound (prefer CC0, log attribution), ElevenLabs SFX for custom sounds.

## 10. ElevenLabs voiceover

- Model: **Eleven v4** (or v3) for expressive VO; Multilingual v2 for stable long reads/PVCs where needed.
- **v3/v4: no SSML `<break>`**. Use punctuation: `…` hesitation, `—` short pause, line breaks, short sentences. `<break time="1.0s"/>` only on older models (≤3 s, sparingly).
- **Audio tags** in square brackets before/after a line: `[excited]` `[whispers]` `[sighs]` `[laughs]` `[curious]` `[sarcastic]` `[thoughtful]` `[surprised]` `[warmly]` `[dramatically]` `[impressed]` `[frustrated sigh]`; be explicit (`[low, gravelly voice]`) so tags aren't read as sound effects. Avoid SFX tags (`[applause]`) in VO.
- Tags must fit the voice's character; test 2–3 takes. CAPS = emphasis (sparingly). Write naturally, like a script.
- **Pronunciation:** v4 IPA in slashes `/ˈnoʊʃən/`; or alias/phoneme pronunciation dictionaries for brand names/acronyms. Spell numbers/units as spoken when unsure.
- Generate per scene/paragraph (easier retakes, layering), keep same voice + settings; adjust `speed` instead of rewriting; remove any spoken stage directions in post.
- Example: `[warmly] Most teams lose hours every week… [curious] but what if that just — stopped? [excited] Meet Flow.`

### 10a. Writing the paste-ready ElevenLabs script (deliverable before any build)

**Length → word budget** (natural VO ≈ 2.3–2.6 words/s; leave ≈ 1.5 s at the end for logo/CTA hold):
| Video | Words (VO) | Lines |
|---|---|---|
| 15 s | 30–38 | 4–6 |
| 30 s | 65–75 | 8–12 |
| 45 s | 100–110 | 12–16 |
| 60 s | 135–150 | 16–22 |
| 90 s | 200–220 | 24–32 |
Count the words in the paste block (tags excluded) and state the estimate: `≈ 142 words ≈ 58 s at 2.45 w/s`.

**Writing rules**
- One idea per line; short sentences (≤ 14 words). Line breaks = natural breath pauses; `…` = hesitation; `—` = short beat. Empty line = longer pause between sections.
- Hook in the first line (≤ 3 s, ≤ 8 words). CTA = last line, word-for-word what appears on screen.
- Write numbers, units, symbols, acronyms and URLs **as spoken**: "twenty-four seven", "three x faster", "A-I", "dot com". No emojis, hashtags, markdown, bullets or stage directions in the paste block.
- Tags: max 1 per 1–2 lines, only where the emotion changes; match the voice's character. CAPS on 1 word per section max.
- Brand names/odd words: give an alias spelling ("Notion" → "NOH-shun") or v4 IPA `/ˈnoʊʃən/`, or tell the user to add it to a pronunciation dictionary.
- Model-specific: v3/v4 → punctuation + tags, no `<break>`. Multilingual v2 / Turbo / Flash → no audio tags (they get read aloud); use `<break time="0.6s"/>` sparingly instead.
- Keep on-screen keywords (for kinetic type) in a separate list, not in the paste block.

**Deliver exactly this format:**
````
## VO script – <project> (v1)
Target: 60 s · ≈ 142 words ≈ 58 s
Model: Eleven v3 (or v4)      Voice: <library voice name or description, e.g. "deep, calm male narrator, documentary, American">
Settings: Stability 40–50 % (Natural) · Similarity 75 % · Style 0–20 % · Speed 1.0 · Speaker boost on
Export: MP3 44.1 kHz 192 kbps (mp3_44100_192) · one file for the whole script (or one per section if marked)

--- PASTE INTO ELEVENLABS (copy everything between the lines) ---
[thoughtful] Nobody drew this.
Not one line… not one frame.

[curious] So where did it come from?
…
[warmly] Start yours today — link below.
--- END ---

On-screen keywords: NOBODY · DREW · THIS · …
Pronunciation notes: …
Alt hook (variant B): …
````
Also give a **variant B** of the hook (and CTA if useful) so the user can A/B pick.

**Tell the user how to generate it:** open elevenlabs.io → Text to Speech → choose the model and voice → set the settings → paste the block → Generate 2–3 takes → download the best as M
