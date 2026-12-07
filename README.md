# dumate

每日自动整理的 AI 工具精选：Agent Skill / 插件、MCP 服务器、生图 Prompt、国内社区玩法。

每天 **06:30** 与 **18:30**（Asia/Shanghai）自动搜集一次，去重后增量追加到对应分类文件；无新增则不产生提交。

最近更新：2026-12-07 18:40（Asia/Shanghai）

## 目录

| 文件 | 内容 | 当前条目 |
| --- | --- | --- |
| [skills.md](skills.md) | Agent Skill 与插件仓库（官方 / 单点能力 / 候选） | 46 |
| [mcp.md](mcp.md) | 官方与垂直领域 MCP server、调试评测工具 | 46 |
| [image-prompts.md](image-prompts.md) | 生图提示词库与可复用模板 | 29 库 + 19 模板 |
| [community.md](community.md) | 小红书、腾讯 SkillHub、国内社区工具 | 44 |

## 条目格式

名称 — Star → 说明 → 亮点 / 注意 → 链接 → 收录日期。同一项目只保留一条，Star 按采集当日更新；已收录条目只刷 Star 并追加「更新」行，不重复插入。

## 数据口径

- GitHub 项目的 Star 与最近提交时间取自 GitHub API，并标注采集日期；
- 国内平台条目为公开文章 / 聚合页的转述，均附原文链接；小红书站内需登录，不做直接抓取。

## 更新日志

- 2026-12-07 18:40：新增 1 条（image-prompts 1），刷新 95 条 Star（skills 45 / mcp 36 / image-prompts 13 / community 1）；当日 06:39 轮已用 11 条新增配额（skills 3 / mcp 3 / image-prompts 2 / community 3），按 v7 规则本轮 skills、mcp、community 三类当日 3 条配额已满不再新增，image-prompts 只剩 1 个名额，新增 rockbenben/img-prompt（IMGPrompt，378 星，11-26 仍有提交：5,000+ 双语视觉词条点选拼英文 prompt，目标模型写明 GPT-Image-2 / Nano Banana / Midjourney / FLUX / Seedance / Veo，18 种语言、可 Docker 自托管）；当轮未见官方一手 skill / MCP 发布，未用「官方大发布」例外，当日合计 12 条达上限。Star 涨幅较大：morluto/rea（+556）、mattpocock/skills（+423）、DietrichGebert/ponytail（+338）、obra/superpowers（+306）、affaan-M/ECC（+255，原文 affaan-m/ECC）、ChromeDevTools/chrome-devtools-mcp（+245）。

