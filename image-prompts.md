# 生图 Prompt：库与模板

> 图像生成提示词库（Nano Banana Pro / GPT Image / Midjourney / Flux / Seedream 等）与可直接复用的模板。
> 维护：每天 06:30 / 18:30 增量追加；Star 为采集当日数值（2026-12-21）。

## 提示词库

### RaphaelAI-OpenLab/awesome-gpt-image-2.6-prompts — 49 ★
GPT Image 2.6 / ChatGPT Images 2.6 提示词与成图合集：1000+ 案例，覆盖 Flare 与 Sunburst 两档模型、原生 GIF 循环、SVG 矢量与标注式改图，README 同步 16 种语言。

- 亮点：每条案例标了模型、变体、证据与复用许可，并带独立详情页；README 每天从 CMS 同步（12-25 当天仍在更新）；给出 `gpt-image-2.6-flare` / `gpt-image-2.6-sunburst` 的 API 调用范式示例；MIT。
- 注意：仓库自己写明「prompt 缺失就保持缺失，不要从图反推」，部分第三方 prompt 的复用许可按条目而定；示例图走 R2 外链，离线看不到。
- 链接：https://github.com/RaphaelAI-OpenLab/awesome-gpt-image-2.6-prompts
- 收录：2026-12-25

### xianyu110/awesome-nanobananapro-prompts — 825 ★
Nano Banana Pro 中文提示词合集：精选 50 例给完整原文与教程，另有每日从多个公开仓库合并去重的案例库（当前 941 条，2026-12-20 更新），配在线图库与结构化 `data/cases.json`。

- 亮点：中文写用法、英文留原句，案例按「打开即看 + 折叠 prompt」组织，先看图再抄词；同时说明 4K 输出、最多 14 图合成、5 角色一致性等模型能力边界，跨模型迁移时知道哪条能吃。
- 注意：合并案例来自第三方公开仓库，商用前逐个查署名与授权；「908 精选 / 941 合并」两个数字口径不同，别混用。
- 可直接复用的 prompt（黑白内省肖像，原文，4K / 9:16）：
```text
A high-contrast black-and-white artistic portrait of me (use my image with 100% accurate facial details). I am seated on the floor in a dramatic, cinematic atmosphere, wearing an oversized dark coat that enhances a stylish and mysterious aura. The pose is introspective and expressive: one hand rests near my mouth while my head is turned slightly to the side, capturing a thoughtful mood. Sharp, moody window shadows fall across the wall behind me, creating a striking balance of light and darkness.

The overall style is minimal, emotional, and cinematic blending elegance, mystery, and sophistication in a timeless black-and-white aesthetic.
4k Resolution, 9:16 ratio.
```
- 适用：Nano Banana Pro（Gemini 3 Pro Image）；把 `use my image` 换成自己的参考图，去掉「100% accurate facial details」可减轻过度贴合。
- 链接：https://github.com/xianyu110/awesome-nanobananapro-prompts
- 收录：2026-12-24

### fujc683/awesome-nano-banana-2-prompts — 64 ★
Nano Banana 2 提示词库：252 条按 9 个类目（人像 / 电商 / 海报 / 信息图 / 动漫 / 3D 材质 / 美食 / 建筑 / 自然）分组，每条带预览图、宽高比、提示词语言与完整原文，英日中多语 README。

- 亮点：结构最规整的一类——一条一个 `####`，字段固定为描述 / prompt / 预览图 / 详情，适合按类目批量套用与建自己的模板表；README 记录最后更新 2026-12-24。
- 注意：仓库挂自家 API 分销链接，属引流型维护；prompt 偏通用模板（主体 + 光位 + 镜头 + 比例），细节要自己补。
- 可直接复用的 prompt（编辑感棚拍人像，原文，3:4）：
```text
editorial studio portrait, volumetric fog with rim light, 100mm macro, commercial product photography, 3:4 composition, highly detailed, professional quality
```
- 适用：Nano Banana 2；把 `editorial studio portrait` 换成本地场景（产品 / 食物 / 建筑）即可复用后半段光位与镜头。
- 链接：https://github.com/fujc683/awesome-nano-banana-2-prompts
- 收录：2026-12-24

### glidea/banana-prompt-quicker — 2,401 ★
Chrome 扩展 + 323 条中文生图 prompt：在 Gemini 官网、Google AI Studio、Gemini Enterprise 的输入框右键即可插入，支持上传参考图复刻风格。

- 亮点：prompt 全在 `prompts.json` 里，按工作 / 生活 / 海报 / 表情包等场景分类，可直接读来二次改写；「看到喜欢的风格 → 传参考图」比反推提示词省事。
- 注意：中文口吻是为 Nano Banana Pro / Gemini 写的，迁到 GPT Image 要把「加载并使用××工具作画」这类指令句删掉。
- 可直接复用的 prompt（「Q版角色 LINE 风格表情包」，原文，edit 模式）：
```text
为我生成图中角色的绘制 Q 版的，LINE 风格的半身像表情包，注意头饰要正确
彩色手绘风格，使用 4x6 布局，涵盖各种各样的常用聊天语句，或是一些有关的娱乐 meme
其他需求：不要原图复制。所有标注为手写简体中文。
生成的图片需为 4K 分辨率 16:9
```
- 适用：Nano Banana Pro（Gemini 系）；把「图中角色」换成自己的参考图，4x6 布局可改 3x4 适配微信表情。
- 链接：https://github.com/glidea/banana-prompt-quicker
- 收录：2026-12-19
- 更新：2026-12-25

### jqy-yo/awesome-gpt-image-2-prompts — 200 ★
GPT Image 2 / Nano Banana 提示词数据集：29,767 条带预览图的模板，英、日、中三语，README 按近 60 天访问热度列出 30 条完整原文。

- 亮点：不是只给标题的清单——每条都给可直接粘贴的整段 prompt、分类与建议模型，附 MIT 授权说明；站外有检索与筛选页面。
- 注意：星数不高（112）但内容量在同类里数一数二；部分模板源自第三方合集，商用前看 `LICENSES/NOTICE`。
- 可直接复用的 prompt（Miniature 3D Travel Poster Diorama，原文）：
```text
A photorealistic [Russia] miniature travel-poster diorama on warm cream textured paper. On the left, a realistic hand holds a vintage [RUSSIA DAY TRAVELCARD] featuring a large cut-out window. A detailed miniature city scene physically emerges through the card window and extends outward at a dynamic three-quarter angle, with a red Moscow trolleybus appearing to drive out of the frame. The miniature scene features Saint Basil's Cathedral, the Kremlin, Spasskaya Tower, a Metro sign, pedestrians, winter streets with crosswalks, street lamps, and subtle falling snow. The background is embellished with elegant black-and-gray hand-drawn architectural sketches, ballet dancers, and handwritten travel notes. Warm editorial travel-diary aesthetic, handcrafted 3D pop-up scrapbook effect, tilt-shift miniature realism, cinematic studio lighting, soft shadows, rich red and gold accents.
```
- 适用：GPT Image 2（该条建议模型）；把方括号里的 [Russia]、[RUSSIA DAY TRAVELCARD] 换成本地地标与票券文案即可。
- 链接：https://github.com/jqy-yo/awesome-gpt-image-2-prompts
- 收录：2026-12-19
- 更新：2026-12-25

### soyenriquerocha/claude-banana — 120 ★
把「想法」翻成「能出图的提示词」的 Claude 技能：按七件套公式（主体 / 风格 / 环境 / 光 / 动作 / 机位 / 质感）补全，另有 9 种专业模式（电影、产品、人像、时装、UI、Logo、风景、抽象、信息图）与 70+ 创意技法。

- 亮点：输入可以是 Midjourney / DALL·E / Stable Diffusion 的旧提示词，由它改写成更适合 Nano Banana Pro 的说法；也能套 JSON 模板批量出一组变体。
- 注意：本质是提示词改写器，不替你调生成参数；星数不高（119），技法清单以 README 为准。
- 链接：https://github.com/soyenriquerocha/claude-banana
- 收录：2026-12-18
- 更新：2026-12-25


### EddieTYP/image-prompt-library — 161 ★
本地优先的图片 prompt 库：图片连同它的 prompt、来源、备注一起存，卡片式浏览，按收藏夹与标签整理，要用时能搜回来。

- 亮点：数据落在本地 SQLite + 本地图片，不注册账号也能存、搜、整理；可选接 ChatGPT 与 Grok 做生成与图注建议（请求走各家服务器）。
- 注意：AGPL-3.0，二次分发或改成在线服务先看条款；只解决「存和找」，不替你想 prompt。
- 链接：https://github.com/EddieTYP/image-prompt-library
- 收录：2026-12-16
- 更新：2026-12-25

