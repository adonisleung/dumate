# 生图 Prompt：可复用模板（16–24）

> 模板续篇之二：1–10 在 [image-prompts.md](image-prompts.md)，11–15 在 [image-prompts-templates.md](image-prompts-templates.md)，25–33 在 [image-prompts-templates-3.md](image-prompts-templates-3.md)。

### 模板 16：米粒微缩文字（GPT Image 2，换引号内文字即可）

> A massive pile of rice, and on one single grain of rice there is tiny text that reads "wOw"

- 适用模型：GPT Image 2；关键参数：单主体微距 + 极小字号文字，文字内容用英文引号包住（换词只改 `"wOw"` 这一处，不要另加排版描述）。
- 成图效果：整堆米粒写实堆叠，其中一颗米粒上有能辨认的极小字，用来测模型在极小字号下的英文渲染，而不是版式能力。
- 来源：ZeroLu/awesome-gpt-image「Rice Grain Micro Typography」节，原作者 @adonis_singh 的 X 帖子 https://x.com/adonis_singh/status/2046673729082560919
- 收录：2026-12-04
- 更新：2026-12-08

### 模板 17：360 全景 equirectangular（GPT Image 2 / Nano Banana Pro，填空式）

> 360 equirectangular image of [place]

- 适用模型：GPT Image 2（Nano Banana Pro 同样可用）；关键参数：2:1 等距柱状投影（equirectangular），`[place]` 换成具体地点与时段。
- 成图效果：一张可直接导入全景播放器的 2:1 球面展开图，地平线居中、极区变形自然，适合 VR 场景底图与空间概念图。
- 用法：地点写具体（如 `a Kyoto temple courtyard at dusk with wet stone path`），比只写 `a temple` 稳得多；同句换地点即可批量出系列。
- 来源：ZeroLu/awesome-gpt-image「360 Equirectangular Panorama」节，原作者 @LexnLin 的 X 帖子 https://x.com/LexnLin/status/2046725722320888313
- 收录：2026-12-04
- 更新：2026-12-08

### 模板 18：瑞士风展览海报（GPT Image 2.6，填空式，英文原文可直用）
适用模型：GPT Image 2.6（Flare / Sunburst）；关键参数：3:4 竖版。成图效果：硬光 + 细颗粒 + 胶片色，版式干净、留白克制，适合展览与活动主视觉。

```text
swiss-style exhibition poster, hard directional key light with subtle fill, film grain, analog color science, 3:4 composition, highly detailed, professional quality
```

- 用法：把开头的 `swiss-style exhibition poster` 换成主题（如 `risograph concert poster`、`bold typographic movie key art`），后半段光照 / 画幅 / 画质参数保留，风格即稳定复现。
- 来源：fujc683/awesome-gpt-image-2-6-prompts No. 57，https://github.com/fujc683/awesome-gpt-image-2-6-prompts
- 收录：2026-12-05
- 更新：2026-12-08

### 模板 19：情绪-物体-终帧 + 三段镜头卡（Seedance 2.5，可迁移 Kling / Nano Banana，5 秒多镜头）
适用模型：Seedance 2.5（原文按 ByteDance 官方 prompt 指南写），同一结构可迁移到 Kling 与 Nano Banana Pro 的图生视频；关键参数：5 秒、三镜头，每镜标时间码 / 焦段 / 机位动作。成图效果：每行都是摄影机能拍到的物理事实，模型没有自由发挥的余地。

```text
Emotion: hunger as loneliness. Object: last sausage.
Final image: fridge light dying on his face.

Shot 1 · 0.0-1.6s · wide, 24mm, static
Dark kitchen. He stands with one hand on the fridge
door, not opening it. Only the wall clock moves.

Cut · 1.6-3.4s · medium, 50mm, push-in
The push starts the frame he sees the shelf is empty
— that is what changed. Cold blue light, jaw sets,
one stomach growl, then nothing.

Cut · 3.4-5.0s · macro, 100mm
Two fingers close on the last sausage. Half-beat hold.
Door swings shut, the light dies on his face.
```

