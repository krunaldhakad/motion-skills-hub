---
name: davinci-resolve-ai-bridge-mcp
description: "Use when working with flamexnreal/davinci-resolve-ai-bridge-mcp (davinci-resolve) \u2014 DaVinci Resolve Free & Studio MCP bridge for timeline editing, cuts, camera zoom, and color grading. Includes 4 skills such as magnifier-callout, resolve-ai-editing, resolve-camera-motion, youtube-video-inspector."
---

# flamexnreal/davinci-resolve-ai-bridge-mcp

## Overview

DaVinci Resolve Free & Studio MCP bridge for timeline editing, cuts, camera zoom, and color grading.

- **GitHub:** `https://github.com/flamexnreal/davinci-resolve-ai-bridge-mcp`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/flamexnreal__davinci-resolve-ai-bridge-mcp`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/davinci-resolve-ai-bridge-mcp`
- **Category:** `davinci-resolve`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/flamexnreal__davinci-resolve-ai-bridge-mcp` (activate or run `/home/antigravity/motion-skills-hub/venvs/flamexnreal__davinci-resolve-ai-bridge-mcp/bin/python`)

### Installed Manifests & Tooling

- Node (`package.json`): package `davinci-resolve-ai-bridge-mcp`, scripts: `dev, build, preview, test, check:unused, check:duplicates`
- Python (`pyproject.toml`): installed into venv `/home/antigravity/motion-skills-hub/venvs/flamexnreal__davinci-resolve-ai-bridge-mcp`
- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/flamexnreal__davinci-resolve-ai-bridge-mcp`

### Platform & Environment Notes

- DaVinci Resolve / Premiere MCP or subtitle bridge installed; live timeline commands connect to a running DaVinci Resolve instance.

## Detailed Skill Instructions (From Repository)

### Source: `skills/magnifier-callout/SKILL.md` (`magnifier-callout`)

Preserved copy: `subskills/skills/magnifier-callout/skill.ref.md`

> Create broadcast-quality floating rounded-rectangle/circular magnifier callouts and background blur focus effects for screen recordings and video clips, seamlessly integrated with DaVinci Resolve timelines.

# Magnifier & Spotlight Callout Skill

This skill defines the standard procedure for creating high-precision, visually stunning floating magnifier callouts and background blur effects on screen recordings and video clips in DaVinci Resolve.

---

## 1. Core Architecture: The Headless Subpixel Compositor Roundtrip

Rather than relying on locked DaVinci Resolve Free Fusion node graphs (which often lack input binding and render black screens), this skill uses an external subpixel Lanczos rendering pipeline that roundtrips directly back onto the Resolve timeline.

```
+--------------------------+
| Live Timeline Inspection |  --> timeline_overview (fetches left_offset, duration, record_frame)
+--------------------------+
             |
             v
+--------------------------+
| Feature Coordinate Bounding| --> Detects element width & height in 1080p/4K coordinates
+--------------------------+
             |
             v
+--------------------------+
| Subpixel Lanczos Render  |  --> Renders Gaussian background blur + floating rounded glass box
+--------------------------+
             |
             v
+--------------------------+
| Sample-Accurate Injection|  --> import_media + append_media (0ms gap, 0ms flicker, 0 overlap)
+--------------------------+
```

---

## 2. Mathematical Equations & Design Rules

### A. Easing Curve (Quintic Smootherstep)
For all box expansions, opacity fades, and background blur ramps:
$$E(t) = 6t^5 - 15t^4 + 10t^3 \quad \text{for } t \in [0, 1]$$
This guarantees $C^2$-continuity (zero jerk, zero sudden stops).

### B. Element Bounding & Zero-Cutoff Math
To prevent clipping the left/right edges of search bars or buttons:
1. Measure feature bounding box: `feature_w`, `feature_h`, `feature_cx`, `feature_cy`.
2. Add comfortable margin padding: `crop_w = feature_w + 2 * padding` (typically $120\text{px}$ to $160\text{px}$).
3. Calculate zoom factor based on desired card width:
   $$\text{zoom\_factor} = \frac{\text{box\_w}}{\text{crop\_w}}$$
   $$\text{crop\_h} = \frac{\text{box\_h}}{\text{zoom\_factor}}$$