### QIUZHI27/Ecom-Prompt-Studio — 1 ★
给 Codex / Claude Code 的电商视觉技能包（v3.1.1）：拿商品实拍或文字描述，产出主图、详情页、SKU 图与视频分镜的提示词，带批量处理与成图保真核验。

- 亮点：中文原生，交付物是可直接贴进生图工具的成稿句子而非参数清单；出图后发回 Codex 就能自检画面与画面内文字。
- 注意：项目刚起步（1 星），模板集中在中式电商白底与场景图；品牌调性强的类目仍要自己改口径。
- 链接：https://github.com/QIUZHI27/Ecom-Prompt-Studio
- 收录：2026-12-16
- 更新：2026-12-25

### museaigen/awesome-muse-prompts — 1,586 ★
Muse Image / Muse Video 提示词库：每条带预览图、作者与原始 X 帖链接，另有结构化 JSON 数据集与中英双语 README。

- 亮点：按"时尚特写 / 自拍 Vlog / 男友 POV / 80-90 年代怀旧 / 电影感剧情短片"等场景分册，提示词给全原文并标画幅、秒数、fps，可直接套用；引用回原作者，便于溯源。
- 注意：镜头语言面向 Muse 系模型，迁到 Nano Banana / GPT Image 需重写；新库、星数不高。
- 链接：https://github.com/museaigen/awesome-muse-prompts
- 来源：https://github.com/museaigen/awesome-muse-prompts/blob/main/README_ZH.md
- 收录：2026-12-16
- 更新：2026-12-25

### f/prompts.chat — 181,001 ★
原 Awesome ChatGPT Prompts，现为社区共享、检索、收藏 prompt 的平台，含图像生成专区。

- 亮点：体量与更新速度都在第一梯队，找"别人已经跑通"的写法比从零编快。
- 注意：通用 prompt 为主，生图要先按标签筛，质量参差。
- 链接：https://github.com/f/prompts.chat
- 收录：2026-12-15
- 更新：2026-12-25

### YouMind-OpenLab/awesome-nano-banana-pro-prompts — 14,146 ★
目前最大的 Nano Banana Pro 提示词库，1 万+ 条、16 种语言、带预览图，当日有提交。

- 链接：https://github.com/YouMind-OpenLab/awesome-nano-banana-pro-prompts
- 收录：2026-11-26
- 更新：2026-12-25

### YouMind-OpenLab/awesome-gpt-image-2 — 10,412 ★
2000+ 条 GPT Image 2 提示词，每日更新，带预览与多语言版本。

- 链接：https://github.com/YouMind-OpenLab/awesome-gpt-image-2
- 收录：2026-11-26
- 更新：2026-12-25

### ZeroLu/awesome-nanobanana-pro — 10,507 ★
Nano Banana Pro 精选提示词与成图案例集，按「写实与美学 / 构图与创意实验」等章节组织，每条附上原文 prompt 与出处。

- 亮点：模板都是可直接套的完整句式，不是效果图堆砌；同一作者另有 Seedance 视频提示词库，图文一条线。
- 链接：https://github.com/ZeroLu/awesome-nanobanana-pro
- 收录：2026-11-26
- 更新：2026-12-25

### TanShilongMario/PromptFill — 1,962 ★
给 AI 绘图用的可视化「填空」提示词工作台：把长 prompt 拆成槽位，构建、管理、迭代。

- 亮点：中文界面，适合把一次性灵感沉淀成可复用结构；支持 GPT / Midjourney / Nano Banana。
- 链接：https://github.com/TanShilongMario/PromptFill
- 收录：2026-11-26
- 更新：2026-12-25

### VigoZhao/AI-Visual-Prompt-Cookbook — 1,014 ★
把提示词做成 JSON 风格包，抄一份 style 即可保持整组图统一调性。

- 适用：批量出系列图、电商套图。
- 链接：https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook
- 收录：2026-11-26
- 更新：2026-12-25

### Jermic/awesome-aiart-pics-prompts — 647 ★
3000+ Gemini Nano Banana Pro 提示词与生成案例，中英双语，覆盖摄影、设计、艺术、营销。

- 注意：末次提交 2026-08，更新放缓。
- 链接：https://github.com/Jermic/awesome-aiart-pics-prompts
- 收录：2026-11-26
- 更新：2026-12-25

### langgptai/Awesome-Multimodal-Prompts — 289 ★
GPT-4V 与 DALL·E 3 多模态提示词合集，偏能力演示与用法参考。

- 链接：https://github.com/langgptai/Awesome-Multimodal-Prompts
- 收录：2026-11-26
- 更新：2026-12-25

### gpt-img-2/ai-image-prompt-cookbook — 120 ★
纯中文提示词库，专攻女装、童装、电商主图、产品摄影、小红书封面、广告海报。

- 注意：末次提交 2026-07，内容偏电商模板。
- 链接：https://github.com/gpt-img-2/ai-image-prompt-cookbook
- 收录：2026-11-26
- 更新：2026-12-25

### junxiaopang/all-image-prompts — 63 ★
聚合 Gemini、Midjourney、GPT、Flux、Grok、Seedream 多模型提示词，含在线预览。

- 链接：https://github.com/junxiaopang/all-image-prompts
- 收录：2026-11-26
- 更新：2026-12-25

### freestylefly/awesome-gpt-image-2 — 36,838 ★
Prompt as Code：GPT Image 2 / 2.5 的逆向工程案例库，546 个案例、20 多套工业级模板，每个案例附完整提示词与生成记录。

- 亮点：完整 prompt 可一键复制，还有 2.5 同提示词对比专区（可拖动分割看差异）；另附 Claude Code skill 与插件市场入口，prompt 能被 agent 直接调用。
- 链接：https://github.com/freestylefly/awesome-gpt-image-2
- 收录：2026-11-27
- 更新：2026-12-25

### ai-boost/awesome-image-video-prompts — 3,748 ★
主流图像 / 视频模型的 copy-ready 提示词合集，每条都配真实生成结果。

- 亮点：同一创意跨模型横向对照，适合选模型、定参数；11-24 仍有更新。
- 链接：https://github.com/ai-boost/awesome-image-video-prompts
- 收录：2026-11-27
- 更新：2026-12-25

### ZeroLu/awesome-gpt-image — 2,317 ★
GPT Image 2 / 2.5 的案例库，素材主要来自 X 上的头部创作者，按摄影写实、游戏、UI 与社媒、排版海报等分类，每条都附原文 prompt 与作者链接。

- 亮点：多数案例同时给出 Nano Banana 2 与 GPT-Image 的对照成图，选模型、定参数时有据可依；README 顶部带 Last updated 时间戳，更新节奏一眼可见；本文件新增的模板 8 就出自这里。
- 链接：https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-11-28
- 更新：2026-12-25

### YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill — 1,954 ★
把 1 万+ 条 Nano Banana Pro 提示词做成 agent 技能：按用途检索、内容改写、附样例图。

- 亮点：不用先想关键词，描述想要的画面它就从句库里挑候选；支持 Claude Code 与 OpenClaw，装完即能在对话里找 prompt、改写再出图；与同作者的提示词库仓库配套，库更新它跟着更新。
- 链接：https://github.com/YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill
- 收录：2026-11-28
- 更新：2026-12-25

### YouMind-OpenLab/ai-image-prompts-skill — 1,440 ★
跨模型的提示词检索 skill：1 万+ 条精选 prompt，按 11 个用途分类（社媒图 6,382 条、产品营销 3,709 条、头像 1,064 条…），一句话描述就返回最多 3 条候选。

- 亮点：prompt 与模型解耦，同一句可套 Nano Banana Pro / 2、Seedream 5.0、GPT Image 1.5、Midjourney、FLUX；另有「内容配图」模式，贴文章正文让它按主题挑风格再改写；Claude Code 用 `npx skills i YouMind-OpenLab/ai-image-prompts-skill` 装，OpenClaw 走 clawhub，每日同步两次。
- 注意：与同组织的 nano-banana-pro-prompts-recommend-skill 共用句库但面向全部模型，两个装一个即可。
- 链接：https://github.com/YouMind-OpenLab/ai-image-prompts-skill
- 收录：2026-11-28
- 更新：2026-12-25

### wuyoscar/GPT-Image2-Skill — 6,407 ★
GPT Image 2 / 2.5 / 2.6 的提示词画廊，外加两个 agent skills 和一个 CLI：171 条编号案例分 31 类，每条配参考图，中英文档齐全。

