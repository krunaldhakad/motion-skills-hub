---
name: kubai-icons
description: "Use when working with kubai087/kubai-icons (icons-animation) \u2014 An agent skill that draws animated icons in one consistent style; 5,300+ open-source icons for React, Vue, Svelte, Solid, SwiftUI and SVG. Includes 3 skills such as kubai-icons, kubai-duotone, kubai-line."
---

# kubai087/kubai-icons

## Overview

An agent skill that draws animated icons in one consistent style; 5,300+ open-source icons for React, Vue, Svelte, Solid, SwiftUI and SVG.

- **GitHub:** `https://github.com/kubai087/kubai-icons`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/kubai087__kubai-icons`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/kubai-icons`
- **Category:** `icons-animation`
- **Install Status:** `installed`

### Installed Manifests & Tooling

- Node (`package.json`): package `kubai-icons-monorepo`, scripts: `build, build:packages, validate, audit, check, test, site:dev, site:build, skill:check, skill:pack, changeset, version-packages, release`
- Node (`site/package.json`): package `kubai-icons-site`, scripts: `dev, build, start`
- Node (`icons-duotone/package.json`): package `package`, scripts: `none`
- Node (`icons-line/package.json`): package `package`, scripts: `none`
- Node (`packages/core/package.json`): package `kubai-icons`, scripts: `none`
- Node (`packages/svelte/package.json`): package `kubai-icons-svelte`, scripts: `none`
- Node (`packages/style/package.json`): package `kubai-icons-style`, scripts: `none`
- Node (`packages/react/package.json`): package `kubai-icons-react`, scripts: `none`
- Node (`packages/static/package.json`): package `kubai-icons-static`, scripts: `none`
- Node (`packages/vue/package.json`): package `kubai-icons-vue`, scripts: `none`
- Node (`packages/solid/package.json`): package `kubai-icons-solid`, scripts: `none`
- Node (`packages/react-native/package.json`): package `kubai-icons-react-native`, scripts: `none`
- Node (`packages/react-native/example/package.json`): package `kubai-icons-react-native-example`, scripts: `start, ios, android`
- Go (`go.mod`): dependencies downloaded via `go mod download`
- Rust (`Cargo.toml`): crates fetched via `cargo fetch`
- Swift (`Package.swift`): iOS/macOS SwiftUI package

### Platform & Environment Notes

- iOS/SwiftUI/Xcode target: source & skills installed; native Xcode compilation requires macOS.

## Detailed Skill Instructions (From Repository)

### Source: `SKILL.md` (`kubai-icons`)

Preserved copy: `subskills/skill.ref.md`

> 生成一套风格统一的功能图标，有三种风格可选。分层动态（默认）：沿用 Lumno 书签文件夹图标的构造，后片、内容、前片分层，外描边，所有颜色从一个主色推导，悬停时形变，也可以导出静态 SVG。双色面性：16 网格的实心双色图标，浅色主体加主色点缀，悬停时有表现含义的动效，也可以导出静态 SVG，适合界面里的小尺寸图标。线性：24 网格的圆角线条，线宽随文字字重调整（0.5–3），一份绘制得到线性、线性双色、面性、面性填充四种变体，悬停时有表现含义的动效，也可以导出静态 SVG。用户要做图标、功能图标、动态图标、静态 SVG 图标、面性或双色图标、duotone 图标、线性或描边图标、outline 图标、icon set、带 hover 动效的图标，或要往这套图标里加新图标时使用。

# Kubai Icons

这个 skill 自带三种风格的完整实现：每种都有规则、范例图标、自检脚本和导出脚本。你的工作是按规则写新图标，不是重写引擎。

## 三种风格

