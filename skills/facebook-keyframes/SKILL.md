---
name: facebook-keyframes
description: "Use when working with facebookarchive/Keyframes — converting After Effects vector shape animations via ExtendScript and playing them on Android (KeyframesDrawable) and iOS (KFVectorLayer / KFVectorView)."
---

# facebookarchive/Keyframes

## Overview

Facebook's archived mobile vector animation toolkit combining an Adobe After Effects ExtendScript exporter (`scripts/`) with lightweight native renderers for iOS (`ios/`, Objective-C `KFVectorLayer` / `KFVectorView`) and Android (`android/`, Java `KFImage` / `KeyframesDrawable`).

- **GitHub:** `https://github.com/facebookarchive/Keyframes`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/facebookarchive__Keyframes`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/facebook-keyframes`
- **Status Note:** Archived legacy repository; for modern cross-platform AE-to-mobile rendering consider `airbnb/lottie-ios` (`lottie-web`/`lottie-android`), while using this repo when maintaining legacy Keyframes pipelines.

## Key Components & Paths

1. **After Effects Exporter (`scripts/`, `docs/AfterEffectsGuideline.md`):**
   - ExtendScript runs inside Adobe After Effects + ExtendScript Toolkit to export shape layers, animation groups, transforms, and fractional-frame curves (`canvas_size`, `frame_rate`, `frame_count`, `features`, `animation_groups`) to JSON.
2. **iOS Renderer (`ios/`):**
   ```objc
   NSDictionary *dict = [NSJSONSerialization JSONObjectWithData:data options:kNilOptions error:nil];
   KFVector *vector = KFVectorFromDictionary(dict);
   KFVectorLayer *layer = [KFVectorLayer layer];
   layer.frame = CGRectMake(0, 0, 200, 200); // Non-zero frame required BEFORE setting faceModel
   layer.faceModel = vector;
   [layer startAnimation]; // pauseAnimation, resumeAnimation, seekToProgress:0.5
   ```
3. **Android Renderer (`android/`):**
   ```java
   KFImage kfImage = KFImageDeserializer.deserialize(stream);
   KeyframesDrawable drawable = new KeyframesDrawableBuilder().withImage(kfImage).build();
   imageView.setLayerType(View.LAYER_TYPE_SOFTWARE, null); // Software layer recommended
   imageView.setImageDrawable(drawable);
   drawable.startAnimation(); // pauseAnimation, resumeAnimation, stopAnimation, stopAnimationAtLoopEnd, playOnce
   ```

## Common Gotchas

- **iOS:** Always set a non-zero `layer.frame` *before* assigning `layer.faceModel`, otherwise rendering fails silently.
- **Android:** Enable `View.LAYER_TYPE_SOFTWARE` on `ImageView` rendering `KeyframesDrawable` to prevent hardware path clipping issues.
- **After Effects:** Only vector shape layers & supported transforms/trim paths are exported (see `docs/AfterEffectsGuideline.md`); raster footage and unsupported expressions fail export.
