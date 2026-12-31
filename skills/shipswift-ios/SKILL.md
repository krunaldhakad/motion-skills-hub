---
name: shipswift-ios
description: "Use when working with signerlabs/ShipSwift (ios-swiftui) \u2014 Agent skills and an AI-native SwiftUI component library for iOS apps: animations, Metal shaders, charts, components and full-stack modules. Includes 3 skills such as add-component, build-feature, explore-skills."
---

# signerlabs/ShipSwift

## Overview

Agent skills and an AI-native SwiftUI component library for iOS apps: animations, Metal shaders, charts, components and full-stack modules.

- **GitHub:** `https://github.com/signerlabs/ShipSwift`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/signerlabs__ShipSwift`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/shipswift-ios`
- **Category:** `ios-swiftui`
- **Install Status:** `skills-ready`

### Platform & Environment Notes

- iOS/SwiftUI/Xcode target: source & skills installed; native Xcode compilation requires macOS.

## Detailed Skill Instructions (From Repository)

### Source: `skills/add-component/SKILL.md` (`add-component`)

Preserved copy: `subskills/skills/add-component/skill.ref.md`

> Add a SwiftUI component from ShipSwift. Use when the user says "add component", "add a view", "add X view", "I need a chart", "add animation", or wants a specific UI element.

# Add Component from ShipSwift

Add production-ready SwiftUI components to your project from ShipSwift's local source library.

## Workflow

1. **Identify the component**: Read `skills/catalog.md` to find the right component. Common mappings:
   - "shimmer" / "loading skeleton" → `SWAnimation/SWShimmer.swift`
   - "donut chart" / "pie chart" → `SWChart/SWDonutChart.swift`
   - "alert" / "popup" → `SWComponent/Feedback/SWAlert.swift`
   - "auth" / "login" → `SWModule/SWAuth/` (all files)
   - "camera" → `SWModule/SWCamera/` (all files)

2. **Read the source file**: Read the Swift file from `ShipSwift/SWPackage/<path>`. The file contains the complete implementation.

3. **Integrate into the project**:
   - Copy the file(s) into the user's project
   - Also copy `SWUtil/` if not already present
   - Adapt naming, colors, and data models to match the project
   - For `+iOS`/`+macOS` files, set the platform filter in Xcode Build Phases

4. **Verify**: Walk through any dependencies or setup steps needed.

## Guidelines

- Types use `SW` prefix (`SWDonutChart`, `SWTypewriter`).
- View modifiers use `.sw` prefix (`.swShimmer()`, `.swGlowScan()`).
- Chart components use a generic `CategoryType` pattern with `String` convenience initializer.
- Internal helper types should be `private` with `SW` prefix.
- Components in `SWAnimation/`, `SWChart/`, and `SWComponent/` are each self-contained (single file + SWUtil).
- Modules in `SWModule/` are multi-file — copy the entire folder.

### Source: `skills/build-feature/SKILL.md` (`build-feature`)

Preserved copy: `subskills/skills/build-feature/skill.ref.md`

> Build an iOS feature using ShipSwift components. Use when the user says "build", "create", "add a feature", or describes an iOS feature they want to implement.

# Build Feature with ShipSwift

Build production-ready iOS features by combining ShipSwift components — copy-paste-ready SwiftUI implementations covering animations, charts, UI components, and full-stack modules.

## Workflow

1. **Browse the catalog**: Read `skills/catalog.md` to see all available components organized by category.

2. **Read the source**: For each relevant component, read the Swift file directly from `ShipSwift/SWPackage/`. For example:
   - Shimmer animation → read `ShipSwift/SWPackage/SWAnimation/SWShimmer.swift`
   - Donut chart → read `ShipSwift/SWPackage/SWChart/SWDonutChart.swift`
   - Auth module → read all files in `ShipSwift/SWPackage/SWModule/SWAuth/`

3. **Present an integration plan**: Before writing code, show the user:
   - Which components will be used
   - How they connect together
   - What customizations are needed

4. **Generate code**: Adapt the component patterns to the user's project. Combine multiple components when the feature spans several areas (e.g., a chart view with shimmer loading).

5. **Integration checklist**: List required dependencies, Info.plist entries, or Xcode build phase settings (especially for `+iOS`/`+macOS` platform-filtered files).

## Guidelines

- Always check the catalog before writing code from scratch — ShipSwift likely has a ready-made solution.
- Use `SW`-prefixed naming (`SWShimmer`, `SWDonutChart`).
- View modifiers use `.sw` lowercase prefix (`.swShimmer()`, `.swGlowScan()`).
- Copy `SWUtil/` alongside any component — it provides shared extensions.
- For modules (`SWModule/`), copy the entire module folder.
- Support Dark Mode and Dynamic Type by default.

## Pro Skills (MCP)

Some full-stack skills (backend + compliance + pitfall guides) are available via the MCP server at `https://api.shipswift.app/mcp`. If MCP tools (`listSkills`, `searchSkills`, `getSkill`) are available, use them for extended content. The local source code works independently.

### Source: `skills/explore-skills/SKILL.md` (`explore-skills`)

Preserved copy: `subskills/skills/explore-skills/skill.ref.md`

> Explore and browse available ShipSwift components. Use when the user says "explore", "browse", "show skills", "list components", "what's available", or wants to discover what ShipSwift offers.

# Explore ShipSwift Skills

Browse the full catalog of ShipSwift components — production-ready SwiftUI implementations.

## Workflow

1. **Show the catalog**: Read `skills/catalog.md` and present components organized by category:

   | Category | Count | Examples |
   |----------|-------|---------|
   | Animation | 44 | Shimmer, Typewriter, Confetti, Transitions, Metal effects (Foil, Plasma, Glass…) |
   | Chart | 9 | Line, Bar, Area, Donut, Ring, Radar, Scatter, Heatmap, Network Graph |
   | Component | 23 | Alert, Loading, Onboarding, CachedImage, KPI Card, Wallet |
   | Module | 7 | Auth, Camera, Chat, Paywall, Settings, SubjectLifting, TikTokTracking |
   | Util | 5 | Date/String/View extensions, DebugLog, LocationManager |

2. **Show details on request**: When the user picks a component, read the source file and present:
   - What it does
   - Key features and customization points
   - Code structure overview
   - Dependencies

3. **Suggest combinations**: Recommend components that work well together:
   - **Onboarding flow**: OnboardingView + TypewriterText + Shimmer
   - **Analytics dashboard**: LineChart + BarChart + DonutChart + ActivityHeatmap
   - **Social feature**: Camera + Chat + Auth
   - **E-commerce**: OrderView + Loading + Alert + Stepper

## Guidelines

- Present in a scannable format (tables or bullet lists).
- When showing details, include the file path so the user can find it.
- All source is local under `ShipSwift/SWPackage/` — no network required.