| 风格 | 样子 | 交付 | 规则 | 适合 |
| --- | --- | --- | --- | --- |
| 分层动态（默认） | 文件夹式的后片、内容、前片分层，外描边，投影和内发光，悬停时形变 | 动态 SVG + JS，或静态 SVG | `PROMPT.md` | 网页、营销页、需要动效和质感的地方，常用 24–96px |
| 双色面性 | 16 网格的实心图标，浅色主体加主色点缀，两色直接相接 | 静态 SVG，或 SVG + JS 的悬停动效 | `styles/duotone/SKILL.md`（单独的 skill `kubai-duotone`） | 界面里的导航、按钮、列表、标签页，常用 16–48px |
| 线性 | 24 网格的圆角线条，线宽 0.5–3（常规 2），线性、线性双色、面性、面性填充四种变体 | 静态 SVG，或 SVG + JS 的悬停动效 | `styles/line/SKILL.md`（单独的 skill `kubai-line`） | 和文字并排的界面图标，如工具栏、菜单、表单，常用 16–32px |

用户说"面性""实心""填充""双色""duotone""bulk""两种颜色"，或要的是界面里 16–24px 的小图标，就是双色面性。用户说"动态""悬停""hover""动效""分层"，或没有提到风格但要放在网页里，就是分层动态。用户说"线性""线条""描边""outline""line""SF Symbols"，或要求线宽跟文字字重匹配，就是线性。说不清时，先问一句，并用上表说明区别。

用户给了导出规格时，由规格决定风格，不套用默认的分层动态：

| 规格里出现 | 风格 |
| --- | --- |
| 线宽（stroke）、线性双色（line-duo）等变体（variant）、24 网格 | 线性 |
| 主色加辅色（primary、secondary）、16 网格 | 双色面性 |
| 色板名（palette）、悬停状态（state）、投影边距（pad） | 分层动态 |

一份规格要几种样子时，每种各按对应的风格做一份。规格里有哪种风格都不支持的参数，用最接近的参数，并在交付说明里写明对应关系。无法向用户提问时，按上面的规则选定，在交付说明里写出理由。

## 包里有什么

- `PROMPT.md`：全部设计规则，每一条都是硬性要求。动手前完整读一遍。
- `src/engine.js`：引擎。颜色推导、外描边遮罩、厚度带渐变、投影和内发光滤镜、插值动画、色板都在这里。直接复用，不要改。
- `src/icons.js`：范例图标。新图标按同样的格式追加。
- `src/app.js`、`index.html`：展示页。`ORDER` 决定展示哪些图标、按什么顺序排。
- `scripts/check.mjs`：自检脚本。在无头浏览器里截出静止、悬停、悬停过程的中间帧、24px、28px 和所有色板，读出每一页的脚本报错，并用 `scripts/measure.js` 对照 `PROMPT.md` 里能量化的规则逐个测量，结果写进 `findings.md`。临时文件都放在输出目录里，跑完自动清理。
- `scripts/chrome.mjs`：自检和导出共用的无头浏览器工具。
- `scripts/measure.js`：测量规则的代码，由自检脚本加载。量的是动作有没有跳帧、结束时是否平稳停下，尺寸和居中，分层，线宽，过小的细节，细缝，被盖住的描边露头，尖角接缝处的毛刺，以及落在背景上却没有描边的边。
- `scripts/export.mjs`：静态导出。把图标渲染成不依赖脚本和样式表的独立 SVG 文件，可以指定色板、主色和静止或悬停状态。

以上为分层动态风格的文件。双色面性风格是独立的 skill（`kubai-duotone`），文件位于 `styles/duotone/`；线性风格也是独立的 skill（`kubai-line`），文件位于 `styles/line/`。两者的规则、文件说明和流程见各自目录中的 `SKILL.md`。

## 必做的步骤

分层动态的图标，以下每一步都要做。只借用视觉规则、另写内联 SVG 加 CSS 悬停，不算完成。双色和线性各有自己的流程，见各自目录中的 `SKILL.md`。

