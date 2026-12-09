# dumate

每日自动整理的 AI 工具精选：Agent Skill / 插件、MCP 服务器、生图 Prompt、国内社区玩法。

每天 **06:30** 与 **18:30**（Asia/Shanghai）自动搜集一次，去重后增量追加到对应分类文件；无新增则不产生提交。

最近更新：2026-12-09 18:52（Asia/Shanghai）

## 目录

| 文件 | 内容 | 当前条目 |
| --- | --- | --- |
| [skills.md](skills.md) | Agent Skill 与插件仓库（官方 / 单点能力 / 候选） | 52 |
| [mcp.md](mcp.md) | 官方与垂直领域 MCP server、调试评测工具 | 51 |
| [image-prompts.md](image-prompts.md) | 生图提示词库与可复用模板 | 31 库 + 22 模板 |
| [community.md](community.md) | 小红书、腾讯 SkillHub、国内社区工具 | 49 |

## 条目格式

名称 — Star → 说明 → 亮点 / 注意 → 链接 → 收录日期。同一项目只保留一条，Star 按采集当日更新；已收录条目只刷 Star 并追加「更新」行，不重复插入。

## 数据口径

- GitHub 项目的 Star 与最近提交时间取自 GitHub API，并标注采集日期；
- 国内平台条目为公开文章 / 聚合页的转述，均附原文链接；小红书站内需登录，不做直接抓取。

## 更新日志

- 2026-12-09 18:52：新增 9 条（skills 3 / mcp 2 / image-prompts 2 / community 2），刷新 110 条 Star（skills 47 / mcp 42 / image-prompts 20 / community 1）；当日 06:30 轮未产生提交，本轮 12 条配额全部可用，实际用 9 条。skills 为 xikhar/pixelcore（2,125 星，12-05 建库，像素游戏与帧动画 skill）、mocasus/unprompted（720 星，设计方向协议 + 6 工具 MCP，67 项证据检查与 Tailwind v4 / shadcn 导出）、sidharthrajaram/walle（582 星，清掉 agent 跑完留下的快照、临时产物与 worktree 残留，全本地）；mcp 为 EL4CTEO/rust-blender-mcp（1,076 星，Rust 版 Blender MCP，作者自测工具调用快 20–30 倍）与 meka-im/google-trends-for-agent（427 星，pytrends 停更后的 MIT 替代，CLI + MCP 双入口）；image-prompts 新增模板 21（宋代朋友圈，英文原文可直用，@Panda20230902）与模板 22（T-800 淘宝详情页五段式，@rionaifantasy），均取自 ZeroLu/awesome-gpt-image 的 UI/UX & Social Media 节；community 为 AWS Shared Kiro Crew（re:Invent 2026 官方发布，团队共享记忆 / skills / 计划，每个 Crew 独立身份与预算，12-09 美通社稿国内转载）与 CSDN《Cursor Agent Skills 实战》（12-08 12:56，xmedi-skills 实测，记录两次 agent 绕过 SKILL.md 规程的具体行为）。本轮未见新的官方一手 skill / MCP 大发布，未用「官方大发布」例外。addyosmani/agent-skills 与 koala73/worldmonitor 本轮 Star 抓取失败，保留旧值并标注「Star 未更新（2026-12-09）」。Star 涨幅前列：morluto/rea（+1,133）、obra/superpowers（+507）、garrytan/gstack（+114）。