4. Set crop bounds:
   $$X_1 = \max(0, \text{search\_cx} - \text{crop\_w} / 2), \quad X_2 = \min(\text{width}, \text{search\_cx} + \text{crop\_w} / 2)$$
   $$Y_1 = \max(0, \text{search\_cy} - \text{crop\_h} / 2), \quad Y_2 = \min(\text{height}, \text{search\_cy} + \text{crop\_h} / 2)$$

---

## 3. Standard Visual Specifications

| Parameter | Recommended Value (1080p) | 4K Equivalent |
| :--- | :--- | :--- |
| **Card Dimensions (`box_w` $\times$ `box_h`)** | $1680\text{px} \times 320\text{px}$ | $3360\text{px} \times 640\text{px}$ |
| **Corner Radius** | $28\text{px} – 32\text{px}$ | $56\text{px} – 64\text{px}$ |
| **Border** | $2.5\text{px} – 3.0\text{px}$ Soft Frosted Glow (`#FFFFFFE6`) | $5.0\text{px} – 6.0\text{px}$ |
| **Drop Shadow** | Blur $\sigma = 60\text{px}$, Opacity $75\%$, Offset $+12\text{px}$ $Y$ | Blur $\sigma = 120\text{px}$, Opacity $75\%$, Offset $+24\text{px}$ $Y$ |
| **Background Blur** | Gaussian Blur $\sigma = 45\text{px}$, Dimming $30\%$ | Gaussian Blur $\sigma = 90\text{px}$, Dimming $30\%$ |
| **Spring Scale** | $0.90\times \rightarrow 1.0\times$ over $12\text{ frames}$ ($0.5\text{s}$) | $0.90\times \rightarrow 1.0\times$ over $12\text{ frames}$ |

---

## 4. Timeline Replacement Protocol

1. `import_media(paths=[out_video])`
2. `delete_clips(item_ids=[old_item_id], user_approved=True)`
3. `append_media(paths=[out_video], record_frame=record_frame, track_index=target_track)`
4. `set_playhead(timecode="01:00:00:00")`

### Source: `skills/resolve-ai-editing/SKILL.md` (`resolve-ai-editing`)

Preserved copy: `subskills/skills/resolve-ai-editing/skill.ref.md`

> Plan, perform, and verify careful edits in an open DaVinci Resolve project through Resolve AI Bridge MCP tools.

# Resolve AI Editing

Use this skill whenever a request involves the open DaVinci Resolve project.

## Mandatory Live Timeline Audit Protocol

**CRITICAL RULE FOR AI AGENTS**:
Before analyzing audio, generating subtitles/captions, rendering motion graphics, or proposing any edit:
1. **Always Call `timeline_overview` First**: Never assume previous timeline state, cached clip names, or raw files on disk. The user frequently records new microphone audio, cuts clips, trims in-points (`GetLeftOffset`), moves the playhead, or switches projects/timelines in DaVinci Resolve between prompts.
2. **Use Source Mapping Metadata**: Use timeline_audio's returned source_start_sec, timeline_start_frame and frame_rate. Do not assume source frames equal timeline frames on mixed-rate or retimed clips. Source analysis excludes Fairlight processing.
3. **Audio Formats**: Let timeline_audio normalize decoded media to 16-bit PCM. Do not infer timing errors solely from source bit depth.
4. **Timing Review**: Activity clusters are energy-based, not transcripts. Any anticipatory caption lead is an optional creative choice; audition the result rather than promising universal perceptual sync.
5. **GPU Cache Invalidation**: When placing newly rendered transparent subtitle or motion graphic videos onto the timeline, always use a unique timestamped filename or disable old overlapping clips on lower tracks so DaVinci Resolve's GPU video memory immediately displays the fresh render.

## Required Workflow

1. Call `resolve_status` before every editing session. On Free 21.1+, choose Workspace > Scripts > Resolve AI Bridge > Start AI Bridge (Lua) once per session. The native-file Lua connector is verified on macOS Free 21.1.2.10; Python runs in the external MCP process. On Python-enabled builds use Start AI Bridge or the portable Py3 fallback. Use Stop AI Bridge (Lua) for the Lua worker. Refresh the MCP server after updating.
2. Call `timeline_overview` before proposing an edit. For long timelines, pass `offset=0` and follow `next_offset` until null. Restart after edits and prefer stable unique IDs.
3. Summarize what is open and identify ambiguities.
4. State a short plan before changing the timeline.
5. Prefer the stable `id` from the latest overview. Positional `label` values such as `V1.2` can change after edits. Duplicates and rebuilt clips have new IDs. Do not target a repeated name.
6. Before a batch of changes, use `preview_timeline`, inspect its new IDs, and keep the original. Use `compare_timelines` plus visual/audio review afterward.
7. Make one logical change per tool call.
8. Call `timeline_overview` again to verify the result.
9. Ask for explicit approval before deletion, ripple deletion, or starting a render.

