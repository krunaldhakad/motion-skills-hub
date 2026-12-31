---
name: booca-all-sports
description: "Use when working with marcohildebrandmh-ops/booca-all-sports (3d-biomechanics) \u2014 Free 3D compendium of human movement: one muscle figure, man or woman, 414 sports, 1,928 motions with MCP + skills. Includes 2 skills such as motion-gauntlet, refine-motion."
---

# marcohildebrandmh-ops/booca-all-sports

## Overview

Free 3D compendium of human movement: one muscle figure, man or woman, 414 sports, 1,928 motions with MCP + skills.

- **GitHub:** `https://github.com/marcohildebrandmh-ops/booca-all-sports`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/marcohildebrandmh-ops__booca-all-sports`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/booca-all-sports`
- **Category:** `3d-biomechanics`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/marcohildebrandmh-ops__booca-all-sports` (activate or run `/home/antigravity/motion-skills-hub/venvs/marcohildebrandmh-ops__booca-all-sports/bin/python`)

### Installed Manifests & Tooling

- Python (`requirements.txt`): installed into venv `/home/antigravity/motion-skills-hub/venvs/marcohildebrandmh-ops__booca-all-sports`

### MCP Server Configuration

- `.mcp.json`:
```json
{
  "mcpServers": {
    "allsports": {
      "command": "python3",
      "args": ["studio/server.py"]
    }
  }
}
```

## Detailed Skill Instructions (From Repository)

### Source: `.claude/skills/motion-gauntlet/SKILL.md` (`motion-gauntlet`)

Preserved copy: `subskills/.claude/skills/motion-gauntlet/skill.ref.md`

> Run motions of Booca All Sports through the gauntlet, the loop of build, measure, look, independent examiner and repair that repeats until nothing is left. Use it when somebody wants several motions refined or checked thoroughly, wants a motion "really finished", asks for refinement rounds or iterations, or wants to know how the motions of this project were examined.

# The gauntlet

One motion is refined with the skill `refine-motion`. The gauntlet is what comes round it: a loop that a motion only leaves when somebody who did not build it finds nothing any more. All 577 motions that came with version 1.1 went through it. Nearly every one had a fault the builder had not seen.

## The loop

```
target -> build -> gate 1: numbers -> gate 2: pictures -> gate 3: examiner -> accepted
             ^                                                   |
             +---------------- repair only what is listed <------+
