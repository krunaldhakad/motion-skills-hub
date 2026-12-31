---
name: motion-library-skill
description: "Use when working with ronkenx9/motion-library-skill (motion-design) \u2014 An agent skill for Claude Code and Codex: study great motion design, then invent original work instead of copying references. Includes 2 skills such as launch-storyboard, motion-library."
---

# ronkenx9/motion-library-skill

## Overview

An agent skill for Claude Code and Codex: study great motion design, then invent original work instead of copying references.

- **GitHub:** `https://github.com/ronkenx9/motion-library-skill`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/ronkenx9__motion-library-skill`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/motion-library-skill`
- **Category:** `motion-design`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/ronkenx9__motion-library-skill` (activate or run `/home/antigravity/motion-skills-hub/venvs/ronkenx9__motion-library-skill/bin/python`)

### Installed Manifests & Tooling

- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/ronkenx9__motion-library-skill`

## Detailed Skill Instructions (From Repository)

### Source: `launch-storyboard/SKILL.md` (`launch-storyboard`)

Preserved copy: `subskills/launch-storyboard/skill.ref.md`

> Storyboard a product launch video the way a web designer builds a site. Covers the brief and target customer, picking a hook (provocation, bold promise or story), a retention arc, the storyboard type (2D with no footage, or founder-led), and Map, Cut, Colorize, which includes finding and downloading the product's real UI library online and cutting it into bite-sized UI pieces. Ends with 4–6 poster-grade 1920×1080 frames and a creative direction for pacing and transitions. Use it for "storyboard", "launch video", "plan the frames", "board this", or before building any product film in HyperFrames.

# Launch storyboard (web designer's method)

A storyboard is 4–6 artsy 1920×1080 "website sections" that tell one short story about one product flow. Website skills transfer straight across: type, composition, contrast and colour. The skill people usually lack is timing, and micro-interaction work covers most of it.

Route afterwards: the owner's video rules still apply. Run `video-creative-draft` (house rules, lane), take motion ideas from `motion-library`, then build in `hyperframes`. This skill produces the board those steps build from.

## 1. Brief: know the product and who it's for
Don't start without these. Ask the client, or find them yourself.
- **Customer:** who the product is for, and what they're angry about or want.
- **Product:** one main flow. Get a walkthrough of that one feature and ask why it helps.
- **Goal and CTA:** what the viewer should do at the end, such as a URL, a download or a waitlist.

Write these in `BRIEF.md`. If any of them is a guess, mark it as a guess.

## 2. Hook: push one interest button
Pick one hook and write it in a single line. Weigh all three first.
1. **Provocation:** annoy everyone except the target customer, for example "every AI browser does X wrong".
   - Only use this when the product can prove the claim on screen.
   - Never aim it at an established company the brand needs to stay friendly with.
2. **Bold promise:** a measurable claim the video then proves, for example "as smart as the frontier models, 20× faster".
   - The claim must come from the brief. Never invent numbers.
3. **Story:** a cinematic, emotional arc. Hard to do; pick it only when the brand already lives there.

## 3. Retention arc
Hook → problem (what the alternatives make you suffer) → solution (the product, one flow) → payoff (the one surprising thing it does) → trust (security, privacy, free tier, whatever the customer worries about) → CTA.

Each beat is one frame or a short run of frames. Explaining the topic in detail is what keeps people watching, so show the real mechanics.

## 4. Pick the storyboard type
- **2D with no footage:** UI pieces, type, colour and motion. The default.
- **Founder-led explainer:** founder footage with UI overlays. Use it when the founder is the credibility. Needs footage from the client.

Anything with a film crew is out of scope.

## 5. Map, Cut, Colorize

### Map
Draw the one main flow as boxes: screen → action → result.

### Cut: get the real UI first
Never invent UI. Find the product's real UI library and download it.

**Step 1.** Ask the client for their UI library, design system or Figma file. With the right setup it's a goldmine.