## Camera Motion, Smooth Zooms & Multi-Keyframing

Use `animate_zoom` to generate native Fusion camera keyframes directly on timeline clips:
- **14 Motion Curve Presets**: `linear`, `ease_in`, `quad_in`, `cubic_in`, `ease_out`, `quad_out`, `cubic_out`, `ease`, `quad_ease`, `cubic_ease`, `circular_ease`, `rebound_in`, `rebound_out`, `elastic_out`.
- **Zoom Out**: Pass `direction="out"` or `start_zoom > end_zoom` (e.g. `start_zoom=1.6, end_zoom=1.0`). Passing `zoom < 1.0` (e.g. `0.55x`) shrinks the video into a centered floating card with black letterbox/pillarbox canvas borders.
- **Multi-Keyframe Sequences (`keyframes`)**: Define multi-stage waypoint trajectories (e.g. fast punch-in -> typing hold -> gradual slow ease-in zoom out) with per-segment easing curves.
- **AI Scenario Presets**: `punch_in` (snappy 1.35x), `pop_in` (1.38x with overshoot), `slow_push` (subtle 1.15x push), `dramatic` (1.60x build-up), `reveal` (1.40x to 1.0x pull-out), and `cinematic` (1.25x smootherstep glide).

## Color Grading & Organic Shimmer Effects

- **Color Grades**: Use `set_clip_grade` and `get_clip_grade` to adjust saturation, slope, offset, and power via native ASC-CDL controls.
- **Color Transitions**: Use `keyframe_clip_saturation` to smoothly transition clips between 100% color and black-and-white.
- **Rainbow Cycles & Exposure Flicker**: Use `animate_color_fx` to generate continuous $360^\circ$ spectrum hue cycling and multi-harmonic organic lighting shimmer.

## Spotlight & Focus Masking

- **Spotlight Mask**: Use `apply_spotlight_mask` to darken the background (ambient brightness `0.0` for pure black shadow) and focus an animated, feathered spotlight circle/rectangle across key points on any timeline clip.

## Fusion Effects Stack

- Zoom, blur, spotlight, saturation and color fx share one bridge-owned chain in front of MediaOut. They stack, and the user's own Fusion nodes stay connected. `reset=True` removes only that effect's bridge nodes.
- Each `mask_name` is its own blur. Reuse the name to update it.
- Effect frames (`start_frame`, `end_frame`, keyframe `frame`) count from the clip's first frame. Use `timeline_start_frame`, `timeline_end_frame` or keyframe `timeline_frame` for absolute timeline frames. Frames outside the clip are refused.
- Check `verified` / `keyframes_verified` and `fusion_chain` in each reply, then confirm with `inspect_fusion`. A `null` value means the build would not report back, not success.

## Images And Overlays

- Use `add_image` for any still. Do not use `append_media` for a picture; that produces a one-frame clip.
- Give a real `duration_seconds`. Read `actual_duration_frames` in the reply and report it if it differs from the request.
- Put overlays on `track_index` 2 or higher so footage on V1 stays visible. The track is created automatically.
- Position with `pan_percent`, `tilt_percent`, `zoom`, and `opacity`, or afterwards with `set_clip_transform`.
- `pan` and `tilt` are pixels from centre. The percent variants are relative to the timeline resolution, which `project_info` reports.
- After placing an image, call `timeline_overview` and confirm the new item id before making further changes.

## Titles

`insert_title` is best effort. Available names depend on the Resolve version and installed templates. Check `text_set` in the reply. When it is false, say the text must be typed in the Inspector, or offer to build the title in Remotion instead.

## Editing Clips On The Timeline