- 用法：把三行头（Emotion / Object / Final image）换成自己的情绪、关键道具与终帧，再按同一格式写三段镜头——每段必须给时间码、焦段、机位动作，以及「这一镜改变了什么」。反例是原文并排展示的四形容词写法（`cinematic shot of a man in a kitchen at night, epic lighting, moody atmosphere, 4k`），作者明确把这类词列为禁用。
- 来源：smixs/visual-skills README，https://github.com/smixs/visual-skills
- 收录：2026-12-07
- 更新：2026-12-08

### 模板 20：经典文本手稿复刻（GPT Image 2，填空式，附情绪变体）
适用模型：GPT Image 2（GPT Image 2.5 同样可用）；关键参数：一句式指令 + 书名占位，不写「古风 / 水墨 / 竖排」这类形容词，版式交给模型补。成图效果：整页竖排手稿、朱印与纸纹同时成立，换成任何古典文本都能复现同一质感。

```text
Generate an image of the authentic manuscript of [classic text title]
```

情绪变体（同模板后接一句，让书法本身承担情绪）：

```text
Generate an image of the authentic manuscript of [classic text title], and incorporate the emotional core of the work into the calligraphy
```

- 用法：`[classic text title]` 换成具体书名（如 `the Analects`、`the Tale of Genji`）；要调书风再追加 `in Wang Xizhi style` / `in Yan Zhenqing style`，作者验证加风格词与加强情绪表达的写法都能稳定收敛。
- 来源：ZeroLu/awesome-gpt-image「Chinese Calligraphy Manuscript Recreation」节，原作者 @MrLarus（X）：https://x.com/MrLarus/status/2046627021674168640
- 收录：2026-12-08

### 模板 21：宋代朋友圈（GPT Image 2 / Nano Banana 2，填空式，英文原文可直用）
适用模型：GPT Image 2（源仓库同节标注 Nano Banana 2 也可）；关键参数：整段英文照抄，只替换引号内的人名、菜品、年号与文案。成图效果：手机深色社交界面 + 宋式纹样图标 + 「大宋移动 5G」状态枢，界面细节与历史梗同时成立。

```text
"Song Dynasty People's Moments"/"SONG DYNASTY SOCIAL MEDIA FEED", Ancient and modern time-travel humor fusion interface design style, The image simulates a mobile phone social media interface, but the content is entirely Song Dynasty scenes, The avatar is a portrait of a Song Dynasty literati, Username "Su Dongpo SuShi_Official", Post content "Just arrived in Huangzhou, demoted but feeling okay. Made Dongpo pork myself today, tastes amazing, recipe attached:", The attached image is a close-up of Dongpo pork in Gongbi painting style, Likes list "Huang Tingjian, Qin Guan, Fo Yin etc. 126 people", Comments section "Wang Anshi: Hehe" "Sima Guang: Still the same taste", Interface elements such as the like icon are replaced with Song Dynasty patterns, The status bar shows "Great Song Mobile 5G" and "Third Year of Yuanfeng", The color scheme is mobile phone dark mode paired with elegant Song Dynasty tones, A masterpiece of fun collision between history and social media
```

来源：ZeroLu/awesome-gpt-image 的 UI/UX & Social Media 节，原作者 @Panda20230902（OpenNana 收录）。换朝代/人物的极简变体同仓库另有 `Generate a screenshot of [historical figure name] on [platform name]`。

### 模板 22：T-800 淘宝商品详情页（GPT Image 2，填空式）
适用模型：GPT Image 2；关键参数：把「T-800 robot」换成任意商品，五段结构（三视图 / 价格 / 详情 / 功能 / 使用场景）不要改。成图效果：一次出齐详情页主图区的工业三视图与信息层级，适合硬件、玩具、机械设定类详情页。

```text
Generate image:
Taobao product detail page of a T-800 robot, showing:
front, side, and back three-view drawings of the robot,
product price,
product details,
functions and usage scenarios
```

来源：ZeroLu/awesome-gpt-image 的 UI/UX & Social Media 节，原作者 @rionaifantasy（OpenNana 收录）。