1. 归入一个关键形状，再开始画（`PROMPT.md`）。
2. 图标写进 `src/icons.js`，用 `svg(u)`、`target(hover, state)`、`draw(p, E)` 三段式接口，由 `src/engine.js` 绘制。
3. 名字加进 `src/app.js` 的 `ORDER`。
4. 运行 `scripts/check.mjs`，处理每一条 findings：修掉，或确认后用 `allow` 声明。没有可用的浏览器时，按“环境”一节处理。
5. 交付：动态版交付能运行的页面文件，静态版用 `scripts/export.mjs` 导出。用户指定了目录、文件名或说明文档的，按用户的要求写。
6. 交付说明写明：风格、色板或主色、每个图标的名字和含义、自检结果（通过、剩余的 findings 和理由，或未运行及原因）。

用户要的文件优先：图标画好后就先导出一版到用户指定的位置，写好说明，再按自检结果修改并更新，保证任何时候中断都有可用的交付。

## 流程

1. 确定风格（见"三种风格"）。选择双色面性时：已安装 `kubai-duotone` skill 则使用该 skill，否则阅读 `styles/duotone/SKILL.md` 并按其流程执行，以下第 2–9 步不适用。选择线性时：已安装 `kubai-line` skill 则使用该 skill，否则阅读 `styles/line/SKILL.md` 并按其流程执行，以下第 2–9 步同样不适用。选择分层动态时，阅读 `PROMPT.md`，继续以下步骤。
2. 确定交付形式。用户没说清楚时先问一句：
   - 动态（默认）：SVG + JS，悬停时形变，靠 `src/engine.js` 在页面里运行。适合网页和能跑 JS 的界面。
   - 静态：独立的 `.svg` 文件，没有动效，任何地方都能用：设计工具、原生 App、文档、`<img>`。用户提到"切图""SVG 文件""放进 Figma""App 里用"等，就是要静态。
   - 两者都要：按动态做，最后再导出一份静态。
3. 确定在哪里做：
   - 新做一套：把本 skill 的 `index.html`、`src/`、`scripts/` 复制到目标位置（一个新目录或新仓库），在那份副本里工作。保留每个文件开头的版权声明；`PROMPT.md` 和 `SKILL.md` 只留在 skill 里，不要复制进去（见 `LICENSE` 第 4 条）。用户打算把这套图标作为图标库对外发布或出售（图标包、npm 包、Figma 社区文件、素材站等）时，先提醒对方 `LICENSE` 第 3 条：可以作为自己产品、品牌或组织（包括设计系统）的图标发布，不能作为通用图标库发布。
   - 往已有的一套里加：直接在那份 `src/icons.js` 里追加。
   - 往 kubai-icons 仓库的开源图标库里加：每个图标在 `icons/` 下单独一个文件，格式、命名、角标、关键词和各语言名字见 `docs/authoring.md`，自检用 `node tools/check.mjs --only 名字 --with folder,mail,download`。规则仍以 `PROMPT.md` 为准。
   - 只要静态：同样复制一份到工作目录里画，最后只把导出的 SVG 交给用户。
4. 读产品代码，列出功能。动态版每个功能写一句"物体 + 悬停动作"；静态版只需要确定物体（`PROMPT.md` 第 1 节）。
5. 每写一个图标之前，先在 `src/icons.js` 里找一两个结构最接近的范例读一遍（例如翻开的东西看信封和日历，切出前片的看下载和上传，会旋转的看齿轮和星标），照它们的写法来。
6. 把名字加进 `src/app.js` 的 `ORDER`。用不到的范例，不放进 `ORDER` 就不会显示。
7. 运行自检，把新图标和几个现有图标放在一起看：

   ```bash
   node scripts/check.mjs --only 新图标A,新图标B --with 文件夹,邮件,下载
   ```

   截图和 `findings.md` 在 `check-out/`。脚本报出错误时先修错误；再看 `findings.md`，每一条都指出一个很可能的问题，到截图上确认后修掉，确认是有意为之的可以保留（例如悬停时盖子抬出画布），在图标定义里写 `allow: { 规则名: '理由' }` 声明，它会单独列在 `findings.md` 的 Allowed 部分，不再计入问题；没确认过的不要声明。最后逐条对照 `PROMPT.md` 第 10 节的清单检查。往复类动作看 `frames.png`；查细缝时加 `--scale 3`；查浅主色上的标记时加 `--accent #F59E0B`，把所有图标换成同一个主色。不加 `--only` 就检查整套。静态版看 `rest.png`、`size-24.png`、`size-28.png` 和 `palettes.png` 就够了。