- 2026-12-06 19:02：新增 2 条（image-prompts 1 / community 1），刷新 111 条 Star（skills 43 / mcp 41 / image-prompts 26 / community 1）；skills、mcp 两类当日 3 条新增配额已由 06:57 轮用满，按 v7 规则本轮不再新增，四类合计新增 2 条，远低于 12 条上限。image-prompts 新增 bayue-syj/shuixian-prompts（631 星，中文 AI 绘画提示词库「水仙的AI提示词」，6,343 条 / 15 大类 · 79 细类，每条配效果图，支持拼音首字母与媒介 / 风格 / 色调分面检索，12-03 仍有提交）；community 新增腾讯云《腾讯开源 TeamAI 把规则、Skills 和经验收进 Git》（对应 Tencent/teamai-cli，6,018 星，12-06 仍有提交，官方一手：把 Skills / Rules / Hooks / MCP 收进 Git 做团队级同步与回滚）。image-prompts 另 1 个名额未用：当轮其余 prompt 候选星数多在 100–378 且多为同质衍生库或纯工具，按「宁少写不硬凑」保留。本轮未用「官方大发布」例外。awslabs/mcp 的 Star 本轮抓取成功（9,996），已按新值更新并移除「Star 未更新」标注；涨幅最大的为 mattpocock/skills（+417）、morluto/rea（+390）、janestreet/agent_skills（+278）。
- 2026-12-06 06:57：新增 9 条（skills 3 / mcp 3 / image-prompts 1 / community 2），刷新 84 条 Star（skills 39 / mcp 32 / image-prompts 13 / community 0，community 两条 GitHub 条目星数本轮无变化）；skills 三条全部是官方来源：NVIDIA/SkillSpector（28,877 星，装 skill 前的安全扫描器，官方援引的研究子集里 3.1 万个 skill 有 26.1% 含漏洞）、google/elephant-goldfish-model（25,266 星，Google 开源的「带上下文起草 + 换脑子评审」插件）、anthropics/claude-for-legal（10,180 星，官方法务插件套件，同一份源码可装插件也可走 Managed Agents API）；mcp 为 google/mcp-security（Google 官方 SecOps / SOAR / GTI / SCC MCP server，含托管 Remote MCP，552 星）、sansan0/TrendRadar（64,099 星，中文舆情热榜 + 自带 MCP v4.2.0）、ahujasid/mcp-for-blender（37,421 星，Blender 3D 建模，原 blender-mcp）；image-prompts 只收 1 条 sjh9714/krea2-wildcards（514 条 Krea 2 Turbo 提示词逐条配成图，35 星），当轮其余候选星数在 0–35 且无可校验原文，按「宁少写不硬凑」保留 2 个名额；community 为网易号《15 个点点 Prompt》（12-03，用小红书站内数据找虚拟产品机会）与人邮教育《从提示词到 Skill：高校教师最值得装的十个教学技能包》。awslabs/mcp 本轮 Star 抓取失败，保留旧值并标注「Star 未更新（2026-12-06）」。本轮未用「官方大发布」例外，合计 9 条，未触达 12 条上限。明日优先候选（本轮按「官方优先」排序未收录）：thedotmack/claude-mem（121,870 星）、tt-a1i/archify（103,668）、ayghri/i-have-adhd（64,649）、coreyhaines31/marketingskills（64,566）、sickn33/agentic-awesome-skills（50,879）、Egonex-AI/Understand-Anything（95,547）；mcp 侧 mksglu/context-mode（34,869）、xerj-org/xerj（24,258）、Evil0ctal/Douyin_TikTok_Download_API（21,756）。

- 2026-12-05 18:38：新增 1 条（image-prompts 1），刷新 89 条 Star（skills 39 / mcp 34 / image-prompts 15 / community 1）；skills、mcp、community 三类当日各 3 条新增配额已由 06:30 轮用满，按 v7 规则本轮不再新增，四类合计新增 1 条，远低于 12 条上限。新增为 dongyubin/Awesome-AI-Images-Prompts（309 星，中文跨模型生图提示词合集，覆盖 GPT Image 2 / 2.5、Nano Banana Pro、即梦、Seedream 4.0、混元 3.0 等，按「教授白板图 / 票据风封面 / 手写学习笔记」等出图场景组织，当日有提交；README 前段夹带大量推广链接，已在条目「注意」里注明只看正文两节）。本轮未用「官方大发布」例外：当日检索到的 Skills over MCP 仍为 11-24 官方公告（已收录），Anthropic Newsroom 12-05 无 skill / MCP 一手发布。Star 刷新中涨幅较大的为 mattpocock/skills（+1,418）、morluto/rea（+1,387）、elementalsouls/Claude-BugHunter（+975）、janestreet/agent_skills（+898）。明日优先候选（本轮因配额未收录）：garrytan/gstack（142,554 星）、Leonxlnx/taste-skill（125,761）、pbakaus/impeccable（122,248）、sickn33/agentic-awesome-skills（50,853）、NVIDIA/SkillSpector（28,817，技能安全扫描）、tt-a1i/archify（103,466）；mcp 侧 mksglu/context-mode（34,850）、xerj-org/xerj（23,316）、microsoft/mcp-for-beginners（17,802）。

- 2026-12-05 06:31：新增 11 条（skills 3 / mcp 3 / image-prompts 2 / community 3），刷新 46 条 Star（skills 12 / mcp 18 / image-prompts 15 / community 1）；skills 为 google-deepmind/robotics-antigravity-plugin（Google DeepMind 官方，499 星）、xikhar/papercraft（立体纸艺风格，2,755 星）、erkamyaman/unslop-anything（37 条「去 AI 味」规则，2,757 星）；mcp 为 DayuanJiang/next-ai-draw-io（37,348 星）、t8y2/dbx（32,377 星）、activepieces/activepieces（25,874 星，约 400 个 MCP server）；image-prompts 只取 2 条：新增 fujc683/awesome-gpt-image-2-6-prompts（252 条 GPT Image 2.6 提示词，附预览图）与模板 18（瑞士风展览海报，英文原文可直用），当轮其余候选星数均低于 200 且多为同质衍生库，按「宁少写不硬凑」保留 1 个名额；community 为腾讯云《AI 圈都在装 Skill》（12-02）、研趣考研首个开源真题 Skill（12-03）、网易号 AI 编程助手权限自查清单（12-05 05:53）。本轮未用「官方大发布」例外，新增合计 11 条，未触达 12 条上限。