- 亮点：`gpt-image` 管生成与编辑、`get-prompt-from-image` 从成图反推 prompt，CLI 默认 2.6 Flare；还把「图 → GIF」「图 → 网页」这两步也写成可跑的命令，静态图能继续往下走。
- 注意：作者自标最后更新 2026-11-09，2.6 样例较新但整体节奏放缓；CLI 出图按 OpenAI 接口计费。
- 链接：https://github.com/wuyoscar/GPT-Image2-Skill
- 收录：2026-11-29
- 更新：2026-12-25

### shanliuling/dsh-image-gen — 2,207 ★
DeepSeek Harness 的原生生图插件：Agent 自己规划并批量出图，能读画布草图和圈选，还会先去 500+ 灵感库里检索合适的风格模板。

- 亮点：一条消息最多出 10 张且单张失败不影响其余；支持角色一致性（保持同一主体只换场景）、圈哪改哪的局部重绘、同 prompt 多模型对比、GIF 动图；已有 ChatGPT / Grok / Gemini 订阅可直接登录，不必另买 API Key。
- 注意：只在 DSH 里跑，需要 Node ^22.19 或 ≥24；文档以中文为主。
- 链接：https://github.com/shanliuling/dsh-image-gen
- 收录：2026-11-29
- 更新：2026-12-25

### HisMax/RedInk — 5,837 ★
开源的小红书图文一站式生成器：给主题或商品图，产出标题、正文、封面与内页成图，底层用 Nano Banana。

- 亮点：中文界面、可 Docker 自部署（官方镜像 histonemax/redink），版式与提示词已经固化，不必自己拼 prompt；11-27 仍有提交。
- 注意：许可证 CC BY-NC-SA 4.0，商用前先确认授权；官网 RedInk 需邀请码，自部署可绕开。

- 链接：https://github.com/HisMax/RedInk
- 收录：2026-11-30
- 更新：2026-12-25

### youart-open-source/awesome-gpt-image-2-5-prompts — 578 ★
150 条 GPT Image 2.5 提示词库，每条照录原作者原文并标注作者与原帖链接，覆盖 9 类用途。

- 亮点：110 位作者署名、可回溯到 X 原帖，不是二手改写；25 条用 JSON 结构化写法（便于只改一个键而不重写整句）；按海报 / 图上文字 / 信息图 / UI mockup / 产品摄影 / 广告 / 角色概念 / 人像 / 插画分类。
- 注意：星数不算高，质量靠「原文可追溯」而不是规模；README 与 prompts/ 分文件由脚本构建，PR 需改源数据。
- 链接：https://github.com/youart-open-source/awesome-gpt-image-2-5-prompts
- 收录：2026-12-01
- 更新：2026-12-25

### LunarXuan/image-prompt-reverse — 1,587 ★
高还原度「图片反推提示词」Skill（Codex / Claude Code 及兼容 Agent Skills 的环境）：把参考图拆成内容骨架与画风指纹，输出可直接生图的正向词，覆盖整图复现 / 画风迁移 / 构图复用 / 成图定点修词四种模式。

- 亮点：开篇先锁定最影响相似度的 3–5 个视觉锚点，再分层描述，避免"看图说话"式的泛泛概括；默认输出 450–700 中文字符的连续自然语言正向词 + 英文等义版，目标工具支持独立负向词时再补 10–15 条英文负面词；附 17 组参考图/成图对照；末次提交 2026-11-27。
- 注意：GPL-3.0；反推出的是"能复现这张图的描述"，不等于原作者当时的原始 prompt，商业稿仍需自己复核细节。
- 链接：https://github.com/LunarXuan/image-prompt-reverse
- 收录：2026-12-01
- 更新：2026-12-25

### Yila-AI/awesome-scientific-figure-prompts — 64 ★
面向科研图表的 GPT Image 2.6 提示词库，1000+ 条，按学科与图型（图形摘要、机制图、实验设计）分类，每条给英文 + 中文双版本。

- 亮点：prompt 写成带【】槽位的填空模板，换课题只改方括号内容；标签有「每个只出现一次、拼写须一致」的硬约束，成图里的英文不容易糊。
- 适用模型：GPT Image 2.6；示例参数：16:9、英文标签、白色背景。
- 链接：https://github.com/Yila-AI/awesome-scientific-figure-prompts
- 收录：2026-12-02
- 更新：2026-12-25

**示例 prompt 原文（No. 30 CAR-T 实体瘤，可直接改【】内内容）**

```text
Create a graphical abstract about 【CAR-T cell therapy against a solid tumor】, told from left to right in three stages.
Left: 【a patient's T cells engineered to carry a chimeric antigen receptor on their surface】.
Center: 【CAR-T cells leave a blood vessel and push into dense tumor tissue】.
Right: 【a single CAR-T cell attacks a tumor cell, which breaks apart】. A circular magnified inset shows 【the receptor on the CAR-T cell binding an antigen on the tumor cell】.
Labels, each used once, no other text: 【CAR-T cell, Tumor antigen, Infiltration, Tumor killing】.

Style: journal graphical-abstract illustration. Soft semi-realistic medical illustration with gentle volume and subtle hand-painted texture, on a clean white background. Muted, harmonious palette with one accent color. Clear left-to-right narrative, generous white space. Sans-serif English labels only, each label appears exactly once, spelled exactly as given. No cartoon style, no glossy CGI, no dark background, no stock-photo look.
```

### jamez-bondos/awesome-gpt4o-images — 8,193 ★
GPT-4o / gpt-image-1 时代的成图 + 提示词合集，中文社区里传播最广的那批「4o 图」大多能在这里找到原帖与原文 prompt。

- 亮点：每条案例都指回对应的 X 原帖或来源页，不是二手改写；按吉卜力、手办、贴纸、电商主图等风格分章，跨模型对照时可直接当参考；12-02 仍有更新。
- 注意：偏 4o / gpt-image-1 时期，套到 GPT Image 2 或 Nano Banana Pro 上要重调画质与文字约束。
- 链接：https://github.com/jamez-bondos/awesome-gpt4o-images
- 收录：2026-12-03
- 更新：2026-12-25

### NanmiCoder/open-image-prompts — 521 ★
本地优先的开放提示词档案馆：每条 prompt 都配可追溯的成图引用，另附可安装的 Agent Skills，让 agent 在对话里直接检索并套用。

- 亮点：反「只给图不给原文」的做法，prompt 与成图一一对应、来源可查；local-first 设计，图与索引都在本地，不必上传素材；12-02 仍有提交。
- 注意：星数不高，库容量也远小于头部合集，胜在结构化与可追溯；条目质量仍取决于投稿人。
- 链接：https://github.com/NanmiCoder/open-image-prompts
- 收录：2026-12-03
- 更新：2026-12-25

### yawiii/ComfyUI-Prompt-Assistant — 2,634 ★
ComfyUI 的中文提示词助手插件：调用云端 API 或本地 Ollama 做提示词翻译、润色扩写、图像反推与视频反推，预设可一键插入、历史记录可复用。

- 亮点：V2.0.7（2026-12-03）恢复更新，图像反推支持最多 9 图合并反推并补齐 12 种语言节点翻译；支持智谱、硅基流动、Gemini、百度与本地 Ollama 多通道。
- 注意：插件型工具，效果取决于所接模型的翻译与反推质量；长文节点翻译受模型上下文限制，需自行截断。
- 链接：https://github.com/yawiii/ComfyUI-Prompt-Assistant
- 收录：2026-12-04
- 更新：2026-12-25

### fujc683/awesome-gpt-image-2-6-prompts — 87 ★
252 条 GPT Image 2.6（Flare / Sunburst）提示词，按人像、产品、海报排版、信息图等 9 类各 28 条，每条附生成预览图，2026-12-04 仍在更新。

- 亮点：结构统一、可直接抄；写法是「主体 + 光线 + 镜头 + 画幅 + 画质」的配方式，换主体即可复用。
- 注意：仓库带 APIMart 推广链接，属商业导流；星数低，当模板参考而非权威榜单。
- 链接：https://github.com/fujc683/awesome-gpt-image-2-6-prompts
- 收录：2026-12-05
- 更新：2026-12-25

### dongyubin/Awesome-AI-Images-Prompts — 317 ★
中文 AI 生图提示词合集，覆盖 GPT Image 2 / 2.5、Nano Banana Pro、即梦、Seedream 4.0、混元 3.0、Qwen-Image 等十余个模型，当日有提交。

