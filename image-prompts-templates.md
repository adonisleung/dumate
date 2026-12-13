# 生图 Prompt：可复用模板（11–33）

> image-prompts.md 的模板续篇：模板 1–10 在 [image-prompts.md](image-prompts.md)，本文件承接模板 11–33。
> 维护：每天 06:30 / 18:30 增量追加，Star 与出处口径同 image-prompts.md。

## 可复用模板

### 模板 11：虚拟模特换装，双图输入（Nano Banana Pro）

> Using Image 1 (the garment) and Image 2 (the model), create a hyper-realistic full-body fashion photo where the model is wearing the garment. Crucial Fit Details : The [T-shirt/Jacket] must drape naturally on the model's body, conforming to their posture and creating realistic folds and wrinkles . High-Fidelity Preservation : Preserve the original fabric texture, color, and any logos from Image 1 with extreme accuracy. Seamless Integration : Blend the garment into Image 2 by perfectly matching the ambient lighting, color temperature, and shadow direction . Photography Style : Clean e-commerce lookbook, shot on a Canon EOS R5 with a 50mm f/1.8 lens for a natural, professional look.

- 适用模型：Nano Banana Pro（原案例出自该模型；GPT Image 2 走双图编辑同样能跑）。
- 用法：Image 1 放衣服、Image 2 放模特，三段各管一件事——`Crucial Fit Details` 让衣服按姿势自然垂坠起褶，`High-Fidelity Preservation` 锁住面料与 logo，`Seamless Integration` 对齐环境光与影向；最后一句 `Clean e-commerce lookbook, shot on a Canon EOS R5 with a 50mm f/1.8` 定电商调性，删掉就退化成普通换装图。
- 来源：ZeroLu/awesome-nanobanana-pro 第 4.1 节，原作者案例来自公众号文章。
- 收录：2026-11-30
- 更新：2026-12-08

### 模板 12：撕纸分层叠加（Nano Banana Pro，YAML 结构化编辑指令）

> task: "edit-image: add widened torn-paper layered effect"
>
> base_image:
>   use_reference_image: true
>   preserve_everything:
>     - character identity
>     - facial features and expression
>     - hairstyle and anatomy
>     - outfit design and colors
>     - background, lighting, composition
>     - overall art style
>
> rules:
>   - Only modify the torn-paper interior areas.
>   - Do not change pose, anatomy, proportions, clothing details, shading, or scene elements.
>
> effects:
>   - effect: "torn-paper-reveal"
>     placement: "across chest height"
>     description:
>       - Add a wide, natural horizontal tear across the chest area.
>       - The torn interior uses the style defined in `interior_style`.
>
>   - effect: "torn-paper-reveal"
>     placement: "lower abdomen height"
>     description:
>       - Add a wide horizontal tear across the lower abdomen.
>       - The torn interior uses the style defined in `interior_style`.
>
> interior_style:
>   mode: "line-art"
>
>   style_settings:
>     line-art:
>       palette: "monochrome"
>       line_quality: "clean, crisp"
>       paper: "notebook paper with subtle ruled lines"
>
>     sumi-e:
>       palette: "black ink tones"
>       brush_texture: "soft bleeding edges"
>       paper: "plain textured paper"
>
>     figure-render:
>       material: "PVC-like"
>       shading: "semi-realistic highlights"
>       paper: "plain smooth surface"
>
>     colored-pencil:
>       stroke_texture: "visible pencil grain"
>       palette: "soft layered hues"
>       paper: "rough sketchbook paper"
>
>     watercolor:
>       palette: "soft transparent pigments"
>       blending: "smooth bleeding"
>       edges: "soft contours"
>       paper: "watercolor paper texture"
>
>     pencil-drawing:
>       graphite_texture: "visible pencil grain"
>       shading: "smooth gradients"
>       line_quality: "mixed sharp and soft"
>       tone: "gray-scale"
>       paper: "notebook paper with faint ruled lines"

- 适用模型：Nano Banana Pro（图生图编辑；GPT Image 2 也能吃这类结构化指令，但要拆成单步）。
- 用法：`preserve_everything` 先把人物与画面锁死，`effects` 指定撕口位置（胸口、下腹），`interior_style.mode` 一行切换内层画风（line-art / sumi-e / colored-pencil / watercolor / pencil-drawing / figure-render）；换风格只改这一行，其余别动。
- 来源：ZeroLu/awesome-nanobanana-pro 第 2.15 节，原作者 @munou_ac（X）。
- 收录：2026-11-30
- 更新：2026-12-08