- 2026-12-04 18:40：新增 6 条（image-prompts 3 / community 3），刷新 73 条 Star（skills 35 / mcp 21 / image-prompts 17）；skills、mcp 两类当日新增配额已由 06:30 轮用满（各 3/3），本轮不再新增，避免突破「每类每日 ≤ 3」；prompts 新增 yawiii/ComfyUI-Prompt-Assistant（中文提示词助手，2,573 星）与模板 16（米粒微缩文字）、模板 17（360 全景 equirectangular），两条模板均附完整英文 prompt 原文与 X 原作者链接；community 新增小红书「点点」GEO 违规营销公告（12-02 官方一手，光明网全文）、腾讯云《OpenClaw 的技能化与自动化》（12-01）、「腾讯员工实践」FocusFlow 专注流 Skill（12-01）。今日合计新增 12 条（6+6），未用「官方大发布」例外。

- 2026-12-04 06:30：新增 6 条（skills 3 / mcp 3），刷新 skills 34 条、mcp 32 条 Star；skills 为 vercel-labs/skills（Vercel 官方 `npx skills` 工具链，42,199 星）、janestreet/agent_skills（Jane Street 官方，socratic-tutor 一个技能，15,229 星）、scenario-labs/skills（Scenario 官方，经其 MCP 出图 / 视频 / 3D，4,690 星）；mcp 为 exa-labs/exa-mcp-server（Exa 官方语义搜索，5,297 星）、1Panel-dev/mcp-1panel（1Panel 官方面板运维，172 星）、haris-musa/excel-mcp-server（Excel 读写含图表与透视表，4,397 星）。prompts / community 两类本轮无符合优先级的更新：prompt 候选（1lamech/ai-image-generator-prompts 163 星、fujc683/awesome-gpt-image-2-6-prompts 86 星）均无官方来源、星数过低，community 检索只命中短视频号与培训广告，小红书站内需登录无法核实一手内容，按「宁可少写」未收录。本轮未用「官方大发布」例外，剩余 6 个新增名额留给 18:30 轮。

- 2026-12-03 18:30：无新增——当日 12 条新增配额已由 06:30 轮用满（skills 3 / mcp 3 / prompts 3 / community 3；上一条日志记「新增 11」为笔误），本轮未检索到可按「官方大发布」例外放宽的新一手发布（Skills over MCP 仍源自 11-24 官方公告，已收录且当日例外名额已用过），按 v7 规则不突破上限；实际刷新 skills 33 条、mcp 31 条 Star（较 06:41 普遍为 +1⁓+687 的小幅上涨，如 anthropics/skills 203,623 → 203,851、elementalsouls/Claude-BugHunter 33,075 → 33,762、morluto/rea 487,262 → 487,879），并为 4 条前一日采集的 mcp 条目（vercel/next-devtools-mcp、tadata-org/fastapi_mcp、shanselman/sandbox-mcp、hridaya423/phonedriver）补记更新日期；prompts / community 两类漂移均 ≤19 星（community 仅 xiaohongshu-mcp +19），按无实质变化未重写，Star 仍为 06:41 采集值。明日优先候选（本轮因配额未收录）：sickn33/agentic-awesome-skills（50,766 星）、K-Dense-AI/scientific-agent-skills（59,401 星）、vercel-labs/skills（42,116 星）。

- 2026-12-03 06:30：新增 11 条（skills 3 / mcp 3 / prompts 3 / community 3，未超当日配额），刷新 71 条 Star（skills 30 / mcp 26 / prompts 14 / community 1）；skills 为 cursor/plugins（Cursor 官方插件规范 + 官方插件，2.1 万星）、trailofbits/skills（Trail of Bits 官方安全技能）、mvanhorn/last30days-skill（7.95 万星，11 月最后一周单周 +4,898）；mcp 为 firecrawl/firecrawl-mcp-server（Firecrawl 官方）、apache/gravitino 的 MCP Gateway 0.1.0（Apache 官方首个版本，统一入口 + 身份透传 + 审计日志）、zhouxiaoka/autoclip（2.09 万星，本地 AI 剪辑 + MCP server）；prompts 为 jamez-bondos/awesome-gpt4o-images、NanmiCoder/open-image-prompts 与模板 15（便利店深夜群像，英文原文可直用）；community 为腾讯云《Agent Skills 完全指南》、CSDN《Agent Skills 工程化系列（二）》与什么值得买《装十个不如装对三个》。本轮未用「官方大发布」例外。