- Scale, reframe, or blend an existing clip with `set_clip_transform`. It takes `zoom`, `zoom_x`/`zoom_y`, `pan`/`tilt` (pixels), the percent variants, `rotation`, crop, `opacity`, `composite_mode`, and modes such as `scaling`, `resize_filter`, `retime_process`, and `motion_estimation`. This is a static transform.
- `split_clip` creates a verified checkpoint before rebuilding a normal-rate clip. It copies static transforms and the current grade layer, but rejects Fusion comps and mixed rates. Other grade layers, fades, links and metadata are not guaranteed. Inspect the checkpoint and result; never describe a failed rebuild as fully rolled back.
- Group multiple timeline items into a clean single compound clip with `create_compound_clip(item_ids=['V1.1', 'A1.1'], name='Scene 1')` or `create_compound_clip(item_id='playhead')`.
- Adjust constant video speed with `change_clip_speed(speed=0.75)`. It edits a tagged bridge-owned TimeSpeed node and preserves existing connections. Speed 1 neutralizes that node. Timeline duration and linked audio are unchanged; reverse is rejected. Clip-FPS mode affects every use of the media.
- Clip-targeting operations that expose `item_id` accept `item_id="playhead"` to act on the clip under the playhead, so you need not look up the id first. Still confirm with `timeline_overview` afterwards.
- `split_clip` is only near-reversible: it deletes and re-adds the clip. Confirm the frame is right before cutting, and inspect the result.

## Remotion & Headless Compositor Workflow

Use Remotion when the user asks for complex animated typography, floating callouts, explainers, or designed motion scenes.

1. Inspect `timeline_overview` to obtain the exact `(start_frame, duration, left_offset, file_path)`.
2. Render the animation or effect to a high-quality video in `out/`.
3. Import the file with `import_media(paths=[...])`.
4. Replace or place on the timeline at `record_frame = start_frame` using `append_media`.
5. If useless pauses or dead time were trimmed, ripple-shift all downstream clips on all tracks so there are **zero gaps and zero overlaps**.
6. Set playhead and verify the timeline visually.

## API Boundaries

The public Resolve scripting API does not expose every action from the Edit page. Do not claim that transitions, arbitrary clip repositioning, or advanced Fusion animation worked unless a returned result and a fresh timeline inspection confirm it. If a requested action has no MCP tool, explain the limitation and offer a safe alternative.

## Failure Behavior

- If `resolve_status` reports no connection, stop and give the start instructions above.
- On timeout or unknown outcome, never replay a mutation automatically. Inspect its request record and fresh timeline state first. Client timeout does not confirm cancellation.
- After a stale project/timeline rejection, inspect the intended context again before submitting a new edit.
- Read the error, inspect current state, and adjust the plan.
- Never report success based only on an attempted call.

## Source inspection and dialogue review

- timeline_frame returns a native MCP image. Check `composited`; source fallback excludes grades, Fusion, overlays and transforms. Do not verify a visual effect from a source-only image.
- timeline_audio uses per-channel peaks and channel energy. Check truncation and absolute timeline offsets; silence intervals use 50 ms windows and exclusive ends.
- Place markers from timeline_audio or timeline_overview results with add_marker's `timeline_frame` (absolute). Its `frame` argument is an offset from timeline start.
- Only timeline_audio's export_slice keeps a WAV (`wav_path`). Bridge stills and audio slices in the temp folder are deleted after an hour; copy anything you need to keep.
- review_silence places markers only. Audition candidates and obtain user approval of the selected marker IDs before apply_silence_cuts. Application creates a duplicate and supports an isolated clip or aligned AV pair; complex timelines stay manual.
- Stale markers are refused after timeline edits. Reanalyze rather than bypassing the check.
- project_health reports active-timeline source/gap/disabled-track issues; gaps can be intentional. On Resolve Free it also flags timelines above UHD or 60 fps, which Free cannot render. It does not inspect the full Fairlight mix or queued render settings.
- After an approved render starts, follow it with render_status and report the final status and any error.
- Run bridge_capabilities for API/decoder availability. Free uses the Lua or Python worker appropriate to its version; no Studio AI feature should be substituted.

### Source: `skills/resolve-camera-motion/SKILL.md` (`resolve-camera-motion`)

Preserved copy: `subskills/skills/resolve-camera-motion/skill.ref.md`

> Create smooth camera motions, zoom punch-ins, pull-outs, and multi-keyframe paths in DaVinci Resolve using 14 standard easing curves and AI presets.

# Resolve Camera Motion & Zoom Keyframing

Use this skill whenever a request involves zooming, camera movement, punch-ins, pull-outs, framing adjustments, or multi-stage camera keyframing on timeline clips in DaVinci Resolve (Free and Studio).