### 模板 13：霓虹涂鸦画廊快照（GPT Image 2.5，填空式 + 负向提示，英文原文可直用）

> Create a 9:16 image in the "Neon Doodle Gallery Snapshot" style.
>
> Subject: [SUBJECT].
> Subject action: [SUBJECT_ACTION].
> Prop or product: [PRODUCT_OR_PROP].
> Location: [kashmir].
> Background elements: [wooden interior ].
> Main handwritten text: "[Focus mode on]".
> Secondary handwritten text: "[keep going]".
> Accent symbol: [ACCENT_SYMBOL].
> Wardrobe style: [WARDROBE_STYLE].
>
> Use a realistic candid phone-photo as the base layer. The setting should feel specific and ordinary: visible walls, art, shelves, labels, tables, lamps, posters, people, bags, shadows, grain, and imperfect handheld framing.
>
> Draw a loud digital marker layer directly on top of the photo. Wrap the main subject with a thick hot-pink contour and a cyan offset glow. Add yellow-orange monster spikes, horns, rays, fins, or sunburst shapes around the silhouette. Scatter rough hand-drawn symbols around the frame: stars, paw prints, spiderweb corners, halos, abstract eyes, plants, flowers, scribble underlines, tally marks, arrows, hearts, and sticker-like blobs.
>
> Place rough uppercase handwritten marker text in open areas, using white, yellow, or lime green. The text should feel funny, personal, distracted, and student-made. Preserve the contrast between a real candid photo and chaotic handmade doodles.
>
> Avoid watermarks, usernames, platform logos, creator IDs, app marks, QR codes, clean vector-only illustration, fully illustrated backgrounds, polished ad layout, luxury editorial styling, perfect typography, empty sterile locations, identifiable celebrities, and tiny unreadable text.
>
> --- VARIABLES ---
>
> [ACCENT_SYMBOL] — star, paw print, spiderweb, halo, abstract eye, plant, flower, underline, arrow, tally mark, or scribble
> [BACKGROUND_ELEMENTS] — real photo details such as wall art, labels, shelves, posters, tables, lamps, signage, crowds, fabric, shadows, and phone-camera grain
> [LOCATION] — art gallery, campus hallway, library, studio critique room, classroom, night market, cafe, bookstore, museum, or city wall
> [MAIN_TEXT] — large hand-drawn caption or emotional headline
> [PRODUCT_OR_PROP] — notebook, tote bag, coffee, phone, headphones, sketchbook, jacket, snack, poster, camera, book, or exhibition card
> [SECONDARY_TEXT] — small handwritten notes, repeated words, short joke, date-like label, or study annotation
> [SUBJECT] — main person, group, student, artist, friend, commuter, shopper, or quiet candid figure
> [SUBJECT_ACTION] — looking at art, studying, walking, waiting, browsing, reacting, hiding, laughing, or holding a prop
> [WARDROBE_STYLE] — casual student streetwear, oversized shirt, hoodie, tote bag, loose trousers, jacket, headphones, sneakers, or art-school layers
>
> --- NEGATIVE PROMPT ---
>
> watermark, username, creator ID, platform logo, app mark, QR code, clean vector poster, fully illustrated scene, polished advertising layout, luxury editorial shoot, sterile studio, perfect typography, perfect sticker sheet, subtle doodles, empty background, corporate mascot, identifiable celebrity, real public figure, tiny unreadable text

- 适用模型：GPT Image 2.5（原帖用该模型；2.x 系可试，但手绘层次与文字准确性会掉）。
- 参数：9:16 竖版；`[]` 内为必填槽位，示例值（kashmir / wooden interior / Focus mode on）可直接替换，留空会让模型自行发挥。
- 成图效果：真实手持手机照打底（墙面、货架、颗粒感），上面叠一层粗厚数字马克笔图层——洋红描边 + 青色偏移辉光 + 黄橙怪兽尖刺，四周散布星星、爪印、蛛网、眼睛等涂鸦符号，叠手写大写标题。作用是「照片 + 涂鸦」的强对比，适合校园 / 展陈 / 市集类封面。
- 用法提示：负向提示已写在正向里（Avoid ...），部分平台支持单独 negative 字段时把它拆过去更稳。
- 来源：https://github.com/youart-open-source/awesome-gpt-image-2-5-prompts/blob/HEAD/prompts/gpt-image-2-5-poster-prompts.md （原作者 @im_shahid7）
- 收录：2026-12-01
- 更新：2026-12-08

