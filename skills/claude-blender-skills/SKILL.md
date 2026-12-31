---
name: claude-blender-skills
description: "Use when working with mromidev/claude-blender-skills (3d-blender) \u2014 Free Claude skills for realistic Blender animations: full workflows + the real scripts behind YouTube videos. Includes 3 skills such as blender-car-film, blender-film, blender-forest."
---

# mromidev/claude-blender-skills

## Overview

Free Claude skills for realistic Blender animations: full workflows + the real scripts behind YouTube videos.

- **GitHub:** `https://github.com/mromidev/claude-blender-skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/mromidev__claude-blender-skills`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/claude-blender-skills`
- **Category:** `3d-blender`
- **Install Status:** `skills-ready`

## Detailed Skill Instructions (From Repository)

### Source: `skills/blender-car-film/SKILL.md` (`blender-car-film`)

Preserved copy: `subskills/skills/blender-car-film/skill.ref.md`

> Make a short cinematic story film in Blender with Claude (about 20 seconds, several shots, a car, night, snow, sound and voice) - storyboard first, a real downloaded car model, a set Claude builds in Python, a live bridge so Claude drives the open Blender, hand-held cameras, snow particles, a render that went from a 5-8 hour estimate to about 1 hour, and a resumable overnight render queue. Use when someone wants a short film / car story / night or snow scene in Blender with Claude, or asks for any single step (live bridge, snow particles, render speed-up, render queue, grade).

# Short story film with Claude

The workflow behind "The Last Drive Home": a 20-second film about an old family car on a snowy night. It starts, drives past a
school and a hospital, parks at the house, the engine turns off and the porch light comes on. No people on screen. 6 shots,
2.39:1 widescreen, 600 frames at 30 fps. Every script in `scripts/` was actually run for that film, in order.

## Rules for Claude

- Storyboard first. Every shot gets its camera move, timing and sound before anything is built.
- Find a real model, don't build one: the car is a free CC BY model, trees, lamp, hydrant, fence, textures and sky are Poly Haven (CC0).
  Claude builds the simple things in Python: road, snow banks, school, hospital, house.
- Write your own code, read anything you download, ask before any long render.
- Never render inside the live Blender window (it crashes). Render in background Blender from a saved .blend.

## 0. Setup and the live bridge

- Blender 5.x (made on 5.2), an NVIDIA GPU (OptiX), Python 3, `ffmpeg`. Project folder `~/blender-car-film`.
- In Blender's Text Editor, open and run `tools/bridge.py`: a tiny listener on `127.0.0.1:9876` that runs the Python it receives on
  Blender's main thread and sends back the output.
- From a terminal: `python tools/send.py scripts/01_world.py`. Claude sends each script and sees the result live in your Blender.
- Send the numbered scripts in order in one Blender session: later scripts reuse helpers defined by earlier ones (`pbr()`, `col()`...).
- `scripts/dl_ph.py <folder>` downloads the Poly Haven assets the set uses.

## 1. Storyboard (`notes/PLAN.md`)

Ask Claude for a 20-second car story, 6 shots, no people. The real plan: wide low push-in on the parked car under a streetlight,
macro of the frosted headlight clicking on, the drive past the school and hospital, the house, engine off, porch light on.
Cold blue night, warm orange streetlight, warm porch light. Two short voice lines, sound effects ducked under the voice.

## 2. Build: the 17 scripts

| Script | What it does |
|---|---|
| `01_world.py` | fresh scene, world, ground, PBR material helper |
| `02_car.py` | imports the car model and scales it to its real length (4.5 m) |
| `03_rig.py` | wheel origins at their centre so they spin in place |
| `04_set.py` | street, lamps, hydrants, fence, school, hospital, signs, light helpers |
| `05_house.py` | the house, built in Python with real textures |
| `06_light_viewport.py` | autosave on, light viewport so the PC stays usable |
| `07_anim.py` | the drive from a speed profile, wheels roll by distance / radius, head and tail lights, porch light on at 17.5 s |
| `08_fx.py` | falling snow (pre-rolled so it is already falling at frame 1), a fog volume for light cones, exhaust steam while the engine runs, snow spray from the tyres |
| `09_cams.py` | 6 cameras with Shakify hand-held shake |
| `10_fix.py` | headlight spots at the real lamp positions, emissive lamp discs keyed with the lights |
| `11_fast_render.py` | the render speed-up (below) |
| `12_fixes.py` | snow visibility, fog banding (finer volume steps + dither), a too-dark interior shot, house shot blockers, road reads as packed snow |
| `13_speed_cine.py` | speed + cinematic pass: all cameras on the car's left side (180-degree rule), stronger depth of field on wides, faint cold moonlight rim |
| `14_comp.py` | compositor: lens look (the colour grade here was removed, it looked pinkish) |
| `15_grade_speed.py`, `16_grade_shot2.py` | grade: shadows neutral blue, highlights warm, never green |
| `17_fps30.py` | 24 -> 30 fps with frame mapping, so all keys stay in place |

`tools/preview.py` renders a quick still from any camera or position, `scripts/render_stills.py` renders the key stills.

## 3. Render: 5-8 hour estimate -> about 1 hour

- Adaptive sampling + OptiX AI denoise; 24-30 samples are enough at night.
- Fewer light bounces (it's night).
- **Bake the snow particles to disk once.** Without it every frame re-simulates the snow: 158 s -> about 6 s per frame.
- Camera and distance culling.
- 600 frames at 2560x1072, 30 fps, rendered in background Blender from the saved file.
- `tools/render_all.sh` renders every remaining shot one by one and encodes each shot and the full film. It is resumable: run it again
  after a power cut. `tools/progress.ps1` opens a progress window, `tools/stay_awake.ps1` keeps the PC awake until the film exists.
- `scripts/render_clay.py`: white clay breakdown render (EEVEE) for the "how it was made" part.

## 4. Sound

Sound effects, music and voice lines were generated with ElevenLabs (`scripts/gen_sfx.py`, needs your own `ELEVENLABS_API_KEY`).
`tools/mix.sh` builds the 20 s mix with ffmpeg: every sound with start time, volume, trim and fades, sound effects ducked under the voice.

## Lessons

- A Cycles emitter with `visible_camera = False` also hides its particles. Use `show_instancer_for_render = False` instead.
- Bake particle caches to disk, or every still re-simulates (100+ s a frame).
- Grade only where it helps. Green and purple casts look wrong immediately.
- Cost: about 20% of a weekly Claude limit (Opus, high effort) for the whole film.

## Start prompt

"Use the blender-car-film skill. Write a 20-second storyboard for [your story], 6 shots, no people on screen. For every shot give the
camera move, timing and the key sound. Use real downloaded models. Don't touch Blender until I approve it."

License: MIT. Made by Mr omi with Claude.

### Source: `skills/blender-film/SKILL.md` (`blender-film`)

Preserved copy: `subskills/skills/blender-film/skill.ref.md`

> Make a short, realistic cinematic shot in Blender with Claude, start to finish - storyboard, city layout, a physics-driven flight path, a chase camera, a hero that moves like the real thing, a realism pass, night lighting that actually reads as night, handheld camera shake, sound designed from the 3D motion, an overnight render with automatic checks, and a "white clay build-up" reveal that proves it's real 3D. Use when someone wants a cinematic Blender shot / short film / drone or superhero flythrough made with Claude, asks to "do the whole workflow from the video", or wants any single step of it (physics path, night lighting, sound from motion, clay build-up).

# Blender film with Claude

The workflow behind a 10-second night FPV drone shot through a city: one storyboard, a real physics path, one pivot (the first hero
didn't work), night lighting, sound from the motion, a 3.5-hour render, and a clay build-up reveal. Every step below is a script in
`scripts/` that was actually run for that shot; names in them (`Drone Empty`, `Street Asphalt`, `Building_1`...) come from that
scene - rename them for yours.

## 0. Setup

- Blender 4.4+ (made on 5.2), a GPU for Cycles, Python 3 + `ffmpeg` on PATH (+ `numpy`, `scipy` for the sound step).
- **Live bridge** (Claude drives the open Blender, you watch): in Blender's Text Editor run `tools/bridge.py` (listens on
  127.0.0.1:9876). Then from a terminal: `python tools/send.py scripts/06_night.py` or `python tools/send.py -c "print(bpy.data.filepath)"`.
- Set `FILM_ROOT` to your project folder (default `~/blender-film`): `scene/`, `render/`, `audio/`, `research/` live there.
  `tools/lib.py` is loaded by every script (helpers: `coll()`, `save()`, `snap()`...).
- **Work on copies.** Before replaying or re-running any script that edits materials, copy the .blend - several passes are not
  idempotent if a run crashes halfway (re-running orphaned node links once).

## 1. Storyboard first

Ask Claude for a 10-second storyboard *before touching Blender*: shot list with timings, camera per shot, where the hero is, what
the viewer feels. Turn it into one image sheet (any image model) and keep it open - every later decision gets checked against it.

## 2. City

Use a city asset pack you own (buildings, roads, props) or free CC0 assets (Poly Haven). Have Claude lay out one avenue + one
intersection along +X from a top-view map (keep the hero's path clear of props), then dress it: cars (parked / moving / stopped),
lamps, trees, hydrants. Bake every external asset into the .blend.

## 3. Motion from physics, not hand-keyed curves

`scripts/01_swing_sim.py` simulates the move (gravity, air drag, a rope that can't stretch, web anchors from the storyboard) and
searches the anchor timings until the path threads the street. `02_path_empty.py` turns it into a path curve + an empty on
Follow Path with the offset keyed per frame (real speed, not linear). The hero is parented to the empty, the camera follows its
own path (`03_camera.py`, + `03b_camera_noise.py` for subtle shake).

## 4. The hero - and when to pivot

The first hero was a rigged Spider-Man animated with Mixamo clips. It failed: mocap is recorded on the ground, so in the air it
hung like a puppet, poses were stiff, and he was tiny in frame. **If the character with limbs looks wrong, swap the hero - keep the
city, camera and path.** Ask Claude for options (we got: hawk, supercar, fix by hand, FPV drone).

The FPV drone works because nothing can look stiff. `04_drone_attitude.py` flies it like a real quad:
- **attitude from physics**: thrust axis = acceleration + gravity, nose along velocity -> it tilts into speed-ups, banks hard in fast
  turns, flares nose-up when braking;
- **throttle cut where the path is ballistic** -> freestyle tricks layered on top: power flip, barrel roll, back flip;
- braking flare into a hover, then a slow yaw to stare at the lens; spinning props + cyan/magenta LED strips.

## 5. Realism pass (`05_realism.py`)

The tiny stuff nobody notices until it's missing: AgX exposure (no grade), a thin haze volume, asphalt with broken texture repeat,
wheel paths, an oil drip line down each lane, repair patches, worn paint, and dirt at the foot of every wall + faint run-off streaks.

## 6. Night that reads as night (`06_night.py`)

Rule: **at night the sky doesn't light the scene - practical lights do.** Dark gradient sky with city glow, LED street lamps,
lit windows, car head/tail lights, red traffic signals, blue-tinted fog with a touch of emission, wet asphalt with puddles.
- First attempt failed (orange fog everywhere, glowing blocks instead of windows).
- The fix: **the facade textures already know where the glass is** - glass is smooth, walls are rough. Use the roughness map as
  the window mask (`roughness < 0.3`), then light a random subset per window cell: warm, cool, off.

## 7. Camera like a real operator (`07_shakify_cams.py`)

Replace procedural noise with **Shakify** (free add-on with real recorded camera motion) on every shot camera. Add close shots:
a street-level camera ~0.45 m above the wet road, the drone dives at the lens and stops right in front of it.
`08_lens_look.py`: bloom around lights, slight barrel distortion + dispersion - no colour grade, the look is the lighting.

## 8. Sound designed from the motion

Free CC0 recordings (BigSoundBank: DJI drone, city at night, wet-road traffic, horns, distant siren, wind, rain on a puddle,
an air-conditioner). `11_motion_data.py` reads the animation per frame (drone distance / radial speed / side / throttle, nearby cars)
into `audio/motion.json`; `12_build_sfx.py` drives the mix from it:
- throttle -> motor RPM -> pitch; radial speed -> **Doppler** (pitch drops as it passes the lens); side -> equal-power pan;
- distance gain + air absorption, prop-wash bursts on throttle punches, spray when it hovers low over the wet road,
  the rooftop AC only on the roof shot, car pass-bys at their closest approach, street-canyon reverb;
- make two versions (calm night / full city chaos) and pick by ear. Calm won: let the hero be the star. Loudness -14 LUFS.

## 9. Render overnight - safely

- `09_render_opt.py`: remove hidden duplicate geometry (the tree asset carried extra copies), use a lighter LOD for anything far
  from every shot camera, GPU denoising. No visible change.
- Render **six test stills at final quality** first and check them.
- `10_render_edit.py` renders only the frames the edit uses (shot list = camera + frame range), resumable, and writes
  `render/status.json`; `tools/render_window.ps1` (Windows) shows a clean progress panel: %, time left, last finished frame.
- After the render: check every frame exists, no black/broken frames (brightness per frame, jumps only at planned cuts), sound
  matches the approved mix, loudness ready for YouTube. Only then encode + (if you asked for it) shut the PC down.

## 10. The clay build-up reveal (proof it's real 3D)

`13_aerial_cam.py` adds a high camera above the avenue. On a **fresh copy** of the scene, `14_clay_build.py` turns everything into
white clay, freezes the camera + traffic at one frame, and hides every piece until its turn, then drops it from the sky: cars first,
then buildings nearest the camera first, then the far city, then lamps and hydrants (~500 pieces). Each fall accelerates and
bounces a tiny bit on landing. `tools/clay_assemble.sh`: night | hard cut | clay build | one 0.25 s wipe | night, same camera,
same frame. Clay vs night split stills make great thumbnails.

## Lessons that cost time

- Screen recorders capture black if the window spec is wrong - check the first recorded frame before you walk away.
- Viewport recordings: Material Preview needs motion blur off and volumes unlinked or it smears; Cycles viewport needs a denoiser.
- Relative output paths in `blender -b` resolve to the drive root - always pass absolute paths.
- Ask before any long GPU job; test at low quality first, final quality last.

License: MIT. Made by Mr omi with Claude.

### Source: `skills/blender-forest/SKILL.md` (`blender-forest`)

Preserved copy: `subskills/skills/blender-forest/skill.ref.md`

> Make an ultra-realistic 3D environment in Blender with Claude (a forest, a nature scene, a car driving through it) by following a long YouTube tutorial instead of writing a prompt - Claude watches the tutorial, writes the shot plan, checks the downloaded assets for anything unsafe, builds the world in stages with its own scatter system, rigs the car itself, measures the camera moves from the reference frames, benchmarks the render settings and renders overnight. Use when someone wants a realistic environment / forest / landscape / car-in-nature shot in Blender with Claude, wants to "recreate a tutorial scene", or asks for any single step (scatter, gravel path, car rig, render benchmark, clay preview).

# Ultra-realistic environment from a tutorial

The workflow behind a 13-second shot of a Porsche driving through a sunlit forest (2560x1440, 390 frames). The big idea:
**don't ask Claude for a scene. Give it a long tutorial and let it follow the tutorial step by step.** Claude writes the code and
places the cameras. The tutorial's free assets and open-source tools make the models. Every script in `scripts/` was actually run
for that shot. Names inside them (`forest.blend`, his material and collection names) come from that scene - rename them for yours.

## Rules for Claude

- Do not build 3D models or animation from scratch. Use the free assets that come with the tutorial, or open-source ones.
- You are good at code and cameras: scripts, scatter systems, camera moves, render settings. Do those.
- Write your own code. Do not install add-ons or run scripts you did not read. (The paid Geo-Scatter add-on and the Rig-A-Car add-on
  were both replaced by our own code.)
- After every stage, render a small test still and put it next to the reference frame. Fix what is off before moving on.
- Hand render-and-compare loops to a cheaper sub-agent (Sonnet) with a tight brief and read only its short report. Saves tokens.
- Tell me how long a render will take before you start it. Keep the PC usable: below-normal priority, 8 threads, texture limit 2048
  for tests.

## 0. Setup

- Blender 5.x (made on 5.2), an NVIDIA GPU (OptiX), Python 3, `ffmpeg`.
- Project folder `~/blender-forest` (the scripts use it as `ROOT`): `scene/forest.blend`, `assets/`, `research/`, `render/`.
- Background runs: `blender -b scene/forest.blend --python scripts/<script>.py`. For a live session, use the bridge from the
  `blender-film` skill (`tools/bridge.py` + `tools/send.py`).

## 1. Pick the tutorial

A long (1 h+) Blender environment tutorial that gives its assets away for free. Then say:
"Go watch his video. We are going to recreate his scene exactly as he did."

## 2. Claude watches it

- Download the transcript and read all of it.
- Capture the first 30 s at 30 fps, build contact sheets, detect the cuts (`notes/camera_moves.md` is what that analysis looks like).
- Write `PLAN.md`: every shot, its camera move and its length, plus the build stages (`notes/PLAN.md`).
- YouTube may block command-line downloaders with a bot check. Then grab frames and the transcript through the browser.

## 3. Assets and safety

- Download every asset, unpack each archive into its own folder. Run a virus scan on the downloads.
- List each archive for `.exe .bat .ps1 .py .dll` before unpacking.
- Open every .blend headless with `--disable-autoexec`. `scripts/audit_blend.py` counts embedded scripts, drivers and linked
  libraries: expect 0. `scripts/inspect_assets.py` lists what is inside, `scripts/check_missing.py` finds missing textures.
- Write the results to `SECURITY.md` (`notes/SECURITY.md` is the real one).

## 4. Build in stages

One script per stage, resumable, save the .blend after each. Rebuild order: `build_world` -> `scatter` -> `build_path`.

- `build_world.py`: terrain, ground material, HDRI world with a light-path split (the HDRI lights the scene at one strength and is
  seen by the camera at another), sun, colour management. His numbers where he gives them.
- `layout.py`: shared layout (clearing, where the path runs) that every later stage reads.
- `scatter.py`: our own Geometry Nodes scatter instead of a paid add-on. One layer table with his densities and scales.
  560k to 730k instances, built in about 15 s, because everything is an instance.
- `build_path.py`: gravel ribbon + pad from the layout spline, his gravel material with a cleaner wobbly middle band, a transparent
  edge fade into the ground, leaf litter riding on the path.
- `camset.py` places a look-dev camera from `CAM="x,y,height,yaw,pitch,lens"`; `test_still.py` renders a 960x540 still.
  32 samples is fine for layout, but the denoiser smears gravel: judge textures at 128 samples.

## 5. Pivot when something looks dull

The tutorial's cabins looked dull in our build, so we dropped them and switched to his car clip (19-32 s, 390 frames, 4 shots).
Same world, new target. Don't polish something that doesn't work.

## 6. The car

`build_car.py`: his Porsche model + **our own rig** instead of the add-on. The car follows the path, the wheels spin with the
distance travelled, the front wheels steer into the curve, the body bounces slightly. `car.json` holds the path and speed.
Part names the rig expects: `mycar_body`, `mycar_wheel.Ft.R`, `mycar_wheel.Ft.L`, `mycar_wheel.Bk.R`, `mycar_wheel.Bk.L`,
`mycar_wheelbrake.Ft.R`, `mycar_wheelbrake.Ft.L`, `mycar_wheelbrake.Bk.R`, `mycar_wheelbrake.Bk.L`.

## 7. The camera shots

- Capture every frame of the target clip. Have a sub-agent measure each shot: camera height, lens, fisheye, speed, cut times
  (`notes/clip-analysis.md` is the full measurement).
- `build_shots.py` builds every shot from `shots.json`: start and end camera, lens, f-stop, focus, easing, shake, and one sun
  angle per shot. The 4 shots: a slow truck through leaves, a locked wide with the car crossing, a camera rigid on the car's rear
  corner with a fisheye, a top-down follow.

## 8. Look pass

`look.py` is driven entirely by `look_params.json`: haze, sun dapples, depth of field, motion blur, colour, denser ground cover.
Change numbers in the JSON, not the script.

## 9. Render

- `bench.py` renders the same frames with different Cycles settings and times them. Result: **128 samples + OpenImageDenoise looks the
  same as 256 samples and is about 45% faster (51 s -> 28 s a frame).**
- Persistent data on, so the forest is built once and stays in GPU memory between frames.
- `render_final.py` / `render_final.cmd`: 2560x1440 PNG sequence, resumes after a power cut (empty placeholder frames are removed
  first). 390 frames took about 3 hours overnight.
- `watch_render.ps1` shows frames done, speed and time left. `stay_awake_encode.ps1` keeps the PC awake (no settings changed) and makes
  the MP4 at the end. `screen_guard.ps1` keeps the monitor off while nobody is using the PC.
- Preview first: `render_clay.py` renders a grey clay (Workbench) version of the whole clip in about 4 minutes. `preview.py` makes a
  fast low-quality animation preview to check timing and cuts.

## 10. Sound

The render is silent. Real recorded CC0 sound effects (BigSoundBank) sounded better than generated ones: ambience, the car passing,
onboard sound, whooshes. `gen_sfx.py` can generate effects with your own ElevenLabs key (`ELEVENLABS_API_KEY`) if you want that.

## Start prompt

"Go watch this video: [tutorial link]. We're going to recreate his scene exactly on my GPU. Capture the transcript and the first
30 seconds at 30 fps, write PLAN.md, then tell me which assets to download. Follow the rules in the blender-forest skill."

License: MIT. Made by Mr omi with Claude.