### 模板 23：三色孔版印刷唱片店小志（Nano Banana 3，英文原文可直用）
把「印刷工艺」当风格约束而不是当形容词：只允许三种油墨色 + 暖白再生纸，靠网点与套印偏移出层次。适合做独立小店、展览、zine 封面。

**Prompt（原文）**

```
A vibrant 3-color risograph print illustration using only fluorescent pink, cobalt blue, and sunflower yellow soy inks on warm recycled speckled paper. Depicts a bustling cozy independent vinyl record shop packed with crate-diggers, quirky hand-drawn album covers, hanging potted monstera plants, a cat perched on a turntable, and a banner reading "SIDE B RECORDS". Authentic visible halftone dot screens, charming slight misregistration where inks overlap into purple and vibrant green.
```

**中文对照**

一张鲜明的三色孔版印刷插画，只用荧光粉、钴蓝、向日葵黄三种豆油墨，印在带斑点的暖色再生纸上。画面是一家热闹温馨的独立黑胶唱片店：翻唱片的人挤在箱边，手绘风专辑封面古怪有趣，悬挂的龟背竹绿植，唱机上蹲着一只猫，横幅写着「SIDE B RECORDS」。真实可见的网点网屏，油墨叠印处轻微错位，交叠出紫色与鲜绿。

- 适用模型：Nano Banana 3（`gemini-nano-banana-3`），默认竖版；换店招文字只改引号内内容。
- 关键参数：三种油墨色写死、`halftone dot screens`、`slight misregistration` 是风格三件套，删掉任一就退回普通扁平插画。
- 成图效果：颜色被硬限制在 3 色 + 叠印混色，画面立刻有印刷品质感；错位描述会让文字自带轻微重影，做复古海报比加「vintage」有效。
- 来源：@halshin（hal-shin），2026-12-08，https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/halshin-20-risograph-record-shop.md
- 收录：2026-12-10

### 模板 24：种子到杯子的四段极简信息图（Nano Banana 3，4:5 竖版，英文原文可直用）
信息图最容易翻车的是文字：这条 prompt 用「编号卡片 + 明确标题正文 + zero gibberish」把版面与可读性一起锁死，换主题只替换四段卡片的标题与副文案。适合流程科普、产品原理解释、B 端一页说明。

**Prompt（原文）**

```
Create a clean vertical 4:5 minimalist flat-vector infographic titled 'From Seed to Cup: Specialty Coffee Lifecycle' on a warm cream background with deep forest green accents. Divided into 4 clearly numbered horizontal cards with crisp vector icons and directional arrows: '1. Cultivation — High-altitude cherries grown in volcanic soil', '2. Harvesting — Hand-picked at peak ripeness', '3. Roasting — Precision heat unlocks aroma', '4. Brewing — 93°C water extraction for balanced flavor'. Balanced whitespace, bold geometric sans-serif headings, 100% legible body text, zero gibberish.
```

**中文对照**

做一张干净的 4:5 竖版极简扁平矢量信息图，标题「From Seed to Cup: Specialty Coffee Lifecycle」，暖奶油底色配深森林绿点缀。分成 4 张清晰编号的横向卡片，配利落的矢量图标与方向箭头：「1. 种植——火山土高海拔咖啡樱桃」「2. 采收——全熟期手工采摘」「3. 烘焙——精准热力释放香气」「4. 冲煮——93°C 水萃取均衡风味」。留白均衡，粗体几何无衬线标题，正文 100% 可读，零乱码。

- 适用模型：Nano Banana 3（作者运行清单标注 `gemini-nano-banana-3`，尺寸 2K）；同结构可平移到 GPT Image 2.6。
- 关键参数：`vertical 4:5`、`4 clearly numbered horizontal cards`、`100% legible body text`、`zero gibberish`；中文主题建议把卡片标题与说明一起改写成中文再生成，避免中英混排掉字。
- 成图效果：四段式版面稳定，编号与箭头让读者自然按顺序读；「zero gibberish」是把文字幻觉压下去的关键约束词。
- 来源：@Peter05704721（hx23840），2026-12-08，https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/seed-to-cup-coffee.md
- 收录：2026-12-10