- 2026-12-02 18:30：新增 1 条（mcp 1），刷新 7 条 Star（skills 3 / mcp 3 / prompts 1）；当日 06:30 轮已用 10 条新增配额，本轮只剩 1 个 mcp 名额，新增为 koala73/worldmonitor（91,406 星，托管 MCP server `worldmonitor.app/mcp` + REST API + 官方 SDK，按 MCP 草案 skills 扩展同时发布 Agent Skills）；skills / community 当日配额已满，prompts 检索收敛到已收录库与无原文的低质内容，按「宁少写不硬凑」保留 1 个名额未用。本轮未用「官方大发布」例外。
- 2026-12-02 06:30：新增 10 条（skills 3 / mcp 2 / prompts 2 / community 3），刷新 61 条 Star（skills 27 / mcp 23 / prompts 10 / community 1）；skills 为 elementalsouls/Claude-BugHunter（3.1 万星，85 技能安全包）、DeadInternetStudios/100x-engineer-skill（逐块形式化验证）、sybil-solutions/inference-optimisation-skill（本地推理提速爬山流程）；mcp 为 shanselman/sandbox-mcp（一次性 Windows 11 真机）与 hridaya423/phonedriver（手机操作，自述省 6.9 倍 token）；prompts 新增 Yila-AI/awesome-scientific-figure-prompts 与模板 14（科学图形摘要三栏叙事）；community 3 条为腾讯 Chatterfly 首批 6 个 Skill、腾讯云 WorkBuddy Expert/Skill/Connector 教程、腾讯云 GitHub 日榜速报。mcp 只取 2 条：当轮新库中没有更符合「官方 > 高星 > 活跃」优先级的候选；本轮未用「官方大发布」例外。
- 2026-12-01 18:30：新增 2 条（prompts 1 / community 1），刷新 62 条 Star（skills 27 / mcp 24 / prompts 10 / community 1）；当日 06:30 轮已用 10/12 新增配额，本轮仅剩 prompts 1、community 1 两个名额，skills / mcp 不再新增；新增为 LunarXuan/image-prompt-reverse（图片反推提示词 Skill，1,218 星，17 组案例带中英正向 + 负向词 TXT）与博客园《把 Skill 做成应用》（Skill 产品化的两层路径）。本轮未用「官方大发布」例外。

- 2026-12-01 06:40：新增 10 条（skills 3 / mcp 3 / prompts 2 / community 2），刷新 65 条 Star；skills 为 google/skills、google/agents-cli（Google 官方）与 nextlevelbuilder/ui-ux-pro-max-skill（15.6 万星设计智能）；mcp 为 modelcontextprotocol/registry、modelcontextprotocol/ext-apps（MCP 官方）与 headroomlabs-ai/headroom（上下文压缩，8.1 万星）；prompts 新增 youart-open-source/awesome-gpt-image-2-5-prompts 与模板 13（霓虹涂鸦画廊快照）；community 2 条为中国移动「短信通知」SkillHub 官方技能、钛动科技 × 腾讯云 WorkBuddy 技能市场。当日新增配额已用 10/12，余 2 条留给 18:30 轮；本轮未用「官方大发布」例外。

- 2026-11-30 18:45：无新增——当日 12 条新增配额已由 06:30 轮用满（skills 3 / mcp 3 / prompts 3 / community 3），本轮未出现可按「官方大发布」例外放宽的一手发布（检索到的 Skills over MCP 报道仍源自 11-24 官方公告，已收录），按 v7 规则不突破上限；仅刷新 57 条 Star（skills 25 / mcp 22 / prompts 9 / community 1），并修正 prometheus 仓库改名为 prometheus/prometheus-mcp。