**Step 2. Search online yourself**, in this order. Use WebSearch, and the built-in browser to download.

| Order | Where to look | What to grab |
|---|---|---|
| 1 | The product's own site: `/brand`, `/press`, `/media-kit`, `/design`, `/design-system` | logos, colours, fonts, product screenshots |
| 2 | A public design-system or Storybook site, e.g. `storybook.<domain>`, `design.<domain>`, "<product> design system" | components with their exact styling |
| 3 | GitHub: the company's org, searching for `ui`, `design-system`, `components`, `storybook` | component code and tokens, under its licence |
| 4 | npm: "@<company>/ui" and similar packages | the published component library |
| 5 | Figma Community: "<product> UI kit" (only official or clearly licensed files) | full screens and components |
| 6 | App store screenshots, the product's docs and changelog images | real screens of the flow |
| 7 | Live capture of the product: `npx hyperframes capture <url> --json`, or browser screenshots | pixel-true screens |

**Step 3. Save it to the project** under `ui/source/`, with one line per item in `ui/UI-SOURCES.md`: URL, what it is, licence or permission, date.
- If the licence is unclear, use it only as reference for rebuilding, and say so.
- Never use another company's UI as if it were the client's.
- If nothing official exists, rebuild the UI from live captures. Copy the real layout, don't invent features.

**Step 4. Cut the library into bite-sized UI pieces** in `ui/cuts/`: one card, one button state, one chart, one message, one row.
- Never put a whole dashboard on one screen.
- Pick the pieces that show the most interesting parts of the flow, and the payoff above all.

### Colorize
- Put the cuts onto poster-style layouts, with bold type, unusual compositions and colour contrast between sections.
- Add gradients, zooms, depth and transitions. Take inspiration from award-winning websites and from `motion-library`.
- Keep contrast between neighbouring frames (light/dark, wide/close, type/UI) so attention resets every beat.

## 6. The frames
Make 4–6 frames at 1920×1080, one per beat of the arc, built in HTML and snapshotted with HyperFrames or rendered with `canvas-design`.
- Use the brand's real type, colours, logo and UI cuts.
- Under each frame write one line: what moves, and how it connects to the next frame.
- Show the sheet to the owner and wait for the pick before animating.

## 7. Creative direction
For 2D product videos the brand caps the look, so the direction lives in three things.
- **Pacing:** where it's fast, where it holds, and which beats land on the music.
- **Transitions:** one family of moves repeated as the film's signature, such as colour waves, a UI piece that becomes the next scene, or match cuts.
- **Visual tropes:** one recurring object or device that ties the frames together.

Write all three as one short paragraph in `STORYBOARD.md`, along with the arc, the hook line, the frames list and the UI sources.

## Done when
`BRIEF.md`, `ui/UI-SOURCES.md`, `ui/cuts/`, the 4–6 frames and `STORYBOARD.md` exist, every UI piece traces back to a real source, and the owner has picked the board. Then hand off to `video-creative-draft` and `hyperframes`.

### Source: `motion-library/SKILL.md` (`motion-library`)

Preserved copy: `subskills/motion-library/skill.ref.md`

> Use this when building or growing a library of motion-design techniques from real brand videos, when breaking down a motion reference shot by shot, or when turning that library into an original storyboard or concept for a brief, and when building a whole film from references (picking refs per beat, Blender staging, transitions, and sound taken from what the references play on the same events). Do not use it to copy a reference.

# Motion library: learn why great motion works, then invent

The goal is not to copy reference videos. Learn why great motion works, then invent original moves that still clear that bar.

## First-Time Onboarding & Tool Check

When a user is new to `motion-library` (or starting in a new environment / project), run `scripts/onboard.sh` first:
- It explains the 4 workflows (Grow Library → Study → Ripomatic → Original Film).
- It checks required & recommended tools (`ffmpeg`, `ffprobe`, `yt-dlp`, `python3`, `numpy`, `Blender`, `Google Chrome`, `node`, `uv`, `gemini-api`) and prints exact install commands for anything missing before any work fails mid-run.

