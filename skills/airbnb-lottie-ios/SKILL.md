---
name: airbnb-lottie-ios
description: "Use when working with airbnb/lottie-ios — integrating or debugging Lottie vector animations (Bodymovin JSON / dotLottie) on iOS, macOS, tvOS, and visionOS using Swift, SwiftUI LottieView, or LottieAnimationView."
---

# airbnb/lottie-ios

## Overview

Airbnb's native Swift vector animation engine for iOS, macOS, tvOS, and visionOS, rendering After Effects Bodymovin `.json` and `.lottie` animations with dynamic runtime property overrides, markers, looping, and interactive scrubbing.

- **GitHub:** `https://github.com/airbnb/lottie-ios`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/airbnb__lottie-ios`
- **Skill Folder:** `/home/antigravity/motion-skills-hub/skills/airbnb-lottie-ios`
- **Platform Note:** Swift source & sample JSON animations live locally; building/running Xcode targets requires macOS/Xcode.

## Swift Package Manager & Installation

Prefer `lottie-spm` (lightweight XCFramework distribution) in `Package.swift` for faster CI/checkout, or point directly to `lottie-ios`:

```swift
.package(url: "https://github.com/airbnb/lottie-spm.git", from: "4.6.1")
```

CocoaPods: `pod 'lottie-ios'`.

## Core API Modules (`Sources/Public/`)

- **SwiftUI (`LottieView`):**
  ```swift
  import SwiftUI
  import Lottie

  struct AnimatedIcon: View {
      var body: some View {
          LottieView(animation: .named("star"))
              .playing(loopMode: .loop)
              .animationSpeed(1.2)
      }
  }
  ```
- **UIKit / AppKit (`LottieAnimationView`):**
  - `LottieAnimationView(name: "animationName")`
  - Playback: `.play()`, `.play(fromProgress:toProgress:loopMode:)`, `.play(fromMarker:toMarker:loopMode:)`, `.pause()`, `.stop()`, `.currentProgress` (for scrubbing).
  - Runtime Dynamic Overrides (`DynamicProperties/`): `AnimationKeypath` + `ColorValueProvider` / `FloatValueProvider` / `PointValueProvider`.
  - Providers (`FontProvider/`, `ImageProvider/`, `TextProvider/`): custom fonts, bundled/network images, localized text replacement.
  - DotLottie (`DotLottie/`): `.lottie` compressed archive loader (`DotLottieFile.named(...)`).
  - Rendering Engines (`Configuration/RenderingEngineOption.swift`): `.automatic`, `.coreAnimation` (hardware accelerated), `.mainThread`.

## Testing & Formatting (macOS)

From the repo root on macOS:
- `bundle exec rake build:package:iOS` — Build iOS package
- `bundle exec rake test:package` — Run unit & snapshot tests (`Tests/Samples/` holds 100+ sample Lottie JSON files usable anywhere!)
- `bundle exec rake format:swift` — Run SwiftFormat/SwiftLint