```

1. **Target first.** Before you change anything, write down in a few lines what the move must look like: phases, sides, angles, sizes, each with a source you have opened, or marked as an estimate.
2. **Build or refine** with `refine-motion`. Small batches: 3 to 6 motions, not 30.
3. **Gate 1, numbers.** The tool `check` of the MCP server, then `python3 tools/check.py all KEY`. Repair, measure again.
4. **Gate 2, pictures.** The whole body at 6 times from two sides, man AND woman. Then close: both hands, forearms, elbows, shoulders, hips and knees, at the start, in the middle and at the end.
5. **Gate 3, the examiner.** Start the agent `motion-examiner` with the keys and nothing else. Do not tell it what you think, what you repaired or what you are proud of. It writes a verdict for each motion: `good`, `repaired`, `fix`, `wrong`, with time and size of the fault.
6. **Repair only what is listed.** What is accepted is frozen: do not touch it again, and prove it (compare the clip file before and after).
7. **Back to gate 1** with the repaired ones. The examiner looks again with fresh pictures.
8. **Last look.** Before it goes in, you look at one sheet of all accepted motions yourself, and click through the app, man and woman.

**When to stop:** nothing open, or the third round changed nothing important. A move that will not become good is replaced by a simpler typical move of the same sport, or it stays out. A partner with a fault keeps the whole motion out. Half finished is saved, not delivered.

## Limits we use

| What | Limit |
|---|---|
| Wrist up or down | 70 degrees; about 90 only when the palm carries weight |
| Wrist sideways | 30 degrees, short peaks up to 40 |
| Turn of the forearm | beyond 180 it is wrung the wrong way round, always a fault |
| Body in body, equipment in body | about 1.5 cm is soft contact, up to 2 cm if nobody can see it, 3 cm in a grip of two people |
| Muscle groups over 80 at the same time | more than 9 of 25 is almost never right |
| Colours of the left side taken from the right (`versatz`) | only if `check.py sides` says ok |

## What we learned the hard way

**Looking**
- *Numbers pass, the picture fails.* Forearms were wound up by 270 to 287 degrees and every number we had at that time was green. A person saw it at once. So we built the measurement, and then it found 41 of them.
- *The picture passes, the numbers fail.* One picture from one side hides nearly everything. A racket "in the face" was only the angle of view; a grip that looked closed was 6 cm beside the rope in the first frame.
- *Look at the first and the last frame.* Faults like to sit where nobody looks.
- *Look at the woman.* Helmets, masks, packs and straps that fit him sat on her forehead.
- *A file that exists is not a picture.* 67 small preview pictures were empty, and all our checks were content because the files were there. Look at a sheet of the results.

**Repairing**
- *Find the cause, do not hide it.* Averaging or scaling muscle values makes them look calm and wrong. The real causes were a missing push of the foot, a force at the heel instead of the ball, a swing that was too fast, a shoulder of the body model that flipped over.
- *Do not repair by machine what is a matter of technique.* We tried to straighten 160 bent wrists automatically. The numbers became good and the sport became wrong, so we threw it away.
- *A bent wrist is mostly an elbow in the wrong place.* Move elbow and forearm, not the hand alone, or the grip opens.
- *Undo, then do it better.* A repair on a repair on a repair ends in a knot.
- *Calculate the muscles again after every change of the motion,* and throw the old values away, otherwise they come back.

**The people and the agents**
- *The one who built it cannot see it.* That is no matter of diligence. Always a second pair of eyes with fresh pictures.
- *The examiner is wrong sometimes too.* Ask for time and size of every fault. Check a surprising finding yourself before anything is changed.
- *Say what you did not check.* An honest gap can be closed, a hidden one is found by the user.
- *Save after every few motions.* Computers stop, limits run out.
- *Few at a time.* Three agents that finish are better than ten that wait for each other.

**The tools**
- *Equipment that measures the body must measure it at rest,* not in the pose of the motion that was open before, else hats and packs sit wrong now and then.
- *Is it the app or the test?* Things that "hang in the air" after a jump in time were only in our test pictures: the app draws all the time, the test page only once. Draw twice before you call it a fault.

## Be honest in the app

Write estimates where the viewer sees them, in simple words: "speed estimated", "rebuilt from pictures, the exact course is not known". A motion that went through the gauntlet is well built. It is not measured: **Verified** still needs a muscle study of exactly this motion.

### Source: `.claude/skills/refine-motion/SKILL.md` (`refine-motion`)

Preserved copy: `subskills/.claude/skills/refine-motion/skill.ref.md`

> Refine, repair or check a motion of Booca All Sports (the 3D muscle man) with the AllSports MCP tools. Use it whenever someone wants to change how a sport or exercise looks, for example deeper knees, a calmer landing, a cleaner grip, a faster throw, other muscle values, or asks whether a motion is right.

# Refine a motion

You change real sport motions that people learn from. Two rules stand above everything:

1. **Nothing is made up.** An angle, a speed or a muscle value comes from a source you have really read, or you call it an estimate.
2. **You look before you say it is good.** Numbers alone have fooled us often; so have single pictures.

The tools are the MCP server `allsports` (AllSports MCP) (see `.mcp.json`). If they are not there, use the same ones as commands: `python3 studio/call.py` lists them, `python3 studio/call.py measure '{"key": "kniebeuge"}'` calls one. If neither works, read `studio/README.md`.

## The way of working

1. **Find and read.** `list_motions` (titles are in German: Kniebeuge = squat, Aufschlag = serve, Torschuss = shot on goal), then `describe_motion`. Read the phase texts: motion and text must fit together.
2. **Look.** `picture` at 4 to 6 times, from two sides.
3. **Measure.** `measure` and `check`. Note the numbers you want to change.
4. **Get a target.** Search for a study, a rule book or teaching material of a federation. Write down link and number. If there is none, say so and take a careful estimate.
5. **Change one thing.** Small steps, always with `why`. Prefer the smallest tool that does it:

| Wish or fault | Tool |
|---|---|
| Knee or elbow snaps or locks | `calm_joint` (knee of a standing leg: `keep: "foot"`) |
| Certain angle at a certain time | `bend` |
| Deeper or higher stance | `move` hips, `up_cm`, feet stay, long `blend` (0.6 to 1 s) |
| Hand or foot in the wrong place | `move` that hand or foot |
| Leaning, turning, looking | `turn` trunk, head, neck |
| A foot slides although it stands | `plant_foot` |
| One jerk in the path of a hand, foot or toes | `smooth`, short window |
| Too fast or too slow | `change_tempo`, never in a flight |
| Skin in the floor | `lift_off_floor` |
| Two bodies inside each other | `separate_players`, or `move` for one hand |

6. **Read what the edit reports.** Every edit tells what the checks find new or worse. `undo` if it did more harm than good. Do not pile repair on repair: undo, then do it better.
7. **Look again** at the same times and the same sides, and at the moments just before and after your edit: that is where jumps hide.
8. **Second pair of eyes.** If you can start another agent, give it only the key, the wish and the sources, not your opinion, and let it check. Our experience: the maker overlooks what an independent examiner finds at once.
9. **Report honestly**: what changed (numbers before and after), what it rests on, what is still not good. `proposal` writes it down for a pull request.

**`blend` decides how soft an edit is.** It is the time before `start` and after `end` in which the edit fades in and out. 0.15 s suits small corrections of a few centimetres; big changes of the whole body need 0.6 to 1 s, or they jerk.

**Arms and legs that carry weight** keep their hand or foot (`keep: "hand"` or `"foot"`), then the trunk moves instead.

**Example, "deeper in the goblet squat"** (`fit_goblet`): `measure` shows the hips 6 cm above the knees at the lowest point (1.8 s). `move` hips `up_cm: -14, start: 1.7, end: 1.95, blend: 1.0`. The answer must not say that something slips out of the hand. `measure` again: hips below knees. Pictures from the side and the front before and after. Then ask whether text and muscle values still fit the deeper squat, and say so if they do not.

## What good motions have in common

- **Knees and elbows** hardly ever lock: 15 to 20 degrees stay, except in poses that ask for straight limbs. In normal movement they change by at most about 12 degrees per frame (60 a second); kicks and throws may be faster.
- **Running** is upright: knee of the standing leg at most about 45 to 55 degrees. More looks like running while sitting.
- **A foot that stands, stands.** No sliding.
- **In the air only gravity acts**: the body falls with 9.8 m/s2. Never smooth or slow down a flight.
- **Balls do not speed up by themselves.** They leave with about the speed of the hand (up to 1.2 times), and up to about 1.5 times that of a racket or foot. The hand is fastest at the release.
- **Two people** touch at the skin: more than 3 to 4 cm inside each other is a fault. A grip holds from beginning to end.
- **Loops** must close: the last picture leads into the first. Edit loops over the whole length, or well inside.

## Muscles

- Values are percent of the greatest voluntary tension, `[right, left]` as the athlete sees it.
- `set_muscles` always stores an estimate. **Verified** (green) needs a value measured in a study of exactly this motion and an independent check of the motion. Only the maintainers give it. The steps are Verified (green), Partly backed (yellow) and Calculated (grey). An edited motion shows Calculated.
- Ask yourself: which muscle must lead here? Who carries weight, who pushes, who only swings along? Nearly everything at 100 is always wrong.

## Limits

- The original stays safe: your edits live in `studio/my/<key>/`, `undo` with `everything` brings it back exactly.
- You cannot build new motions or new equipment with these tools, only refine what is there.
- No real athletes, no brands, no club names.
- This is no medical or training advice; see DISCLAIMER.