8. 改到全部通过后，更新 README 里提到的图标数量，以及展示页每个断点的列数（列数要能整除图标总数，断点可以增删）。
9. 要静态时，导出到用户指定的目录，并告诉用户用的是哪个色板：

   ```bash
   node scripts/export.mjs --only 新图标A,新图标B --palette 彩色 --out 目标目录
   ```

   `--palette` 按名字选色板（彩色、蓝灰、青瓷、薄荷、薰衣草、杏色、黑色），`--accent #hex` 把所有图标换成一个主色，`--state hover` 导出悬停结束时的样子，`--size` 设定像素尺寸，`--pad` 给投影留出边距。每个图标一个 `名字.svg`。

## 环境

- Node 18 及以上。绘制和导出静态 SVG 不一定需要浏览器：没有浏览器时，`scripts/export.mjs` 改用 jsdom，在工作目录安装一次即可（`npm install jsdom`），导出的图形相同。
- 自检需要无头浏览器：Chrome、Chromium 或 Edge。脚本自己查找，也会找 Playwright 下载的浏览器；环境变量 `CHROME` 可指定路径。
- 所有检查在无头模式下运行，不打开可见窗口，也不影响用户正在使用的浏览器。

### 没有可用的浏览器时

脚本以状态码 3 退出，说明试过哪些浏览器，不生成 `findings.md`。这表示没有检查，不是检查通过。按顺序处理：

1. 试一次 `npx --yes playwright install chromium`（Linux 上缺系统库时加 `--with-deps`），再运行自检。
2. 仍不可用，就跳过自检继续交付，不要反复排查浏览器，也不要改动自检脚本。对照规则逐条人工核对图标代码。
3. 照常导出，并在交付说明里写明“自检未运行”和原因，不要写成已通过。

---

Copyright (c) 2026 Kubai087. Licensed under the Kubai Icons License; see LICENSE.

### Source: `styles/duotone/SKILL.md` (`kubai-duotone`)

Preserved copy: `subskills/styles/duotone/skill.ref.md`

> 生成风格统一的双色面性功能图标：16 网格的实心图标，浅色主体加主色点缀，所有颜色由一个主色推导，悬停时播放表现图标含义的动效，也可导出静态 SVG。新建、完成、删除、AI、关闭等变体用统一的角标生成。用户要求面性、实心、填充、双色、duotone 或 bulk 图标，界面中 16–48px 的功能图标，或向这套双色图标添加新图标时使用。

# Kubai 双色图标

本 skill 包含双色面性风格的完整实现：规则、几何工具、范例、悬停动效、自检和导出。你的任务是按规则编写新图标，不要改写几何或渲染代码。

## 文件

- `GUIDE.md`：全部规则，均为硬性要求。开始前通读。
- `kit.mjs`：几何与渲染，包括平滑圆角、圆角矩形、胶囊、带凸起的主体、关键形状、角标和辅色推导。直接使用，不要修改。
- `icons.mjs`：范例，多为功能图标，包括带角标和关闭斜线的变体。新图标按相同格式追加。
- `motions.mjs`：各范例的悬停动效（`GUIDE.md` 第 11 节）。
- `motion.mjs`：动效运行代码，无依赖，可直接用于页面。
- `check.mjs`：自检。生成各尺寸截图、参考线对位图和 1 倍屏 16px 图，测量关键形状、主色占比、颜色数量、间距、遮挡、小部件尺寸、内嵌部件边距，以及动效是否超出画布，结果写入 `findings.md`。
- `export.mjs`：导出独立 SVG，可更换品牌色，辅色自动推导。
- `chrome.mjs`：自检用的无头浏览器工具。
- `CHANGELOG.md`：历次修改的问题和改法。遇到类似问题先查阅此文件。