- 亮点：按出图场景组织而不是按模型堆条目——教授白板图、票据风封面、手写学习笔记封面、矢量插画封面、强叙事自媒体封面、黑白灰先锋海报，中文 prompt 改几个字就能直接用；另附成图案例区。
- 注意：README 前段夹带大量免费额度 / 返利链接，取 prompt 只看「GPT Image 2 封面设计」与「AI生图提示词展示案例」两节，别顺着链接注册。
- 链接：https://github.com/dongyubin/Awesome-AI-Images-Prompts
- 收录：2026-12-05
- 更新：2026-12-25

### sjh9714/krea2-wildcards — 39 ★
514 条 Krea 2 Turbo 提示词，每条配一张成图与 ComfyUI wildcards，网页画廊可一键复制。

- 亮点：prompt 文本 MIT、带 verify CI，适合做风格抽样与 wildcard 组合；同为「提示词 + 成图」结构，比纯清单更好核对。
- 链接：https://github.com/sjh9714/krea2-wildcards
- 收录：2026-12-06
- 更新：2026-12-25

### bayue-syj/shuixian-prompts — 691 ★
中文 AI 绘画提示词库「水仙的AI提示词」：6,343 条提示词，15 大类 / 79 细类，每条配生成效果图，站点纯静态、数据以 JSON 开源。

- 亮点：覆盖 Midjourney、Stable Diffusion、Flux、ChatGPT、Gemini，以及即梦、可灵、豆包、海螺、文心一格等国产模型；检索支持关键词模糊匹配、拼音首字母（输入 `sbpk` 直接出「赛博朋克」）、媒介 / 风格 / 色调标签分面与 `Ctrl + K` 命令面板；12-03 仍有提交。
- 注意：仓库里是站点代码与 JSON 数据（`shuixian-unified/data/`），原图放在 Cloudflare R2，取 prompt 去在线站点比翻仓库快。
- 链接：https://github.com/bayue-syj/shuixian-prompts
- 收录：2026-12-06
- 更新：2026-12-25

### smixs/visual-skills — 1,011 ★
两个 Claude Skill 把 agent 变成摄制组：`video` 按导演 / 编剧 / 剪辑的思路写视频 prompt，`image` 按美术指导的思路写图片 prompt，并按目标模型套用其原生语法。
- 亮点：先立「戏剧性」再谈语法——场景公式（desire + obstacle + geometry + gaze + rhythm）、三段镜头卡（焦段 / 时长 / 剪辑点）、终帧规则；对 `cinematic`、`epic`、`stunning` 等占位形容词直接禁用；图片侧在 Nano Banana 与 GPT Image 2.5 之间按任务选型。CC BY 4.0。
- 链接：https://github.com/smixs/visual-skills
- 收录：2026-12-07
- 更新：2026-12-25

### rockbenben/img-prompt（IMGPrompt） — 379 ★
中文点标签、英文出 prompt 的生图提示词编辑器：5,000+ 条视觉词条按主体与类别铺开，点选即在右侧拼成模型要的英文原句。
- 亮点：词条带预览图与 18 种界面语言，几乎每个词都有成图对照，解决「知道要什么效果、不知道英文叫什么」；目标模型写明 GPT-Image-2、Nano Banana、Midjourney、FLUX、Seedance、Veo、Kling；支持导入自有 JSON 词库（≤2 MB）、负向词与光照 / 画质预设；纯静态无后端，`docker run -d -p 5666:5666 ghcr.io/rockbenben/img-prompt:latest` 即可自托管；11-26 仍有提交。
- 注意：只有「翻译框」会把输入发到公共免费端点；词条预览图走 CDN，离线只剩文字标签。
- 链接：https://github.com/rockbenben/img-prompt
- 收录：2026-12-07
- 更新：2026-12-25

### atuizz/posewear（衣姿 PoseWear） — 2,791 ★
中文向视觉参考库 + 浏览器创作台：12 个精选图库、5,700+ 条参考素材（人像 / 姿势 / 服饰），每条配中英双语提示词。

- 亮点：零账号零订阅，打开即用；提供在线 demo（posewear.pages.dev），也支持本地跑与 ComfyUI 对接；MIT。
- 链接：https://github.com/atuizz/posewear
- 收录：2026-12-08
- 更新：2026-12-25

### YouMind-OpenLab/awesome-gemini-3-prompts — 531 ★
Gemini 3 创意提示词合集，按用途分类并配成图，CC BY 4.0。

- 亮点：同组织另有 Nano Banana Pro / GPT Image 2 两个万级库，可交叉取用；README 每日由 Action 自动刷新。
- 链接：https://github.com/YouMind-OpenLab/awesome-gemini-3-prompts
- 收录：2026-12-08
- 更新：2026-12-25

### BeatAPI/awesome-nano-banana-3-prompts — 22 ★
Nano Banana 3 提示词画廊：157 条带成图的案例、126 条已公开的完整 prompt，按版式海报 / 人像 / 产品 / 图层遮罩 / 透明 PNG / 科学插画 / SVG 文字等分节，每条标注原作者与原始发布链接。

- 亮点：12-08 起随 Nano Banana 3 上线同步攒起来，是当前少见的「NB3 专属 + 来源可溯」结构化库；每条 prompt 单独一个 .md 文件，可直接 RAW 取。
- 注意：仓库由商用 API 服务 BeatAPI 维护，prompt 版权归原作者，成图托管在其 CDN。
- 链接：https://github.com/BeatAPI/awesome-nano-banana-3-prompts
- 收录：2026-12-10
- 更新：2026-12-25

### EvoLinkAI/Awesome-Nano-Banana-3-usecases-library — 490 ★
Nano Banana 3 用例库，按 Live2D、Web 设计、游戏开发、3D 贴图、专业设计、漫画、360° 全景等分类，每条给预览图 + 可复制 prompt。

- 亮点：每个用例带独立详情页（`nano-banana-3/usecases/nb3-*.md`），能直接拿到原文 prompt 与作者出处；12-13 仍在更新，多语言 README（含简中）同源。
- 注意：仓库由商用 API 服务 EvoLink 维护，prompt 版权归原作者；详情页里的地址跳转到其 playground。
- 链接：https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library
- 收录：2026-12-14
- 更新：2026-12-25

### CoderLim/awesome-ai-image-prompts — 30 ★
1,729 条与模型无关的生图 / 改图 prompt 合集，分 14 个生成类目与 19 个参考图类目（换装、换背景、构图、重绘等），每条保留完整原文与原作者出处。

- 亮点：条目直接给可复制的完整 prompt 代码块，不是缩略描述；姊妹库 awesome-nano-banana-3-prompts 同结构；12-14 仍有提交。
- 注意：星数很低（30），优点是结构干净而不是效果验证过——示例来自原作者，未逐条复现；仓库由商用 API 服务引流，详情页会跳到其 playground。
- 链接：https://github.com/CoderLim/awesome-ai-image-prompts
- 收录：2026-12-15
- 更新：2026-12-25

### shihaanhussain/odysseus — 110 ★
5,109 种动画 / 影像 / 画面风格库：每种风格配一条详细正向 prompt、一条负向 prompt 和一段镜头方案，另有在线画廊与 Claude skill。

- 亮点：一份数据同时服务生图与生视频，负向 prompt 齐全，适合「先定风格再出图」；`data/styles.json` 可直接程序化调用，不用手抄。
- 注意：内容 CC BY 4.0、代码 MIT，商用要署名；风格偏电影 / 游戏 / 梗图，产品图与电商场景覆盖少。
- 链接：https://github.com/shihaanhussain/odysseus
- 收录：2026-12-15
- 更新：2026-12-25

### wquguru/shisei — 644 ★
CC0 人体姿势参考库：4 个系列共 280 个姿势 × 5 个机位，以干净线条稿为主，多数视角另附 clay / depth / normal 贴图，供 Nano Banana、ChatGPT、ComfyUI、Midjourney 等做构图与姿态参考。

- 亮点：全部 CC0，可商用；姿势名有日 / 中 / 英 / 韩四语，检索方便；线稿可直接当 ControlNet 输入，depth / normal 图能喂给需要空间结构的模型。
- 注意：是参考图库不是提示词文本，prompt 还得自己写；官方称 1212 张线稿通过 QC，个别姿势细节仍需自己修。
- 链接：https://github.com/wquguru/shisei
- 收录：2026-12-17
- 更新：2026-12-25

### flowith-ai/awesome-gpt-6.3-astra — 975 ★
把 X 上 GPT-6.3 Astra 的作品编成索引：2,896 条作品、364 条带可复现的代码 / 演示 / prompt / 配方、46 个资源，每条都链回原帖与成片。