### 模板 14：科学图形摘要三栏叙事（GPT Image 2.6，填空式，英文原文可直用 + 中文对照）

> Create a graphical abstract about 【TOPIC】, told from left to right in three stages.
> Left: 【STAGE_1】.
> Center: 【STAGE_2】.
> Right: 【STAGE_3】. A circular magnified inset shows 【ZOOM_DETAIL】.
> Labels, each used once, no other text: 【LABEL_1, LABEL_2, LABEL_3, LABEL_4】.
>
> Style: journal graphical-abstract illustration. Soft semi-realistic medical illustration with gentle volume and subtle hand-painted texture, on a clean white background. Muted, harmonious palette with one accent color. Clear left-to-right narrative, generous white space. Sans-serif English labels only, each label appears exactly once, spelled exactly as given. No cartoon style, no glossy CGI, no dark background, no stock-photo look.

> --- VARIABLES ---
>
> [TOPIC] — 论文标题级的一句话，例如 CAR-T cell therapy against a solid tumor
> [STAGE_1..3] — 按时间顺序的三个动作，写成完整句子而非名词堆叠
> [ZOOM_DETAIL] — 只在放大框里出现的关键分子/结构细节
> [LABEL_1..4] — 图中仅允许出现的英文标签，全大写名词短语，逐个对应上文

中文要点：三段叙事必须能独立读懂；放大框只补充一个细节，别塞第二个故事；标签是硬约束，宁少勿多。

来源：Yila-AI/awesome-scientific-figure-prompts 的 No. 30 CAR-T 案例（结构改写为通用填空模板），仓库 https://github.com/Yila-AI/awesome-scientific-figure-prompts 。

### 模板 15：便利店深夜群像（GPT Image 2 / Nano Banana 2，写实多人街拍）

> Create an ultra-realistic urban street group photo at a convenience store entrance at 10 PM summer night. 3-4 young people briefly chatting at the entrance, someone holding drinks, someone sitting on plastic outdoor chairs, someone standing looking at their phone. Bright white light streaming through the glass doors and windows, warm yellow street lights and distant car headlights outside. Characters wearing everyday clothes: T-shirts, shirts, shorts, jeans, sneakers. No internet celebrity styling. Faces and postures must look like real pedestrians, not overly polished. Environment must include real convenience store elements: freezer stickers, promotional posters, trash cans, entrance mats, glass reflections, shared bikes on roadside, water droplets from drink bottles on ground. The image should look like a very authentic life slice captured by a photographer in the city. Focus on testing natural multi-person interactions, night convenience store lighting, glass reflections, and ordinary people's vibe restoration.

- 适用模型：GPT Image 2；同 prompt 在 Nano Banana 2 上也可跑（原案例两个模型都出了对照图，GPT Image 2 的玻璃反光与人物质感更稳）。
- 用法：核心是「用可核对的环境细节换真实感」——24 小时便利店、白炽灯 + 暖黄路灯的双色光、冰柜贴纸与共享单车这些具体物件，比写「真实感」三个字有效得多；`No internet celebrity styling` 与 `not overly polished` 是压住精修脸的关键句，删掉人物就会变成广告片。换场景只替换店型（夜市摊、奶茶店、加油站）与其对应物件，多人互动的句式不要动。
- 成图效果：夜间多人、玻璃门透光与地面反光同时成立，人物姿态松散不像摆拍，适合做城市生活类封面与社媒配图。
- 来源：ZeroLu/awesome-gpt-image「Photography & Photorealism」章节 Convenience Store Night Scene，原作者 卡尔的AI沃茨（公众号原文，2026-12-02 该 README 更新时收录）。
- 收录：2026-12-03
- 更新：2026-12-08