## 流程

1. 通读 `GUIDE.md`。
2. 确定交付形式。用户未说明时先询问：
   - 静态：独立的 `.svg` 文件，可用于任何场合。用户提到"切图""SVG 文件""放进 Figma""在 App 中使用"等，即为静态。
   - 带悬停动效：SVG 加 `motion.mjs`，在网页中运行。
3. 确定工作位置：
   - 新建一套：将 `kit.mjs`、`icons.mjs`、`motion.mjs`、`motions.mjs`、`check.mjs`、`export.mjs`、`chrome.mjs` 复制到目标位置，在副本中工作，保留各文件开头的版权声明。`GUIDE.md`、`SKILL.md` 和 `CHANGELOG.md` 只保留在 skill 中，不复制（见 `LICENSE` 第 4 条）。用户打算把这套图标作为图标库对外发布或出售（图标包、npm 包、Figma 社区文件、素材站等）时，先提醒对方 `LICENSE` 第 3 条：可以作为自己产品、品牌或组织（包括设计系统）的图标发布，不能作为通用图标库发布。
   - 向已有的一套添加：直接在其 `icons.mjs` 和 `motions.mjs` 中追加。
4. 按 `GUIDE.md` 绘制：为每个功能确定物体（第 1 节），选定关键形状（第 2 节），先阅读结构最接近的范例（第 8 节）。同一物体的新建、完成、删除、AI、关闭等变体用角标表示（第 12 节），不另画物体。
5. 运行自检（第 9 节），清空 Findings，再按清单检查截图。有动效的图标，在 22px 下确认停留姿态清晰可辨（第 11 节）。没有可用的浏览器时，按“环境”一节处理。
6. 导出（第 10 节），并告知用户所用的主色和辅色。用户指定了目录、文件名或说明文档的，按用户的要求写；说明里写明自检结果。先导出一版，再按自检结果修改并更新，保证任何时候中断都有可用的交付。

```bash
node check.mjs --only 新图标A,新图标B --with folder,lock,calendar
node export.mjs --only 新图标A,新图标B --size 24 --out 目标目录
node export.mjs --primary #0EA5E9 --out 目标目录
```

## 环境

- Node 18 及以上。绘制和导出不需要浏览器。
- 自检需要无头浏览器：Chrome、Chromium 或 Edge。脚本自己查找，也会找 Playwright 下载的浏览器；环境变量 `CHROME` 可指定路径。
- 所有检查在无头模式下运行，不打开可见窗口，也不影响用户正在使用的浏览器。

### 没有可用的浏览器时

脚本以状态码 3 退出，说明试过哪些浏览器，不生成 `findings.md`。这表示没有检查，不是检查通过。按顺序处理：

1. 试一次 `npx --yes playwright install chromium`（Linux 上缺系统库时加 `--with-deps`），再运行自检。
2. 仍不可用，就跳过自检继续交付，不要反复排查浏览器，也不要改动自检脚本。对照规则逐条人工核对图标代码。
3. 照常导出，并在交付说明里写明“自检未运行”和原因，不要写成已通过。

---

Copyright (c) 2026 Kubai087. Licensed under the Kubai Icons License; see LICENSE.

### Source: `styles/line/SKILL.md` (`kubai-line`)

Preserved copy: `subskills/styles/line/skill.ref.md`

> 生成风格统一的线性功能图标：24 网格，参考 SF Symbols 的圆润线条，线宽随旁边文字的字重变化（0.5–3，常规 2），常规线宽下直线边缘落在整像素上，按光学中心摆放。一份绘制得到线性、线性双色、面性、面性填充四种变体，悬停时播放表现图标含义的动效，也可导出静态 SVG。用户要求线性、线条、描边、outline、line、SF Symbols 风格的图标，可调线宽的图标，或向这套线性图标添加新图标时使用。

# Kubai 线性图标

本 skill 包含线性风格的完整实现：规则、几何工具、1665 个范例、四种变体、悬停动效、自检和导出。你的任务是按规则编写新图标，不要改写几何、渲染或动效代码。