- 亮点：不只列标题——配方页把「作者怎么做的」与「你可以怎么复刻」分开写，原帖没给 prompt 时就直说没给，不硬编；12-14 抓的数据，随新作品更新。
- 注意：主体是视频 / 3D / 前端作品，纯出图 prompt 占比不高；配方里提到的 Seedance 2.5、Kling 4.0、Veo 3.1 的价格与可用地区需自查。
- 可直接复用的 prompt（复刻官方发布片，原文）：
```text
Using GPT‑6.3 Astra, make a short launch film like @OpenAI's GPT‑6.3 Astra launch film: the model takes it end to end, from the plan and the shots to the sound and the final cut. Make it about: [your subject]. About two minutes, delivered as one finished MP4.
```
- 适用：GPT-6.3 Astra（Codex 里跑）；把 `[your subject]` 换成自己的主题，时长与交付形态写死在 prompt 里比事后剪辑省事。
- 链接：https://github.com/flowith-ai/awesome-gpt-6.3-astra
- 收录：2026-12-21
- 更新：2026-12-25

### flatkey-ai/awesome-images — 757 ★
Flatkey 的商用图 Prompt 库 + CLI（Image Buddy）：面向产品图、电商主图、社交广告、头像、App 视觉与海报的可套用模板，一条命令出图而不是停在「给你一段 prompt」。

- 亮点：`npx @flatkey-ai/image-buddy generate --prompt "..."` 直接生成，`render <模板> --var "产品名称=..."` 按变量批量套模板；模板统一用 `{{变量}}` 占位，官方示例 `premium-product-hero` 就给 4 个可替换变量（产品名称 / 品牌调性 / 核心卖点 / 主色）；默认走 Nano Banana，`--model gpt` 才切 GPT Image；12-25 仍在更新，多语言 README（含简中）。
- 注意：仓库没有 LICENSE 文件，模板的商用与再分发条款要自己确认；出图依赖 Flatkey 付费 API key（新号充 5 美元到 10 美元额度，活动写到 2026-12-31），不是纯本地免费方案；「比官方便宜 20%」是官方自述，下单前自己比价。
- 链接：https://github.com/flatkey-ai/awesome-images
- 收录：2026-12-27

## 可复用模板
### 模板 17：七件套公式（Subject → Style → Environment → Lighting → Action → Camera → Texture）
Claude Banana 主张每条生图提示词按七个固定位置填满，缺哪格补哪格，比堆形容词稳定。下面是 README 里 7-Piece Formula 表的示例值拼成的一整句（英文原句，主体可整体替换）。

```text
A gray tabby cat curled up on a stack of books, warm watercolor illustration with soft edges, inside a small bookshop cafe with wooden shelves, honey-gold afternoon light from a bay window, the cat is sleeping with one paw draped over a book spine, eye-level close-up with a slightly overhead angle, worn leather book covers, soft fur, steam rising from a mug.
```

- 要点：顺序固定为 主体 → 风格 → 环境 → 光 → 动作 → 机位 → 质感；最常被跳过的是质感（Texture），它也是「照片感」与「AI 味」的分水岭。
- 适用：Nano Banana Pro（该技能按此公式生成与改写提示词）；迁到 GPT Image 2.x 时，把机位写成景别 + 焦段、把质感并进主体句，其余位置照填。
- 来源：https://github.com/soyenriquerocha/claude-banana#the-7-piece-formula
- 收录：2026-12-18


### 模板 1：自拍 → 职业商务照（Nano Banana Pro，人脸保持一致）

> Keep the facial features of the person in the uploaded image exactly consistent. Dress them in a professional navy blue business suit with a white shirt. Background: clean, solid dark gray studio photography backdrop with a subtle gradient, slightly lighter behind the subject and darker towards the edges. Photography Style: Shot on a Sony A7III with an 85mm f/1.4 lens, creating a flattering portrait compression. Lighting: classic three-point lighting setup. Render natural skin texture with visible pores, not an airbrushed look. Add natural catchlights to the eyes. Final image: ultra-realistic, 8k professional headshot.

- 改造点：替换 `navy blue business suit` 与 `dark gray backdrop` 换气质；`visible pores, not an airbrushed look` 是防止磨皮过度的关键句。
- 来源：awesome-nanobanana-pro 第 1.5 节，经 CSDN 转述（二手引用）。

### 模板 2：四槽公式（主体 → 风格 → 环境 → 技术参数）

> 一家街角复古咖啡店，红砖外墙挂着暖色串灯，玻璃窗内咖啡师正低头拉花，窗外是黄昏时的薄雨，窗内暖黄灯光与街面冷色形成对比，45 度侧视机位，中焦镜头，胶片颗粒感，8K 细节

- 用法：四槽结构固定，换主体即可批量套用；只写"好看的咖啡店"出来就是图库图，差别在光从哪来、机位在哪。
- 来源：CSDN 公开文章示例。

### 模板 3：年代感用设备参数，不用形容词

| 想要的年代感 | 写进 prompt 的参数 | 出来的效果 |
| --- | --- | --- |
| 90 年代闪光灯 | 1990s-style camera, direct front flash, 35mm lens | 硬闪、暗背景、怀旧光晕 |
| 胶片电影感 | Kodak Portra 400, Golden Hour, film grain, soft focus, bokeh | 柔光颗粒、虚化城市灯光 |
| 日本学生随拍 | low-quality disposable camera, clumsy snapshot, 3:2 | 低质、歪斜、生活感 |
| 千禧年数码机 | early-2000s digital camera aesthetic, harsh flash, muted cool tones | 高光过曝、屏幕颗粒 |

### 模板 4：七层结构

交付目标 → 主体与场景材质 → 机位光线 → 画面文字 → 比例色彩 → 风格参考 → 负面约束。

- 用法：先写用途再挑模板，比刷图后反推省事。
- 来源：istarry 公开文章。

### 模板 5：杂志封面板式

高级时尚封面：参考图定人 → 黑白人像 + 米白背景 → 低机位、下颅线清晰 → 超大衬线标题压住头顶 → 侧栏文字 + 发行日期 → 高分辨率竖版比例。

- 完整中文 prompt 见来源（awesome-gpt-image-2-prompts 中文镜像）。
- 来源：https://github.com/liuxin2533/awesome-image-prompts
- 更新：2026-12-18

### 模板 6：漂浮奢侈品产品图（Nano Banana Pro，填空式，原文可直用）

> Product:
> [BRAND] [PRODUCT NAME] - [bottle shape], [label description], [liquid color]
>
> Scene:
> Luxury product shot floating on dark water with [flower type] in [colors] arranged around it.
> [Lighting style - e.g., "golden hour glow" / "bright fresh light"] creates reflections and ripples across the water.
>
> Mood & Style:
> [Adjectives - e.g., "ethereal and luxurious" / "fresh and clean"], high-end commercial photography, [camera angle], shallow depth of field with soft bokeh background

- 适用模型：Nano Banana Pro（同结构也可用于 GPT Image 2 / Midjourney）。
- 用法：三组方括号先填品牌 / 瓶型 / 液体色，再选光位与形容词；水面包围物换成花、冰块、水果就能跨品类复用（香水、酒、护肤品）。
- 来源：ZeroLu/awesome-nanobanana-pro 第 1.17 节（原作者 AmirMušić，@AmirMushich 的 X 帖子）。
- 收录：2026-11-26
- 更新：2026-12-14

### 模板 7：厚涂建筑地标艺术海报（GPT Image 2 / 2.5，4:5 竖版）