- 2026-12-08 18:55：新增 2 条（image-prompts 1 / community 1），刷新 104 条 Star（skills 48 / mcp 40 / image-prompts 15 / community 1）；当日 06:55 轮已用 10 条新增配额（skills 3 / mcp 3 / image-prompts 2 / community 2），本轮只剩 image-prompts、community 各 1 个名额，合计 12 条达当日上限，未用「官方大发布」例外——本轮检索未见新的一手官方 skill / MCP 发布。新增为模板 20（经典文本手稿复刻，取自 ZeroLu/awesome-gpt-image 的 Chinese Calligraphy Manuscript Recreation 节，原文 `Generate an image of the authentic manuscript of [classic text title]` 另附情绪变体，适用 GPT Image 2 / 2.5，填空式）与网易号《6个AI机器人组队，第4天全成了失忆实习生》（2026-12-07 15:02，四个编码 CLI 经 MCP + 生命周期钩子共享外置记忆，2,163 条经验折合 390,244 token 的全量历史被压到每次 203–236 token，中位数 228）。Star 涨幅前列：morluto/rea（+587）、mattpocock/skills（+485）、affaan-m/ECC（+469）、nextlevelbuilder/ui-ux-pro-max-skill（+423）、DietrichGebert/ponytail（+326）。

- 2026-12-08 06:55：新增 10 条（skills 3 / mcp 3 / image-prompts 2 / community 2），刷新 97 条 Star（skills 45 / mcp 37 / image-prompts 14 / community 1）；skills 三条：anthropics/claude-plugins-community（4,994 星，Anthropic 官方社区插件市场只读镜像，每晚从内部审核流水线同步、插件先过自动安全扫描，与 claude-plugins-official 分工是「官方审核的第三方」）、garrytan/gstack（142,830 星，YC 总裁 Garry Tan 开源，/review 读 diff、/office-hours 怼方案、/gstack-ship 一次跑完评审+测试+提 PR，作者公开对照实验 78.9% vs 42.2%）、Leonxlnx/taste-skill（126,784 星，给编码 agent 装 art direction 与审美判断）；mcp 三条：microsoft/mcp（3,920 星，微软 MCP server 工程母仓，非聚合包）、modelcontextprotocol/modelcontextprotocol（9,863 星，MCP 规范本体，schema 2026-07-28）、xerj-org/xerj（25,637 星，Rust 单二进制 AI 搜索 + MCP server）；image-prompts 两条：atuizz/posewear（衣姿 PoseWear，2,586 星，12 图库 5,700+ 素材、中英双语提示词）、YouMind-OpenLab/awesome-gemini-3-prompts（528 星，Gemini 3 创意提示词，CC BY 4.0），第 3 个名额按「宁少写不硬凑」保留；community 新增腾讯云《告别个人提示词复制粘贴：企业级 AI 共享技能库工程化架构与落地实践》（Skill Library = 触发元数据 + SKILL.md + references/ + schemas/）与抖音「每日 GitHub 热门 Skill · 12-07」（首位 RinDig/icm-architect 今日 +2,810 星）。本轮未见官方一手 skill / MCP 大发布，未用「官方大发布」例外，合计新增 10 条，未触达 12 条上限。Star 涨幅前列：morluto/rea、mattpocock/skills、obra/superpowers、affaan-m/ECC、nextlevelbuilder/ui-ux-pro-max-skill。

- 2026-12-07 18:40：新增 1 条（image-prompts 1），刷新 95 条 Star（skills 45 / mcp 36 / image-prompts 13 / community 1）；当日 06:39 轮已用 11 条新增配额（skills 3 / mcp 3 / image-prompts 2 / community 3），按 v7 规则本轮 skills、mcp、community 三类当日 3 条配额已满不再新增，image-prompts 只剩 1 个名额，新增 rockbenben/img-prompt（IMGPrompt，378 星，11-26 仍有提交：5,000+ 双语视觉词条点选拼英文 prompt，目标模型写明 GPT-Image-2 / Nano Banana / Midjourney / FLUX / Seedance / Veo，18 种语言、可 Docker 自托管）；当轮未见官方一手 skill / MCP 发布，未用「官方大发布」例外，当日合计 12 条达上限。Star 涨幅较大：morluto/rea（+556）、mattpocock/skills（+423）、DietrichGebert/ponytail（+338）、obra/superpowers（+306）、affaan-M/ECC（+255，原文 affaan-m/ECC）、ChromeDevTools/chrome-devtools-mcp（+245）。