## 文件

- `GUIDE.md`：全部规则，均为硬性要求。开始前通读。
- `kit.mjs`：画布数值、线宽、几何、渲染（四种变体和着色）、按规则生成的变体（斜线、角标、圆框、方框）。直接使用，不要修改。
- `smooth.mjs`：平滑圆角、多边形、圆角矩形、圆。
- `spacing.mjs`：间距调小时，把分开的部件移近；例外由图标用 `space` 声明。
- `ends.mjs`：面性中镂空线的端点，按 `ends: 'in'` 或 `'out'` 收进外形或切出外缘。
- `parts.mjs`：多个图标共用的部件（杯形、拱形、心形、定位针、云、星形、齿轮、扬声器）。
- `variants.mjs`：规则生成的变体用的辅助函数：斜线关闭（`off`、`offFill`）和角标缺口（`notched`），分类文件和 `icons.mjs` 共用。
- `tidy.mjs`：整理切口。被遮挡、被斜线或角标切开后，`tidy()` 去掉留下的短钩和碎段；整个分类用 `tidied()`。
- `icons.mjs`、`set/`：范例。最早的 55 个在 `icons.mjs`，其余按分类放在 `set/<分类>.mjs`。每个图标写明各部分的角色和墨量（`plan`、`weights`）、悬停动效 `fx`，需要时写切换目标 `swap`。
- `ai.mjs`：给已有图标加四角星，生成智能功能一族（`<物体>-ai`）。
- `catalog.mjs`、`CATALOG.md`：全部图标的清单，对照 Kubai Icons、Lucide、Hugeicons 和 SF Symbols 的语义。
- `motion.mjs`：动效运行代码，无依赖，可直接用于页面。
- `check.mjs`：自检。以 1.5 到 2.5 的每一档线宽和线性、面性两种变体渲染，测量关键形状、画布、间距、墨量、主体、线宽、整像素、光学中心、面性镂空留下的细边和残片，切开后留下的碎段（`stub.mjs`），线条端点穿出相连的笔画（`poke.mjs`，静止和动效的每一帧），弯箭头的方向（`arrow.mjs`），以及动效是否超出画布，结果写入 `findings.md`，并输出总览图、参考线叠图和逐帧图。
- `preview.mjs`：四种变体并排的预览图，用于检查线性双色和面性填充。
- `export.mjs`：导出独立 SVG，可选线宽、变体和颜色。
- `build.mjs`、`page.*`：预览页，构建为独立的 `index.html`。
- `chrome.mjs`：自检和预览共用的无头浏览器工具。
- `CHANGELOG.md`：历次修改的问题和改法。遇到类似问题先查阅此文件。

## 流程

1. 通读 `GUIDE.md`。
2. 确定交付形式。用户未说明时先询问：
   - 静态：独立的 `.svg` 文件，选定线宽和变体。用户提到"切图""SVG 文件""放进 Figma""在 App 中使用"等，即为静态。
   - 带悬停动效：SVG 加 `motion.mjs`，在网页中运行。
3. 确定工作位置：
   - 新建一套：将 `kit.mjs`、`smooth.mjs`、`styles.mjs`、`spacing.mjs`、`parts.mjs`、`variants.mjs`、`icons.mjs`、`ai.mjs`、`set/`、`catalog.mjs`、`motion.mjs`、`check.mjs`、`sheet.mjs`、`frames.*`、`pixel.mjs`、`optical.mjs`、`sliver.mjs`、`stub.mjs`、`bite.mjs`、`poke.mjs`、`arrow.mjs`、`passed.mjs`、`bends.mjs`、`tint.mjs`、`tidy.mjs`、`ends.mjs`、`preview.mjs`、`export.mjs`、`chrome.mjs`、`build.mjs`、`page.*` 复制到目标位置，在副本中工作，保留各文件开头的版权声明。`GUIDE.md`、`SKILL.md` 和 `CHANGELOG.md` 只保留在 skill 中，不复制（见 `LICENSE` 第 4 条）。用户打算把这套图标作为图标库对外发布或出售（图标包、npm 包、Figma 社区文件、素材站等）时，先提醒对方 `LICENSE` 第 3 条：可以作为自己产品、品牌或组织（包括设计系统）的图标发布，不能作为通用图标库发布。
   - 向已有的一套添加：在对应分类的 `set/<分类>.mjs` 中追加，新分类要在 `set/index.mjs` 登记。