Load these files when you need them (paths are relative to this skill folder):

- `references/principles.md` — ten evidence-backed principles and the remix operators
- `references/technique-families.md` — families grouped by use (hook, feature, explainer, social proof, end card), with After Effects, Blender and code recipes
- `references/premium-sound.md` — what brand mixes measure like, and how to build premium sound
- `brand/BRAND.md` — the skill's own identity (twin-stars logo, colours, type, the stripes-are-the-past rule) with ready SVG/PNG files
- `references/preflight-checklist.md` — rules and the checklist to run before every storyboard or render
- `references/breakdown-template.md` — the breakdown file format
- `references/reference-to-film.md` — the end-to-end way a film is built from references (X "2.7"): pick refs per beat, ripomatic, frame-by-frame study, assets first, Blender staging, transitions, pacing, delivery, owner rules
- `references/sound-from-references.md` — pick each sound effect from what the references play on the same event; place cues in scene time; mix numbers
- `scripts/onboard.sh` — first-time onboarding guide + checks required/recommended tools (`ffmpeg`, `yt-dlp`, `Blender`, `Chrome`, `numpy`, `gemini-api`) and suggests installs if missing
- `scripts/fetch.sh`, `scripts/extract.sh`, `scripts/analyze_sound.py` — download (incl. `--audio-only` fast-path), frame (macOS-safe even without `drawtext`), and measure tempo, onsets, spectral bands, quiet pockets, and classified SFX hits
- `scripts/ingest.sh` — one-command pipeline (`fetch.sh` → `extract.sh` → `analyze_sound` → raw MP4 cleanup)
- `scripts/make_ripomatic.py` — frame-accurate ripomatic stitcher from `shots.txt` (validates bounds, resets PTS, normalizes to 1080p30, checks motion variance so clips never freeze, optionally muxes BG audio + builds 6×4 sheet)
- `scripts/rebuild_index.py` — rebuild `CATALOG.md` + `techniques.tsv` from `breakdowns/*.md`, and query techniques by `--query`, `--use`, or `--category`
- `scripts/scan_sfx_refs.py` — find the sound hits in reference windows, tag their kind, save the frame at each hit (pair sound with event)
- `scripts/beat_grid.py` — tempo + first beat of a music window, so scenes can be authored in whole beats
- `scripts/blender_xfx.py` — Blender helpers: `sweep()` gradient text reveal, `retime()` slow/speed a whole scene incl. image sequences
- `scripts/gradient_wipe.py` — full-screen gradient light-band wipe between two clips
- `scripts/build_index.py` — writes `library/films.json` and `library/stats.json` from the references and your library's CATALOG.md; the Motion Library site reads these live from GitHub, so run it and push after adding breakdowns

The owner's working library (videos, frames, breakdowns, lessons) is a separate folder. Pass it to the scripts with `--library` or the `MOTION_LIBRARY` environment variable. The default is `./motion-library`.

## A. Grow the library

**To save a playable local file**, use `scripts/saved_videos.py` (Python 3 and
`ffprobe`). The saved archive is separate from the temporary `videos/` ingest
cache and from the published reference metadata. Only add files the owner is
authorized to keep. No URL is fetched; the source is a credit, not a dependency.

```sh
# Run from the skill folder. Reuse an existing private working library if set;
# otherwise the archive defaults to ~/.local/share/motion-library/saved-videos/.
python3 scripts/saved_videos.py add paper-fold "/path/to/private clip.mp4" \
  --title "Paper fold" --tag anticipation --tag squash --source "Owner's original study"
python3 scripts/saved_videos.py list --tag squash
python3 scripts/saved_videos.py get paper-fold   # prints a path to open in your player
```

