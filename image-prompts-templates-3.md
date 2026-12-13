# 生图 Prompt：可复用模板（25–33）

> 模板续篇之三：1–10 在 [image-prompts.md](image-prompts.md)，11–15 在 [image-prompts-templates.md](image-prompts-templates.md)，16–24 在 [image-prompts-templates-2.md](image-prompts-templates-2.md)。

### 模板 25：深色 SaaS 分析看板 UI（Nano Banana 3，16:9，正交正视 + 精确数值）
做后台 / 数据看板的 UI 效果图，难点从来不是好看，而是「别画歪、别糊字」：这条 prompt 用「strictly orthographic front-on view」锁死视角，再把 KPI 数值、导航标签逐个加引号写死，产出可直接放进设计稿的界面图。

**Prompt（原文）**

```
High-resolution flat UI screenshot of a modern dark-mode SaaS analytics dashboard web application, strictly orthographic front-on view with zero 3D tilt or laptop bezel.
Color palette: deep charcoal canvas #09090B, elevated card surfaces #18181B with subtle 1px #27272A borders, primary data line in electric cyan #38BDF8, positive metric badges in emerald #22C55E, crisp white #FAFAFA typography.
Layout structure:
- Left slim navigation sidebar with clean minimalist icons and exact labels: "Overview", "Deployments", "API Usage", "Billing"
- Top row of 3 equal KPI cards displaying exact quoted values:
  1) "Monthly Requests" — "4.82M" ("+18.4%")
  2) "Avg. Latency" — "142ms" ("-12ms")
  3) "Error Rate" — "0.04%" ("Healthy")
- Main lower card: smooth glowing area chart titled "API Throughput (24h)" with clean x-axis timestamps ("00:00", "06:00", "12:00", "18:00") and minimal gridlines.
Clean geometric sans-serif UI font (Inter style), sharp pixel alignment, generous inner card padding, zero lorem ipsum, zero tiny unreadable paragraphs, no extra decorative widgets.
```

- 适用模型：Nano Banana 3（`gemini-nano-banana-3`）。
- 关键参数：`16:9`、`2K`、`Thinking: High`；返回 2720×1530 PNG，三个 KPI 值与四个导航标签均清晰可读（作者单次运行记录，非通用基准）。
- 成图效果：正视无透视变形，卡片与网格对齐；颜色、字号、文案全部靠 #HEX 与引号文字约束，不会出现「大概长这样」的糊字。
- 来源：@killer_scofield_d2f41df11（Scofield），2026-12-10，https://dev.to/killer_scofield_d2f41df11/10-high-precision-nano-banana-3-prompts-that-actually-work-ui-transparent-pngs-layers-hex--5b8o
- 收录：2026-12-11

### 模板 26：Die-Cut 开发者贴纸（Nano Banana 3，1:1，透明背景 PNG）
贴纸类需求的关键是「透明靠参数、不靠提示词」：不要在 prompt 里写 white background，而是把 `response_format.background` 设成 `transparent`，prompt 只管轮廓与画风。

**Prompt（原文）**

```
A set of 6 die-cut vinyl mascot stickers of a cheerful Shiba Inu developer: coding on a laptop, holding an espresso, debugging with a magnifying glass, sleeping on a keyboard, celebrating with confetti, and wearing headphones. Flat cel-shaded vector finish, thick even white die-cut vinyl contour around each sticker, generous margin on all sides. Isolated on a transparent background, crisp alpha edges, zero glow, no cast shadow.
```

- 适用模型：Nano Banana 3。
- 关键参数：`1:1`、`2K`、`Background: Transparent`、`Output: PNG`、`Thinking: Medium`；返回 2048×2048、alpha 0–255（作者用明暗楁盘格验证确为透明）。
- 成图效果：六张贴纸白边宽度均匀、边缘无光晕；`zero glow, no cast shadow` 是压掉「贴纸发光」的关键负向约束。
- 来源：@killer_scofield_d2f41df11（Scofield），2026-12-10，https://dev.to/killer_scofield_d2f41df11/10-high-precision-nano-banana-3-prompts-that-actually-work-ui-transparent-pngs-layers-hex--5b8o
- 收录：2026-12-11

### 模板 27：可编辑 SVG 会议海报（Nano Banana 3，3:4，SVG Layering Mode）
要「生成完还能改字」，就得让模型直接产出真文本节点：开 `svg_layering` 任务后，返回的 SVG 里文字是 `<text>`、图形是 `<g>`，改标题只需改文本节点，不用重生成整张图。

**Prompt（原文）**

```
Layered editable 2D vector poster with live editable text for an indie developer conference. Flat mid-century modern Swiss graphic style using a strict 3-color palette: #0F172A deep navy background, #F8FAFC warm white, and #F97316 vibrant orange accents. Few large clean geometric shapes depicting a stylized minimalist satellite dish.
Exact quoted text blocks:
- Headline (top left, bold geometric sans-serif): "BUILD FAST 2026"
- Subheadline (middle left, regular sans-serif): "TOOLS FOR INDIE MAKERS"
- Date badge (bottom right, monospace): "DEC 12 · SAN FRANCISCO"
Clean vector paths, generous negative space, no tiny textures, no extra text.
```

- 适用模型：Nano Banana 3。
- 关键参数：`3:4`、`2K`、`image_config.task: "svg_layering"`、`Thinking: Medium`；返回含 3 个 `<text>`、7 个 `<g>` 的原生 SVG 加一张 PNG 预览，画布 900×1200（与请求的 2K 不一致，以实际返回为准）。
- 成图效果：文字是真文本，把 "BUILD" 改成 "SHIP" 直接重渲即可；只适合几何图形 + 少量文字的版式，复杂插画别指望它分层干净。
- 来源：@killer_scofield_d2f41df11（Scofield），2026-12-10，https://dev.to/killer_scofield_d2f41df11/10-high-precision-nano-banana-3-prompts-that-actually-work-ui-transparent-pngs-layers-hex--5b8o
- 收录：2026-12-11