4. 按 `GUIDE.md` 绘制：先写各部分的角色和墨量（第 3 节），选定关键形状（第 1 节），先阅读结构最接近的范例，能复用 `parts.mjs` 的部件就复用。动效表现物体在现实中的动作，有开关状态的写 `swap` 和 `enter`（第 5 节）；物体会转动、翻开或被扫描的，先按第 5.1 节判断是否用立体动作，参考地球、打开的书、笔记本电脑、扫码几个范例。同一物体的关闭、新建、完成等用规则生成的变体，不另画物体（第 4.4 节）。画的时候注意这几条，它们是最常见的返工原因：
   - 只画通用的界面功能图标；具体的衣物、食物、家具、动物、场所不画。部件越少越好，复杂度不超过同类范例（第 3 节、第 7 节）。
   - 主体保持本来的大小和比例，不为辅助部件压扁或缩小；24 px 下、面性和 2.5 粗字重下都要认得出（第 3 节）。
   - 能用线框就不用实心（第 2.3 节）。手、手套等画成一个整体。
   - 一条线接到另一条笔画上时，端点落在那条笔画的中线上，每个字重都不穿出，动效中也不穿出；切开后不留碎段和短钩，用 `tidy()` 整理（第 3.1 节）。
   - 弯箭头沿圆弧方向，转动方向与箭头一致（第 3.2 节）。字母按笔画顺序一笔一笔写出（第 5 节）。
5. 运行自检（第 6 节），清空 Findings，再按清单检查总览图、参考线叠图，以及 `preview.mjs` 输出的四种变体。自检量不出“好不好认”和“好不好看”：在总览图上把新图标和同类范例放在一起，按线性 1.5、2.5 和面性各看一遍。没有可用的浏览器时，按“环境”一节处理。
6. 导出（第 8 节），并告知用户所用的线宽、变体和颜色。用户指定了目录、文件名或说明文档的，按用户的要求写；说明里写明自检结果。先导出一版，再按自检结果修改并更新，保证任何时候中断都有可用的交付。

```bash
node check.mjs --changed                       # 只查上次通过后改过的图标
node check.mjs --only 新图标A,新图标B --out check-out/本次
node preview.mjs --only 新图标A,新图标B --out check-out/本次/preview.png
node export.mjs --only 新图标A,新图标B --stroke 2 --variant outline --out 目标目录
node export.mjs --variant line-duo --color #5A76F2 --out 目标目录
```

## 环境

- Node 18 及以上。绘制和导出不需要浏览器。
- 自检需要无头浏览器：Chrome、Chromium 或 Edge。脚本自己查找，也会找 Playwright 下载的浏览器；环境变量 `CHROME` 可指定路径。
- 自检和预览页用 esbuild 打包页面脚本，运行前先在工作目录安装：`npm install esbuild`。
- 所有检查在无头模式下运行，不打开可见窗口，也不影响用户正在使用的浏览器。

### 没有可用的浏览器时

脚本以状态码 3 退出，说明试过哪些浏览器，不生成 `findings.md`。这表示没有检查，不是检查通过。按顺序处理：

1. 试一次 `npx --yes playwright install chromium`（Linux 上缺系统库时加 `--with-deps`），再运行自检。
2. 仍不可用，就跳过自检继续交付，不要反复排查浏览器，也不要改动自检脚本。对照规则逐条人工核对图标代码。
3. 照常导出，并在交付说明里写明“自检未运行”和原因，不要写成已通过。

---

Copyright (c) 2026 Kubai087. Licensed under the Kubai Icons License; see LICENSE.