For another location, set `MOTION_LIBRARY` or put `--library DIR` **before**
the subcommand. `list` without a tag browses all saved titles and credits.
`add` copies the original bytes, accepts MP4/M4V/MOV/WebM/MKV, and never
replaces an existing ID. To preserve a retained `videos/<slug>.mp4`, add it
before running ingest cleanup. Back up the whole `saved-videos/` directory
to private storage; it works unchanged when moved to another library root.
Keep it outside git. Do not publish its media or records.

1. **Pick sources.** Prefer official brand uploads (check the channel name; fan re-uploads are common) and the most-saved motion posts on X. Skip live action, talking heads, screen recordings and near-duplicates, and log each exclusion with a reason.
2. **Fetch, frame, and measure sound in one command.** Run `scripts/ingest.sh --library <dir> <slug> <url>` (or run `fetch.sh`, `extract.sh`, and `analyze_sound` individually). `extract.sh` auto-detects `drawtext` support so it works on macOS Homebrew ffmpeg; `analyze_sound` outputs `frames/<slug>/sound.json` with tempo, cut-to-onset sync vs chance, dynamic range, 3-band spectral balance, quiet pockets, and top classified SFX hits.
3. **Break down each video.** Follow `references/breakdown-template.md`: overall feel, a shot-by-shot table, why it works, **a full measured `## Sound` section (plus at least one `sound` row in `## Techniques`)**, and a techniques table tagged by category and by use. Only claim what you saw or measured, and say when a claim is from frames/measurements rather than from listening.
4. **Rebuild & query the indexes.** Run `scripts/rebuild_index.py --library <dir>` to update `CATALOG.md` and `techniques.tsv` (or pass `--query` / `--use` / `--category` when picking references for a new brief).
5. **Clean up disk.** `ingest.sh` removes the raw `.mp4` automatically once `sheets/<slug>.jpg` exists (pass `--keep-video` if you still need it for `scan_sfx_refs.py`). Keep each source URL in the breakdown so it can be re-fetched.

## B. The possibilities guide

Work from `references/principles.md` and `references/technique-families.md`. Start with the principles, then the remix operators, then technique cards grouped by use. Each card has recipes, public reference links, and invention prompts that push past the reference. Design sound with `references/premium-sound.md`: generic sound effects are the clearest tell of cheap or AI-made motion.

## C. Use it on a brief

For a product launch film, board it first with the companion skill `launch-storyboard`: brief and target customer, hook, retention arc, the product's real UI library found and downloaded online, then 4–6 frames. Then run the steps below on that board.

1. Name the use for each beat (hook, feature, explainer, social proof, end card).
2. Pick one or two technique families per beat, read why they work, then run the invention prompts and remix operators until you have a move none of the references made.
3. Storyboard each beat with timing, the visual, the motion move, on-screen text, and the sound cue. One idea per beat, one accent colour, a clear hero, a setup that pays off, and the 3–5 key actions that must land on a real sound.
4. Run the pre-flight checklist in `references/preflight-checklist.md` before every storyboard or render.
5. Keep a lessons file of the owner's revision notes, written as rules. Add each new round of feedback. A template is at the end of the checklist file.

Never post or publish anything. Hand concepts and renders to the owner for review. Only claim what was seen or measured.

## D. Build a film from references (default workflow)

Follow `references/reference-to-film.md`. In short:

1. Story in text first, then pick one reference per beat from the whole library (fetch missing ones) and cut a ripomatic.
2. Study each reference frame by frame: measure the framing and timing, then compare side by side.
3. Build the assets first from real sources: real device models, real UI rebuilt in HTML with the brand font, owner-named image sources, and the owner's own recordings with private content cut.
4. Stage each beat as a Blender script. Check stills before any render.
5. Every seam is a move (drop and rise, spin, gradient sweep or wipe, blur dissolve). Scenes run in whole beats, readable before short, one action at a time.
6. Sound comes from the references, per `references/sound-from-references.md`. Typing is loud and the music ducks under it.
7. Assemble, read the loudness and a contact sheet, then deliver. Render only when asked.