> Create a sophisticated fine-art architectural painting of [STRUCTURE / LANDMARK], presented as a highly tactile, three-dimensional impasto oil painting on textured archival paper.
>
> Make [STRUCTURE / LANDMARK] the unmistakable central focal point, shown from a slightly low, frontal perspective so its architecture feels grand, monumental, elegant, and sculptural. Preserve the recognizable architectural features, proportions, silhouette, windows, columns, arches, roofline, ornamentation, materials, and distinctive details of the structure, but reinterpret the entire scene as a handcrafted contemporary oil painting.
>
> Use extremely thick palette-knife impasto with visible raised strokes, layered paint, broken edges, scraped textures, ridges, and expressive overlapping marks. The architecture should appear almost sculpted entirely from paint, with heavy cream, warm stone, soft gray, muted blue, dusty green, subtle charcoal, and delicate antique-gold accents.
>
> Behind the structure, create a simplified atmospheric sky made entirely from thick textured brushstrokes in soft powder blue, ivory, pale gray, and warm white. Keep the background understated, elegant, and painterly so the architectural form remains dominant.
>
> Add subtle environmental details at the bottom — a few bicycles, elegant vintage street lamps, plants, steps, pavement, tiny distant figures, or other small location-specific details — but keep them secondary, miniature, and painterly.
>
> The artwork should sit like a physical painted panel mounted on a warm off-white handmade paper background. Give the painted panel an irregular, naturally torn and rough painted edge, with subtle dimensional shadows around it, suggesting that a thick original artwork has been physically placed onto textured archival paper.
>
> At the bottom of the artwork, incorporate the name of the landmark in beautiful refined italic typography:
>
> "[STRUCTURE / LANDMARK]"
>
> Use sophisticated high-contrast editorial serif lettering, elegant flowing italics, slightly vintage European book-cover styling, subtle antique-gold or muted charcoal ink, perfectly centered and carefully integrated into the artwork. Keep the lettering delicate, tasteful, and legible without competing with the architecture.
>
> If appropriate, add a smaller understated italic subtitle beneath it:
>
> "[CITY, COUNTRY]"
>
> Use generous spacing, refined typography, and a museum-quality art-print composition.
>
> Lighting should be soft and natural, emphasizing the raised impasto texture and creating tiny shadows between layers of paint. Elegant European art-book aesthetic, museum-quality architectural painting, sophisticated vintage travel-art feeling, tactile handmade surface, restrained luxury color palette, painterly realism, highly detailed, atmospheric, timeless, no photorealistic appearance.
>
> Vertical composition, centered architecture, generous off-white negative space around the artwork, premium editorial art print, collectible gallery poster, 8k detail.
>
> --ar 4:5 --style raw

- 适用模型：GPT Image 2 / 2.5（尾部 `--ar 4:5 --style raw` 是 Midjourney 语法，原案例来自 X，两个平台都能用）。
- 用法：把 `[STRUCTURE / LANDMARK]`、`[CITY, COUNTRY]` 换成目标地标即可；关键句是 `extremely thick palette-knife impasto`（定厚涂质感）和 `irregular, naturally torn and rough painted edge`（定「裱在纸上」的实体感），删掉任一句就退化成普通写实画。
- 来源：freestylefly/awesome-gpt-image-2 案例 545，原作者 @Naiknelofar788（X）。
- 收录：2026-11-27
- 更新：2026-12-14

### 模板 8：博物馆图录式中式拆解信息图（GPT Image 2 / Nano Banana 2，竖版长图）

> Please automatically generate a "museum catalog-style Chinese disassembly infographic" based on the [Subject].
>
> The entire image is required to combine a realistic main visual, structural disassembly, Chinese annotations, material descriptions, pattern meanings, color meanings, and core feature summaries. You need to automatically determine the most appropriate main subject, clothing system, artifact structure, era style, key components, material craftsmanship, color scheme, and layout structure based on the [Subject], and the user does not need to provide any other information.
>
> The overall style should be: national museum exhibition boards, historical clothing catalogs, and cultural/museum thematic infographics, rather than ordinary posters, ancient-style portraits, e-commerce detail pages, or anime illustrations. The background uses paper textures such as off-white, silk white, and light tea color, making the overall look premium, restrained, professional, and collectible.
>
> The layout is fixed as:
> - Top: Chinese main title + subtitle + introduction
> - Left: Structural disassembly area, with Chinese lead lines annotating key components, accompanied by close-up details
> - Upper right: Material / craftsmanship / texture area, displaying real texture samples with descriptions
> - Middle right: Pattern / color / meaning area, displaying the main color palette, pattern samples, and cultural explanations
> - Bottom: Dressing order / composition flowchart + core feature summary
>
> If the subject is suitable for character display, use a full-body standing posture of a real person as the central subject; if it is more suitable for artifacts or single structures, change it to a central subject disassembly diagram, but the overall form remains a complete Chinese infographic. All text must be in Simplified Chinese, clear, neat, and readable, without garbled characters, typos, English, or pinyin. The focus is on highlighting real structures, material differences, cultural explanations, and a catalog atmosphere.
>
> Avoid: poster feel, studio portrait feel, e-commerce feel, anime feel, cosplay feel, random annotations, incorrect structures, blurry text, fake materials, excessive decoration.
>

- 适用模型：GPT Image 2 / 2.5、Nano Banana 2（原案例两个模型都跑了对照图）。
- 用法：只填 `[Subject]`（汉服、青铜器、瓷器、古建构件、产品结构都行），版式与风格已写死；`All text must be in Simplified Chinese` 和 `Avoid: ... garbled characters` 是中文不糊的关键约束，删掉就退化成普通插画。
- 来源：ZeroLu/awesome-gpt-image「Typography & Poster Design」章节，原作者 @MrLarus（X，2026 年 11 月）。
- 收录：2026-11-28
- 更新：2026-12-14

### 模板 9：新中式茶饮新品海报（GPT Image 2 / 2.5，3:4 竖版）

> Design a 3:4 vertical poster for a new Chinese trendy tea launch. Use a New Chinese visual style that feels light-luxury and restrained. The palette should be dark green, off-white, and gold, with rice-paper texture, elegant negative space, landscape accents, and modern layout design.
>
> Main subject:
> a visually appealing cold-brew tea with tea leaves, citrus, ice cubes, and touches of gold foil.
>
> The poster must accurately display the following exact Chinese copy:
> "山川茶事"
> "山柚观音"
> "冷泡系列"
> "新品上市"
> "一口清醒，半城入夏"
> "限定尝鲜价"
> "中杯 16 元"
> "大杯 19 元"
> "门店活动"
> "第二杯半价"
> "加 3 元升级轻乳版"
> "每日前 100 名赠限定杯套"
> "推荐风味"
> "观音茶底 / 甜柚果香 / 轻乳云顶 / 冰感回甘"
> "活动时间 4月20日 至 5月10日"
> "扫码点单"
> "SHANCHUAN TEA"
>
> Fine print:
> "图片仅供参考，请以门店实际售卖为准"
>
> Maintain a clear promotional hierarchy while keeping the overall feeling sophisticated rather than cheap or overly e-commerce-like. Pay special attention to small text, numbers, info modules, and Chinese typography aesthetics.

- 适用模型：GPT Image 2 / 2.5（原案例出自该模型；同结构也可套 Nano Banana Pro，但中文字块越多越要挑文字稳的模型）。
- 用法：把品牌名、产品名、价格档位与赠品清单换成自己的，其余版式不动；关键是把所有要出现的字逐条列成 `exact Chinese copy`，再补最后一行收尾，法务提示常被模型漏掉。
- 来源：ZeroLu/awesome-gpt-image「Typography & Poster Design」章节，条目 Chinese Tea Drink Product Launch Poster。
- 收录：2026-11-28
- 更新：2026-12-14

### 模板 10：六格编辑部讽刺漫画（GPT Image 2.6 / 2.5，竖版单页） — 6,407 ★

> A witty six-panel editorial comic on one portrait page, two columns by three rows. Title: JUST A FIVE-MINUTE FIX. Same fictional adult developer, age 30, round glasses, mustard hoodie in every panel. Panel 1: relaxed at a tidy laptop, a tiny task card says CHANGE BUTTON COLOR. Panel 2: opens a cupboard labelled CSS, an avalanche of tangled wires falls out. Panel 3: inspects a small bug with a magnifier, behind it towers a dinosaur labelled LEGACY. Panel 4: now wearing a hard hat, demolishes the room, sign REBUILD EVERYTHING. Panel 5: midnight, exhausted, surrounded by twelve glowing monitors and sticky notes, tiny cat asleep on keyboard, caption THREE DAYS LATER. Panel 6: proud before the same laptop, button is exactly its original blue, small speech bubble IT WAS FINE BEFORE. Clear expressive physical comedy, detailed backgrounds that escalate, crisp ink and flat spot colours on warm white paper, readable exact short text, no extra panels.

- 适用模型：GPT Image 2.6 / 2.5（原案例出自 wuyoscar/GPT-Image2-Skill 画廊「JUST A FIVE-MINUTE FIX」）。
- 用法：把 `Title` 与六段 `Panel` 的情节换掉即可，其余结构别动：先写死「同一角色每格都在场」，再给每格一个物理动作而不是情绪描述，最后用 `no extra panels` 压住格数。
- 来源：https://github.com/wuyoscar/GPT-Image2-Skill （画廊 171 条、31 类，作者 @wuyoscar）
- 收录：2026-11-29
- 更新：2026-12-25

### 模板 11：坐标 + 日期，让模型自己「猜」出历史现场（Nano Banana 3，16:9 横版） — 490 ★

只给经纬度和时间，不点名地点，让模型自己还原 1889 年的巴黎——用来做「同一坐标跨年代对比」系列最省事。

```
Create a realistic photograph at 48.8584° N, 2.2945° E, May 6, 1889, 14:00 hours.
```

