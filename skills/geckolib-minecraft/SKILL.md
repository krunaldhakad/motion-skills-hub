---
name: geckolib-minecraft
description: "Use when working with bernie-g/geckolib — developing 3D keyframe-animated Minecraft mods across NeoForge, Forge, and Fabric using GeoEntity, GeoItem, GeoBlockEntity, AnimationController, RawAnimation, and easing/sound/particle keyframes."
---

# bernie-g/geckolib

## Overview

Java 3D skeletal keyframe animation and rendering engine for Minecraft mods (multi-loader: `common/`, `neoforge/`, `forge/`, `fabric/`), supporting Blockbench `.geo.json` models, `.animation.json` clips, 30+ easings (`EasingType`), concurrent `AnimationController`s, stateless animations, and sound/particle/custom event keyframes.

- **GitHub:** `https://github.com/bernie-g/geckolib`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/bernie-g__geckolib`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/geckolib-minecraft`
- **Core Java Source:** `/home/antigravity/motion-skills-hub/repos/bernie-g__geckolib/common/src/main/java/com/geckolib/`

## Architecture & Core Interfaces

1. **Animatables (`com.geckolib.animatable.*`):**
   - `GeoEntity`, `GeoBlockEntity`, `GeoItem`, `GeoReplacedEntity`, `SingletonGeoAnimatable`
   - Stateless variants (`com.geckolib.animatable.stateless.*`): `StatelessGeoEntity`, `StatelessGeoItem`, `StatelessGeoBlockEntity`, `StatelessAnimationController`.
   - Implement `registerControllers(AnimatableManager.ControllerRegistrar)` and `getAnimatableInstanceCache()` (`GeckoLibUtil.createInstanceCache(this)`).
2. **Animation Controllers & Playback (`com.geckolib.animation.*`):**
   - `AnimationController`: Evaluates predicates returning `PlayState.CONTINUE` or `PlayState.STOP`, triggering `RawAnimation.begin().thenLoop("walk")` or `.thenPlay("attack").thenLoop("idle")`.
   - `LoopType`: `LOOP`, `PLAY_ONCE`, `HOLD_ON_LAST_FRAME`, `DEFAULT`.
   - `EasingType`: 30+ easing functions (`EASE_IN_OUT_SINE`, `EASE_OUT_BOUNCE`, `EASE_IN_BACK`, Catmull-Rom smooth curves, etc.).
   - Keyframe Handlers (`com.geckolib.animation.keyframehandler.*`): `AutoPlayingSoundKeyframeHandler`, particle keyframe handlers, and custom instruction keyframe events.
3. **Rendering & Models:**
   - Uses Blockbench GeckoLib plugin exports (`assets/<modid>/geo/*.geo.json`, `animations/*.animation.json`, `textures/...`).
   - `GeoRenderProvider` / client renderers wire `GeoModel` subclasses to entities, items, armor, and block entities across Fabric, Forge, and NeoForge.

## Build System (`build.gradle.kts`)

Multi-module Gradle Kotlin DSL project (`common`, `fabric`, `forge`, `neoforge`). Inspect `common/src/main/java/com/geckolib/` for exact method signatures matching this version of GeckoLib before writing mod code.
