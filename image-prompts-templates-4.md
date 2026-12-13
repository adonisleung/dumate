# 生图 Prompt：可复用模板（28–30）

> 模板续篇之四：1–10 在 [image-prompts.md](image-prompts.md)，11–15 在 [image-prompts-templates.md](image-prompts-templates.md)，16–24 在 [image-prompts-templates-2.md](image-prompts-templates-2.md)，25–27 在 [image-prompts-templates-3.md](image-prompts-templates-3.md)，31–33 在 [image-prompts-templates-5.md](image-prompts-templates-5.md)。

### 模板 28：2003 年数码相机家庭合影（GPT Image 2，填空式，中英原文）
照片的年代感靠「年份 + 相机类型 + 具体人物关系 + 地点」带出来，不靠「复古 / 胶片颗粒」这类形容词。

**Prompt（原文）**

```
Generate a photo from 2003, shot with a digital camera, of five-year-old me with my mom and dad in the courtyard of our residential compound in China.
```

中文原句：`生成一张 2003 年，用数码相机拍摄的，5 岁的我和爸爸妈妈在中国的家，小区院子里的照片。`

- 适用模型：GPT Image 2（按 awesome-gpt-image 库归类）。
- 关键参数：无特殊参数；把「2003 年」「digital camera」换成别的年份与设备，就是另一档质感，其余句式不动。
- 成图效果：偏 2003 年消费级数码机的成像——对比略高、肤色偏暖、细节发糊，家庭合影的随手感强，不像棚拍。
- 来源：@pangyusio（X，https://x.com/pangyusio/status/2046991223395950810），收录于 https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-12-12

### 模板 29：手写笔记本实拍（GPT Image 2，英文原文可直用）
要「像真笔记」就反着写：别要工整，明说要潦草、有划掉的字、不用闪光灯。

**Prompt（原文）**

```
Amateur photo of an open notebook lying flat, filled with handwritten notes in black ballpoint pen. The handwriting is casual and slightly messy, like personnal notes, natural imperfections, crossed out words, underlined headings. Shot from slightly above, natural daylight from a window, no flash. Casual desk setting, shot on iPhone
```

- 适用模型：GPT Image 2（按 awesome-gpt-image 库归类）。
- 关键参数：无；三个「反完美」锚点决定了真实感——`casual and slightly messy`、`crossed out words`、`no flash`，原文里的 `personnal` 拼写照抄即可。
- 成图效果：像随手拍的学习笔记，有涂改与下划线，不会出印刷体；适合做手写素材或笔记配图，但生成的字是模型编的，不能当真实记录使用。
- 来源：@patrickassale（X，https://x.com/patrickassale/status/2044569086013718958），收录于 https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-12-12

### 模板 30：米粒微缩文字（GPT Image 2，文字精度压力测试）
用极端尺度差考验小字渲染，比拼「8K 超清」这类形容词更能看出模型成色。

**Prompt（原文）**

```
A massive pile of rice, and on one single grain of rice there is tiny text that reads "wOw"
```

- 适用模型：GPT Image 2（按 awesome-gpt-image 库归类）。
- 关键参数：无；字数越少越稳，想加压就把 `wOw` 换成 2–3 个词的短句。
- 成图效果：整幅是米堆特写，只有一粒米上有可辨小字；适合快速判断某个模型 / 版本的小字精度是否达标。
- 来源：@adonis_singh（X，https://x.com/adonis_singh/status/2046673729082560919），收录于 https://github.com/ZeroLu/awesome-gpt-image
- 收录：2026-12-12