---

## 1. Core Tool: `animate_zoom`

The `animate_zoom` tool builds native Fusion transform splines directly on the timeline clip. It supports single-range zooms, automated AI presets, and multi-waypoint keyframe arrays.

Frames count from the clip's first frame (`0`). Pass `timeline_start_frame` / `timeline_end_frame`, or `timeline_frame` in a keyframe, to use absolute timeline frames. Keyframes must fall inside the clip. The zoom joins the bridge's Fusion chain, so blurs, spotlights and the user's own Fusion nodes stay connected; `reset=True` removes only the zoom.

### A. Single Range Zooms
```python
# Punch in on clip V1.1 from 1.0x to 1.40x with cubic ease-out
animate_zoom(
    item_id="V1.1",
    start_zoom=1.0,
    end_zoom=1.40,
    easing="cubic_out",
    start_frame=0,
    end_frame=24
)

# Pull out / Zoom out from 1.50x close-up to 1.0x full view
animate_zoom(
    item_id="V1.1",
    direction="out",
    start_zoom=1.50,
    end_zoom=1.0,
    easing="cubic_out"
)
```

### B. Multi-Keyframe Waypoint Paths (`keyframes`)
To create complex multi-stage camera sequences (e.g. fast punch-in to a search bar -> hold close-up while typing -> gradual slow ease-in zoom out on page load):

```python
animate_zoom(
    item_id="V1.1",
    keyframes=[
        {"frame": 0, "zoom": 1.0, "center_x": 0.50, "center_y": 0.50},
        {"frame": 16, "zoom": 2.40, "center_x": 0.50, "center_y": -0.65, "easing": "cubic_out"},
        {"frame": 88, "zoom": 2.42, "center_x": 0.50, "center_y": -0.65, "easing": "linear"},
        {"frame": 208, "zoom": 0.55, "center_x": 0.50, "center_y": 0.50, "easing": "cubic_in"}
    ]
)
```

---

## 2. 14 Supported Easing Curves

| Preset Name | `easing` Parameter | Motion Profile & Best Use Case |
| :--- | :--- | :--- |
| **Linear** | `"linear"` | Constant speed throughout. Subtle slow documentary push. |
| **Ease In / Quad In** | `"ease_in"`, `"quad_in"` | Slow start, accelerates forward. Good for building anticipation. |
| **Cubic In** | `"cubic_in"` | Dramatic slow start that ramps up into a cut or transition. |
| **Ease Out / Quad Out** | `"ease_out"`, `"quad_out"` | Fast start with smooth deceleration to a gentle stop. |
| **Cubic Out** | `"cubic_out"` | Snappy, punchy zoom with a smooth landing. Best for punch-ins. |
| **Ease / Quad Ease** | `"ease"`, `"quad_ease"` | Balanced S-curve acceleration and deceleration. |
| **Cubic Ease** | `"cubic_ease"` | Broadcast cinematic glide with zero hard starts or stops. |
| **Circular Ease** | `"circular_ease"` | Circular arc acceleration and deceleration. |
| **Rebound In** | `"rebound_in"` | Pulls backward slightly before launching forward into the zoom. |
| **Rebound Out** | `"rebound_out"` | Overshoots the zoom target slightly and snaps back into place. |
| **Rebound Ease** | `"rebound_ease"` | Rebound on both start and finish. |
| **Elastic Out** | `"elastic_out"` | Springy bounce that settles onto the target. |
| **Step / None** | `"none"` | Instant jump cut to the zoom level. |

---

## 3. Automated AI Scenario Presets

Pass `preset` to automatically configure zoom levels and curve profiles:
- **`preset="punch_in"`**: Fast 1.0x -> 1.35x punch with `cubic_out`.
- **`preset="pop_in"`**: 1.0x -> 1.38x with `rebound_out` overshoot pop.
- **`preset="slow_push"`**: Subtle 1.0x -> 1.15x push with `linear`.
- **`preset="dramatic"`**: 1.0x -> 1.60x tension builder with `cubic_in`.
- **`preset="reveal"`**: 1.40x -> 1.0x pull-out with `cubic_out`.
- **`preset="cinematic"`**: 1.0x -> 1.25x continuous glide with `cubic_ease`.

---

## 4. Viewport Coordinate Calibration in Fusion