- 适用模型：`gemini-nano-banana-3`（Nano Banana 3）；16:9 横版、单张出图。
- 成图效果：埃菲尔铁塔尚未完工的城市全景，建筑高度、街道材质与天空都按 1889 年的技术条件生成，不是现代照片套滤镜。
- 可替换变量：`48.8584° N, 2.2945° E`（经纬度）、`May 6, 1889`（日期）、`14:00 hours`（时刻，控制光照角度与影子方向）。
- 注意：这是「模型想象的历史复原」，不是档案影像；做考据类内容必须标注为生成合成图。
- 提示词原文作者：@asd03521822，来源：https://x.com/asd03521822/status/2131814172568465760
- 用例页：https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library/blob/main/nano-banana-3/usecases/nb3-943.md
- 收录：2026-12-14
- 更新：2026-12-25

### 模板 12：2000 年代镜像自拍（结构化 JSON，Nano Banana） — 10,507 ★

把主体、配饰、摄影、背景拆成 JSON 字段喂给模型，比一段散文更难跑偏；换人只改 `subject`，换场景只改 `background`。

```json
Create a 2000s Mirror Selfie of yourself using Gemini Nano Banana.

{
  "subject": {
    "description": "A young woman taking a mirror selfie with very long voluminous dark waves and soft wispy bangs",
    "age": "young adult",
    "expression": "confident and slightly playful",
    "hair": { "color": "dark", "style": "very long, voluminous waves with soft wispy bangs" },
    "clothing": {
      "top": {
        "type": "fitted cropped t-shirt",
        "color": "cream white",
        "details": "features a large cute anime-style cat face graphic with big blue eyes, whiskers, and a small pink mouth"
      }
    },
    "face": { "preserve_original": true, "makeup": "natural glam makeup with soft pink dewy blush and glossy red pouty lips" }
  },
  "accessories": {
    "earrings": { "type": "gold geometric hoop earrings" },
    "jewelry": { "waistchain": "silver waistchain" },
    "device": { "type": "smartphone", "details": "patterned case" }
  },
  "photography": {
    "camera_style": "early-2000s digital camera aesthetic",
    "lighting": "harsh super-flash with bright blown-out highlights but subject still visible",
    "angle": "mirror selfie",
    "shot_type": "tight selfie composition",
    "texture": "subtle grain, retro highlights, V6 realism, crisp details, soft shadows"
  },
  "background": {
    "setting": "nostalgic early-2000s bedroom",
    "wall_color": "pastel tones",
    "elements": ["chunky wooden dresser", "CD player", "posters of 2000s pop icons", "hanging beaded door curtain", "cluttered vanity with lip glosses"],
    "atmosphere": "authentic 2000s nostalgic vibe",
    "lighting": "retro"
  }
}
```

- 适用模型：Nano Banana / Nano Banana Pro（Gemini 图像）；原案例为 4:5 竖版自拍构图。
- 成图效果：早期数码相机的硬闪光 + 过曝高光 + 颗粒感，配上 CD 机、串珠门帘、海报那一整套 2000 年代卧室背景；人脸走 `preserve_original` 保原样。
- 可替换变量：`subject.description / age / clothing / face.makeup`、`background.elements`、`photography.lighting`（改成 `soft window light` 即可去掉闪光感）。
- 注意：`preserve_original` 只在支持参考图的模型上生效；纯文生图时这句是空指令，得换成具体五官描述。
- 提示词原文作者：@ZaraIrahh，来源：https://x.com/ZaraIrahh/status/1991681614368436468
- 库：https://github.com/ZeroLu/awesome-nanobanana-pro
- 收录：2026-12-15
- 更新：2026-12-25

### 模板 13：多角色叙事编辑海报（GPT Image 2.5 / 2.6，9:16 竖版） — 30 ★

```text
Create a 9:16 high-end multi-character editorial poster about [THEME]. Include 4–7 clearly different characters with distinct ages, roles, personalities, poses, and relationships. Build a believable story around why they belong in the same poster. Use [VISUAL STRUCTURE: oversized typography / layered bands / geometric cuts / circular composition / freeform collage / irregular portrait grid] as the main graphic system. Mix large, medium, and small figures using full-body, half-body, close-up, side-profile, and partial crops. Avoid equal-sized people and evenly spaced layouts. Integrate people directly with typography and graphic shapes through overlap, masking, negative space, cropping, and foreground/background relationships. Use [COLOR PALETTE] with bold editorial typography. Main title: "[TITLE]". All visible text in English. Keep the composition rich, bold, story-driven, and highly designed, with strong thumbnail impact and meaningful information density. Style: contemporary cultural poster, film ensemble poster, independent magazine, Korean editorial design, European graphic design, realistic editorial photography. Avoid generic group photos, repeated faces, same-age characters, rigid cards, simple text-image blocks, regular grids, meaningless filler text, corporate poster styling, 3D type, watermarks, numbering, and sparkle symbols.
```

- 适用模型：GPT Image 2.5 / 2.6（原案例出自 GPT Image 2.5 案例库，2.6 同提示词可复跑对比）；9:16 竖版，适合小红书 / 抖音封面。
- 成图效果：一张「电影群像 + 杂志版式」的海报——4–7 个年龄、身份、姿态都不同的人物，靠大中小三种尺度混排，人物与标题、色块互相穿插遮挡，缩略图下也有冲击力。
- 可替换变量：`[THEME]` 主题、`[VISUAL STRUCTURE]` 版式系统（六选一）、`[COLOR PALETTE]` 色板、`[TITLE]` 主标题；标题强制英文，中文标题建议换成拼音或另加一行中文副标。
- 注意：prompt 里连写了两段 Avoid（反向约束），删掉会明显退回「等大人像排排站」的模板感；要求 4–7 个角色时，人物越多越容易脸崩，先跑 4 人。
- 提示词原文作者：@MrLarus，来源：https://x.com/MrLarus/status/2107862794469302424
- 库：https://github.com/CoderLim/awesome-ai-image-prompts
- 收录：2026-12-15
- 更新：2026-12-25

### 模板 14：雪地回眸慢速肖像（Muse Video，9:16 竖版，单镜 10 秒内）
出处：museaigen/awesome-muse-prompts「雪地白帽女子慢速回眸」。要点：用"沿用首帧"锁人物，动作精确到秒，负向约束一次写全。

**完整 prompt（原文直用）**

9:16 连续镜头，真实时间、动作自然缓慢。沿用本次对话中最早生成的原创竖屏首帧，作为第零帧和人物身份参考。

同一位成年女性：戴白贝雷帽、白针织围巾、双黑辫，穿蓝呢大衣；处于同一个雪地、木屋与冷蓝光环境。既有首帧是身体朝向观看者左侧、头回望镜头的中近景。0–1.7 秒，她以自然呼吸的速度让肩和下巴一同缓慢转向观看者左侧约 40 度，视线先移，脸和肩紧随，眼神柔和，最多看见侧脸。1.7 秒附近转向圆滑过渡；接着在 1.7–3.8 秒缓缓把肩与脸转回镜头，同时拍摄者稳定、匀速走近半步至一步。正脸渐渐移向中心，双眼大约在画高三分之一处，近景的脸宽约占画宽三分之二，白帽接近画顶，白围巾占画面下部，保持浅浅笑容。白手套可随手臂微微靠近围巾下缘，慢慢抬落，避免遮脸。4 秒以后留在接续构图，浅笑、自然眨眼、呼吸。动作像在雪地拍一条慢节奏肖像：转头和肩膀速度连续，辫子自然缓摆，一次轻侧身再回正。全程禁止全背转、旋转甩头、回弹顿挫、瞬移、甩镜、快推、速度突变、切镜、字幕和配乐。

**适用模型与参数**：Muse Video，9:16 竖版，单镜连续，需先有同人物首帧。若改用 Nano Banana 系出静帧，删掉时间轴与镜头运动，只留人物 / 光线 / 构图三段。

### 模板 15：电商白底主图（中文原文，商品实拍 → 1:1 首图） — 1 ★
适用模型：GPT Image 2.x / Nano Banana 3 / Seedream 5.x，1:1 方图；出处：QIUZHI27/Ecom-Prompt-Studio README 示例。

原文（直接套用，替换品类与配件描述）：

> 以实拍为准，保持米白直筒杯的高宽比、同色旋盖的厚度和接缝。杯身直立居中，黑色小标正对镜头，杯盖与杯底完整入画。纯白无缝背景，左前方柔光沿杯身拉出一道窄亮带，杯底只留自然接触影。输出 1:1 商品主图，不添加文字、水印或道具。