- 2026-11-30 06:58：新增 12 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 51 条 Star；skills 为 anthropics/knowledge-work-plugins（Anthropic 官方）、cloudflare/security-audit-skill（Cloudflare 官方）、addyosmani/agent-skills；mcp 为 cloudflare/mcp（Cloudflare 官方，Code Mode 单入口）、vercel/next-devtools-mcp（Vercel 官方）、prometheus/prometheus-mcp-server（Prometheus 官方）；prompts 新增 HisMax/RedInk 与模板 11（虚拟模特换装）、模板 12（撕纸分层叠加）；community 3 条为掘金 Code Mode 实测（11-27）、启元机器人 × 小红书机器人 IP 大赛与 PrimeStore 技能商店（11-28）、掘金招聘 Agent 工具越权注入实验（11-20）。本轮未用「官方大发布」例外。
- 2026-11-29 18:51：新增 1 条、刷新 53 条 Star（skills 21 / mcp 21 / prompts 10 / community 1）；当日 06:30 轮已用 11 条新增配额，按「每类每日 ≤3、合计每日 ≤12、当日合计最多 13」的规则，本轮仅剩 community 1 个名额，故 skills / mcp / prompts 三类不再新增；新增 1 条为小红书小工具官方「复制口令让 AI 按 SKILL.md 开发送审」流程（11-28，附官方容器文档）。本轮未用「官方大发布」例外。
- 2026-11-29 06:35：新增 11 条（skills 3 / mcp 3 / prompts 3 / community 2），刷新 44 条 Star；skills 为 mattpocock/skills、EveryInc/compound-engineering-plugin（官方团队维护）、Graphify-Labs/graphify；mcp 为 PrefectHQ/fastmcp（Prefect 官方）、apify/apify-mcp-server（Apify 官方）、czlonkowski/n8n-mcp；prompts 新增 wuyoscar/GPT-Image2-Skill、shanliuling/dsh-image-gen 与模板 10（六格编辑部讽刺漫画）；community 2 条为腾讯云小红书笔记 Skill 工作流（11-28）与 WorkBuddy「小白解释器」教程（11-29）。本轮未用「官方大发布」例外。
- 2026-11-28 18:30：新增 11 条（skills 3 / mcp 3 / prompts 2 / community 3），刷新 36 条 Star；新增以官方来源为主（anthropics/claude-plugins-official、google-labs-code/stitch-skills、github/awesome-copilot、googleapis/mcp-toolbox、modelcontextprotocol/inspector），另补 MCP 总索引 punkpeye/awesome-mcp-servers、跨模型提示词 skill 与 1 个新中式茶饮海报模板，社区 3 条为 SkillHub 上架案例、WorkBuddy 触发机制与小红书 11-27 AIGC 治理披露。
- 2026-11-28 06:30：新增 12 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 32 条 Star；新增来源以官方团队与高星为主（obsidianmd/obsidian-skills、affaan-m/ECC、DietrichGebert/ponytail、redhat-et/ripwire、D4Vinci/Scrapling、DeusData/codebase-memory-mcp、ZeroLu/awesome-gpt-image、YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill），另加 1 条中式拆解信息图模板与 3 条国内社区实操/研究。
- 2026-11-27 18:30：本轮无新增——当日 12 条新增配额已于 06:30 用满（含 1 条「例外：官方大发布」），按 v7 规则不再突破上限；仅刷新 28 条 Star（skills 12 / mcp 10 / prompts 5 / community 1），其中 heygen 与 morluto/rea 当日均有提交。
- 2026-11-27 06:30：新增 12 条（skills 3 / mcp 4 / prompts 3 / community 2），刷新 19 条 Star；mcp 其中 1 条为「例外：官方大发布」（Anthropic 于 2026-11-24 宣布 Skills over MCP 公测、Tasks/Elicitation 正式可用），其余新增来源：unslop、pixelfx、claude-animated-shorts、modelcontextprotocol/servers、context7、serena、freestylefly/awesome-gpt-image-2、ai-boost/awesome-image-video-prompts、xiaohongshu-mcp。
- 2026-11-26 18:30：新增 12 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 9 条 Star，共 21 次写入；新增来源以官方仓库为主（hyperframes / open-code-review / chrome-devtools-mcp / github-mcp-server / python-sdk）。
- 2026-11-26：仓库初始化，导入首批精选（skills 7 / mcp 6 / prompts 7+5 / community 6）；搜集任务定为每天 06:30 与 18:30。