In Fusion's `Transform` node:
- **Center X (`0.50`)**: Horizontal center.
- **Center Y (`0.50`)**: Vertical center.
- **Focusing on Top Elements (e.g. Search Bars, Navigation)**:
  - When zooming in 2.0x - 2.5x, set `center_y = -0.60` to `-0.70` to bring the top toolbar/search bar down into the center of the frame.
- **Zoom-Out Scale**: Setting `zoom < 1.0` (e.g. `0.55x` or `0.60x`) creates a centered floating card with clean black canvas borders all around it.

### Source: `skills/youtube-video-inspector/SKILL.md` (`youtube-video-inspector`)

Preserved copy: `subskills/skills/youtube-video-inspector/skill.ref.md`

> Inspect, analyze, extract visual frames, examine motion graphics, typography, audio waveforms, and recreate video effects from YouTube URLs using fast headless download and frame sampling protocols.

# YouTube Video Inspector & Recreation Skill

This skill defines the standard procedure for inspecting, extracting, and visually analyzing YouTube videos when given a URL (with or without timestamps) to recreate typography, animations, transitions, or visual styles.

---

## 1. Core Rule: Never Claim Inability to View YouTube Videos

When the user provides a YouTube URL (e.g. `https://www.youtube.com/watch?v=...` or `https://youtu.be/...`):
- **NEVER** reply that you cannot view YouTube videos.
- **ALWAYS** use the headless extraction protocol below to download the relevant video format, extract video frames around the requested timecode, and visually inspect the frames via `view_file`.

---

## 2. Fast Headless Video Extraction Protocol

### Step A: Ensure `yt-dlp` is Available
If `yt-dlp` is not installed, install it in Python environment:
```bash
python3 -m pip install yt-dlp
```

### Step B: Download Small Single-Stream Video (No FFmpeg Merging Required)
To download in $< 3$ seconds without requiring external merging tools:
* Request format `134` (640x360 MP4 video-only) or format `18` (360p pre-muxed MP4):
```bash
python3 -m yt_dlp -f 134 "<YOUTUBE_URL>" -o "/Users/eram/.gemini/antigravity/scratch/ref_video_360p.mp4"
```
*(If format 134 is unavailable, list formats via `python3 -m yt_dlp -F "<URL>"` and pick the smallest direct mp4 format `160`, `133`, `134`, or `18`).*

---

## 3. Frame Sampling & Visual Analysis

### Step A: Extract Frames Around Timestamp
Given timestamp $t$ (in seconds, e.g. `t = 201s`):
```python
import cv2, numpy as np

video_path = '/Users/eram/.gemini/antigravity/scratch/ref_video_360p.mp4'
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0

target_sec = 201.0 # From URL &t=201s or user prompt
offsets = [-2.0, -1.0, 0.0, 1.0, 2.0, 3.0]

thumbs = []
for offset in offsets:
    f_idx = int((target_sec + offset) * fps)
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
    ret, frame = cap.read()
    if ret:
        thumbs.append(cv2.resize(frame, (640, 360)))
cap.release()

# Build 6-frame comparison grid
row1 = np.hstack([thumbs[0], thumbs[1], thumbs[2]])
row2 = np.hstack([thumbs[3], thumbs[4], thumbs[5]])
grid = np.vstack([row1, row2])
cv2.imwrite('/Users/eram/.gemini/antigravity/scratch/youtube_ref_grid.jpg', grid)
```

### Step B: Inspect with `view_file`
Call `view_file` on `youtube_ref_grid.jpg` to inspect:
1. **Typography**: Font family, weight, tracking, case, color hierarchy, and accent elements (arrows, icons).
2. **Layout & Positioning**: Horizontal alignment, scale ratios (e.g. $2.5\times$ impact words vs base text).
3. **Motion Dynamics**: Slide direction, S-curve smootherstep pacing, spring overshoot bounce ($1.15\times - 1.25\times$), and impact slam cushioning.

---

## 4. Recreating the Effect

1. **Synthesize & Render**:
   - Use Python PIL / OpenCV or Remotion to render the composition with exact font sizing, spring easing curves, and color palette.
2. **Verify Against Reference**:
   - Generate a 6-frame preview grid of the recreation and call `view_file` to confirm 1-to-1 visual parity with the YouTube reference grid.
3. **Inject onto Resolve Timeline**:
   - Import into DaVinci Resolve Media Pool via `import_media` and place onto the timeline via `append_media`.
