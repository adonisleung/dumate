# 生图 Prompt：可复用模板（31–33，2026-12-13 新增）

> 模板续篇之五：1–10 在 [image-prompts.md](image-prompts.md)，11–15 在 [image-prompts-templates.md](image-prompts-templates.md)，16–24 在 [image-prompts-templates-2.md](image-prompts-templates-2.md)，25–27 在 [image-prompts-templates-3.md](image-prompts-templates-3.md)，28–30 在 [image-prompts-templates-4.md](image-prompts-templates-4.md)。

### 模板 31：韩系杂志人像，结构化分段写法（GPT Image 2 / Nano Banana 2，9:16 竖版）
把 prompt 按「光 / 场景 / 人 / 妆 / 服装 / 姿态 / 构图 / 表情 / 氛围 / 画质」十行拆开写，比一整段形容词更好改、更好复用。

**Prompt（原文）**

```
9:16 vertical - editorial portrait, single subject soft black mist filter, subtle haze, gentle highlight bloom, muted tones minimal indoor space, clean background, slight texture young Korean woman, minimal makeup, natural skin texture outfit: fitted ribbed knit top or soft camisole layered under a loose shirt, paired with high-waisted shorts or skirt; fabric slightly clings to body shape, soft and natural, no revealing elements hair: slightly messy, natural volume pose: sitting on floor with one leg bent and the other relaxed, body slightly leaning, shoulders not aligned, head tilted composition: subject slightly off-center, negative space present expression: calm, slightly distant, natural lips lighting: soft side light, gentle shadow falloff mood: understated, quiet, subtly sensual through natural body lines, relaxed and unposed quality: fine grain, slight softness, realistic look
```

- 适用模型：GPT Image 2（按 awesome-gpt-image 库归类，同库另有 Nano Banana 2 对照图）。
- 关键参数：比例靠句首 `9:16 vertical` 指定；`soft black mist filter` 是黑柔滤镜，换成 `no filter` 得到干净数码感；`outfit:` / `pose:` / `lighting:` 这些标签可以单独整行替换，模板结构不动。
- 成图效果：低对比、轻雾、留白偏多的杂志内页感，人物姿态松弛不摆拍；因为没有强光比，脸不会出塑料感。
- 来源：@BubbleBrain（X，https://x.com/BubbleBrain/status/2046434670724907395），收录于 https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-12-13

### 模板 32：RAW iPhone 地铁站，用「未处理」反滤镜（GPT Image 2 / Nano Banana 2）
想要手机实拍感，最有效的是明说「RAW、未处理、未修图」，而不是堆「8K、超写实」。

**Prompt（原文）**

```
Create a completely RAW quality, unprocessed, unedited image with full iPhone camera quality. A subway station in USA, a momentary blur. The subway is in motion. In front of the subway, there is an elderly woman and man.
```

- 适用模型：GPT Image 2（库内另有 Nano Banana 2 对照图）。
- 关键参数：三个否定锚点 `RAW / unprocessed / unedited` 决定质感，`a momentary blur` 加运动模糊，`full iPhone camera quality` 给设备口径；换城市、换人物只要改第二句。
- 成图效果：高噪点、动态模糊、白平衡偏冷的随手拍，像站台上匆忙按下的一张；越具体的人物（elderly woman and man）越不容易出网红脸。
- 来源：@WolfRiccardo（X，https://x.com/WolfRiccardo/status/2041192232623972441），收录于 https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-12-13

### 模板 33：一句话地铁随手拍，极简 prompt 的边界（GPT Image 2 / Nano Banana 2）
一句话也能出「路人视角」，可用来测某个模型在信息量极低时还剩多少构图能力。

**Prompt（原文）**

```
A beautiful woman looking at her phone on the subway; a candid photo.
```

- 适用模型：GPT Image 2（库内另有 Nano Banana 2 对照图）。
- 关键参数：只有主体 + 动作 + 场景 + `candid photo` 四个要素，没有任何镜头与光线描述；想加压就补 `phone screen glow`、`other passengers blurred`。
- 成图效果：构图与光线完全交给模型，考验默认审美——同一句话在不同模型上差异很大，适合做版本对比基线，不宜直接当商用成片。
- 来源：@AntCaveClub（X，https://x.com/AntCaveClub/status/2047136306485133428）、@underwoodxie96（X，https://x.com/underwoodxie96/status/2046894877112483997），收录于 https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-12-13