- 结构：以实拍为准（锁形）→ 姿态与朝向 → 背景 → 布光与影子 → 输出规格与禁止项。
- 用法：把「米白直筒杯 / 同色旋盖 / 黑色小标」换成你的品类与特征；要场景图就把背景那句换掉，其余结构保持不动。
- 链接：https://github.com/QIUZHI27/Ecom-Prompt-Studio
- 收录：2026-12-16
- 更新：2026-12-25

### 模板 16：同一人物「影棚 → 咖啡馆」两步换景（Nano Banana 3，竖版） — 1 ★
两步走：先文生图出影棚肖像，再把结果当参考图做图生图换场景，人物脸、盘发、耳环保持一致。原文出自 SeeAPI 的 Nano Banana 3 cases（作者 @KhanWasdn），可直接改用。

第一轮（文生图）：

```text
Make a vertical fashion portrait of a South Asian woman in a powder-blue outfit embroidered with silver flowers. Seat her against a warm neutral backdrop with one cheek resting on her hand. Frame closely enough to show the embroidery, loose updo and earrings. Light the face softly from the side.
```

第二轮（图生图，上传第一轮结果作参考）：

```text
Use the studio portrait as the reference. Seat the same woman at a marble café table, now in golden-yellow embroidery, holding a white coffee cup in both hands. Keep her face, updo and earrings recognizable. Let the café greenery fall out of focus.
```

- 要点：第二轮别重复描述长相，只写「保持脸 / 盘发 / 耳环可辨」，把变量留给服装、场景与景深；两句都限定竖幅与近景，避免模型自己改景别。
- 适用：Nano Banana 3（图像编辑 / 图生图）；迁到 Nano Banana Pro 或 GPT Image 时把「reference」换成「use the attached image as identity reference」。
- 来源：https://github.com/SeeAPI/nano-banana-3-prompts/tree/main/cases/portraits/studio-to-cafe
- 收录：2026-12-17
- 更新：2026-12-25

### 模板 18：跨年代名人合影（结构化分区，Nano Banana Pro / 任意主流模型，横幅）
原文把一条人像合影拆成「总述 + 风格与情绪 + 环境」三段写，每段各管一件事，比堆一串形容词更稳。下面是仓库 README 里的英文原句，主体与场景可整段替换。

```text
Create a hyper-realistic, ultra-sharp, full-color large-format image featuring a massive group of celebrities from different eras, all standing together in a single wide cinematic frame. The image must look like a perfectly photographed editorial cover with impeccable lighting, lifelike skin texture, micro-details of hair, pores, reflections, and fabric fibers.

GENERAL STYLE & MOOD: Photorealistic, 8k, shallow depth of field, soft natural fill light + strong golden rim light. High dynamic range, calibrated color grading. Skin tones perfectly accurate. Crisp fabric detail with individual threads visible. Balanced composition, slightly wide-angle lens (35mm), center-weighted. All celebrities interacting naturally, smiling, posing, or conversing. Minimal background noise, but with enough world-building to feel real.

THE ENVIRONMENT: A luxurious open-air rooftop terrace at sunset overlooking a modern city skyline. Elements include: Warm golden light wrapping around silhouettes. Polished marble.
```

- 要点：第一段只定「是什么、什么质感」，第二段全部交给风格与光学参数（8k、浅景深、35mm、中心构图），第三段单独写环境；多人合影最容易糊成一片，靠 `single wide cinematic frame` + `center-weighted` 压住构图，靠 `lifelike skin texture, micro-details of hair, pores` 拉回真实感。
- 适用：原条目对应 Nano Banana Pro（Gemini 图像模型），同样适用 GPT Image 2.x / Nano Banana 3；换模型时把 `8k` 换成目标模型认的分辨率或画幅描述，其余照填。
- 来源：https://github.com/ZeroLu/awesome-nanobanana-pro（第 1.1 节，原帖 @SebJefferies）
- 收录：2026-12-20

### cayden970207/nb3-pixel-character-craft — 1,606 ★
Nano Banana 3 的像素角色流水线：15 个工作室风格 starter → 把你的角色 / 宠物套上去 → 压在 CC0 两骨 IK 白模上 → 提取、自动镜像成可直接进 Godot 4 / Unity / Phaser 3 的精灵表。

- 亮点：把「保持角色一致性」拆成可验证的约束（对称 1px 弹跳、头发零抖动锁、纯 #0000FF 描边），并给固定槽位提取脚本与玫红键控去边缘；V3 新增参数化四足（猫 / 柴犬 / 茶杯猪 / 灵狐），只生成 5 个方向再镜像，官方称省 37.5% 调用。
- 注意：只适合像素风与游戏角色，写实 / 插画场景不适用；多步 CLI（Pillow、numpy）要按 README 跑，白模与 starter 均为 CC0、脚本 MIT。
- 可直接复用的 prompt（2D 横版 chibi 行走帧，原文节选，`side2` / MapleStory 风）：
```text
Generate a 16:9 (2K / high-res) crisp 2D side-scroller chibi pixel-art sprite sheet with
4 characters in a single horizontal row (1x4) on a completely flat, solid pure magenta (#FF00FF) background.

Stamp the exact super-deformed chibi character from Image 1 onto the EXACT 4 poses, positions,
proportions, limb angles, chubby rounded hands, flat horizontal shoes, and SYMMETRIC 1-PIXEL BOUNCE
of the 4 greyscale mannequins in Image 2 (all 4 frames facing RIGHT):

CRITICAL V2 side2 RULES:
1. SYMMETRIC 1px WALK BOUNCE: Frame 1 and Frame 3 are 1 pixel HIGHER (UP); Frame 2 and Frame 4
   are 1 pixel LOWER (DOWN) — match Image 2's exact vertical positions pixel-for-pixel!
2. ZERO HAIR SHIMMER LOCK: Keep the head, face, hair outline, and hair highlight band 100%
   PIXEL-IDENTICAL across all 4 frames — NEVER redraw or shift hair highlights between frames!
3. PROTRUDING HANDS VISIBILITY (DO NOT BURY FRONT HAND BEHIND HAIR OR DARK CLOTHES!):
   - Frame 1 (UP) & Frame 3 (UP): BOTH bright chubby rounded hands MUST clearly protrude OUTSIDE
     the silhouette (front/far hand sticking out RIGHT in front of torso/hair, back/near hand
     sticking out LEFT behind hip) with crisp 1px solid black outlines!
   - Frame 2 (DOWN -1px): wide horizontal scissor leg stride (far leg forward flat, near leg back);
     near hand tucked cleanly forward across waist.
   - Frame 4 (DOWN -1px): energetic wide stride (near leg forward flat, far leg bent & kicked UP
     behind); front hand raised HIGH near cheek, back hand swung wide behind torso!
4. Pure crisp hand-pixeled 2D pixel art matching Image 2's exact 192x108 virtual pixel grid,
   1px pure black (#000000) outer outline around all hair/body/shoes, ZERO blur, ZERO anti-aliasing,
   ZERO drop shadows, ZERO ground line, ZERO text. Flat #FF00FF magenta everywhere outside sprites.
```
- 适用：Nano Banana 3；Image 1 传你的角色、Image 2 传仓库 `mannequins/side_chibi_64/` 对应动作白模卡，一次 4 帧，左向靠镜像。
- 链接：https://github.com/cayden970207/nb3-pixel-character-craft
- 收录：2026-12-21
- 更新：2026-12-25

### 模板 19：铅笔手绘天文台，一镜四天气循环（GPT Image 2.6 Flare，1:1 方形 GIF） — 49 ★
把同一座建筑、同一构图锁死，只让天气在云 → 阵雨 → 彩虹 → 星夜里循环，输出原生 GIF 短循环。

- 可直接复用的 prompt（原文，来自仓库 `cases/raphael-observatory-weather-cycle`）：
```text
A small red-domed observatory on a rocky bluff against a locked circular composition, illustrated as colored pencil over paper. Clouds give way to a shower, dawn rainbow, clear starry sky and then back to drifting clouds. Preserve the building and horizon in every frame. Soft weather transitions in a short square loop.
```
- 参数与效果：GPT Image 2.6（`gpt-image-2.6-flare`），`output_format="gif"`，方形构图；成图里云、雨与夜空都清晰，彩虹偏淡——想让彩虹更抢眼，单独加一句强调 `dawn rainbow`。
- 要点：`locked circular composition` 与 `Preserve the building and horizon in every frame` 是保一致性的两句关键；`short square loop` 控制帧数与循环感，别省。
- 来源：https://github.com/RaphaelAI-OpenLab/awesome-gpt-image-2.6-prompts（cases/raphael-observatory-weather-cycle）
- 收录：2026-12-25
