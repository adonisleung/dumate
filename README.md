# dumate

每日自动整理的 AI 工具精选：Agent Skill / 插件、MCP 服务器、生图 Prompt、国内社区玩法。

每天 **06:30** 与 **18:30**（Asia/Shanghai）自动搜集一次，去重后增量追加到对应分类文件；无新增则不产生提交。

最近更新：2026-12-19 18:47（Asia/Shanghai）

## 目录

| 文件 | 内容 | 当前条目 |
| --- | --- | --- |
| [skills.md](skills.md) | Agent Skill 与插件仓库（官方 / 单点能力 / 候选） | 95 |
| [mcp.md](mcp.md) | MCP 服务器、垂直领域与调试评测工具 | 91 |
| [image-prompts.md](image-prompts.md) | 生图提示词库与可复用模板 | 43 库 + 17 模板 |
| [community.md](community.md) | 小红书、腾讯 SkillHub、国内社区工具 | 86 |

## 条目格式

名称 — Star → 说明 → 亮点 / 注意 → 链接 → 收录日期。同一项目只保留一条，Star 按采集当日更新；已收录条目只刷 Star 并追加「更新」行，不重复插入。

## 数据口径

- GitHub 项目的 Star 与最近提交时间取自 GitHub API，并标注采集日期；
- 国内平台条目为公开文章 / 聚合页的转述，均附原文链接；小红书站内需登录，不做直接抓取。

## 更新日志

- 2026-12-19 18:30：补齐今早未落地的 image-prompts 写入——新增 2 条（image-prompts 2），今日合计 11 条；skills / mcp / community 三类当日新增配额已由 06:30 轮各用满 3 条，本类无符合优先级的更新，未触达 12 条上限、未使用「官方大发布」例外。同时刷新 image-prompts 43 条 Star（GitHub 搜索 API 批量取数，45 个仓库链接全部取到，其中 23 条数值有变化），未取到值为 0 条、无「Star 未更新」标注。两条新增：glidea/banana-prompt-quicker（2,402 星，Chrome 扩展 + 323 条中文生图 prompt，在 Gemini 官网 / AI Studio / Gemini Enterprise 输入框右键即插，支持传参考图复刻风格，prompt 全量在 `prompts.json`）、jqy-yo/awesome-gpt-image-2-prompts（112 星，29,767 条带预览图的 GPT Image 2 / Nano Banana 模板，英日中三语，README 按近 60 天访问热度列 30 条完整原文）。

- 2026-12-19 06:30：新增 9 条落地（skills 3 / mcp 3 / community 3），刷新 skills 91 条、mcp 88 条 Star（GitHub 搜索 API 按 28 个仓库一批批量取数，225 个仓库取到 223 个；VoltAgent/awesome-agent-skills、Misakago/banana-live2d-studio 已不可检索，保留旧值并标注「Star 未更新（2026-12-19）」）。image-prompts 本轮新增 2 条（glidea/banana-prompt-quicker、jqy-yo/awesome-gpt-image-2-prompts）已在本地完成去重与编辑，但整文件写入未能在本轮预算内落地，故该文件与目录统计保持写入前数值，下一轮优先补齐。本轮未使用「官方大发布」例外，合计新增 9 条未触达 12 条上限。skills 三条：awslabs/agent-plugins（967 星，AWS 官方 Agent Plugins，给 Claude Code / Codex / Cursor / Copilot / Kiro 装上架构、部署、运维 AWS 的技能，注意官方已指明后继方案 Agent Toolkit for AWS）、lemomo-ai/lemo-opuscar（30,860 星，99 种影片风格各配一支全代码渲染短片，交给 Claude Code 出片，需把 effort 调到 high）、yusufkaraaslan/Skill_Seekers（15,527 星，把文档站、仓库、PDF 编译成 SKILL.md + 引用结构的技能生成器，PyPI 可装、带本地 Web UI）。mcp 三条：CoplayDev/unity-mcp（16,798 星，Unity 编辑器 MCP，管资产、场景、脚本与 PlayMode 测试，Aura 赞助维护的社区项目）、mobile-next/mobile-mcp（11,450 星，iOS / Android 模拟器与真机自动化，无障碍快照或坐标点击一套接口通吃）、mcp-use/mcp-use（11,079 星，TypeScript 的 MCP 框架，build / test / ship 一条链 + 内置 Inspector）。community 三条均为 12-18 公开材料：Poki（iPhone 开源智能体，中文语音直接操控小红书翻页点赞，AGPL-3.0，发布当天约 2.6k 星）、网易《中文创作者 10 大顶级 Skill》（WorkBuddy / 豆包可直接装的中文 skill 装机清单）、西安 WorkBuddy × HR 实战工作坊（把岗位流程按「角色 + 任务 + 目标 + 输出 + 规则」写成 Skill）。另：anthropics/rattle（6,906 星）是官方 Rattle 语言研究预览、paperclipai/paperclip（122,925 星）是 agent 管理应用，形态均非 skill 本体，未按 skills 收录。

- 2026-12-18 18:58：新增 9 条（skills 4 / mcp 3 / image-prompts 2；community 本类无写入），刷新 skills 87 条、mcp 84 条、image-prompts 47 条 Star（ungh.cc 批量取数，217 个仓库首次取到 209 个，其余逐个补取后全部取到，无「Star 未更新」残留）；已写入的三个文件刷新「更新：2026-12-18」。本轮未使用「官方大发布」例外。skills 三条：doorlessai/explainer-video（3,402 星，用 Three.js / Canvas 代码复刻 100+ 爆款 3D 与动画频道风格，不调视频模型）、scrolltide/ai-studio-skill（1,551 星，滚动叙事 / 分层视差 / 自绘路径的落地页技能，桌面与手机滚动检查点验收）、maobao-ai/banana3-25d-parallax（1,347 星，单图拆层做 60fps 2.5D 视差短片，Nano Banana 3 原生 RGBA + SSIM 校验）；另 microsoft/FreeHand（13,215 星，微软官方 agent harness，形态非 skill 本体）收录进「候选待观察」。mcp 三条：lumtekvn/lumreels（919 星，文案转竖屏视频，MCP / CLI / REST 三入口）、xsser/agx（749 星，Gemini Web Agent 桥接 Antigravity 子代理 + Tailscale HTTPS MCP）、StanislavV01/pdfctx（729 星，文档检索 MCP，索引不调 LLM、约 50ms 检索）。image-prompts 两条：soyenriquerocha/claude-banana（119 星，七件套公式 + 9 模式 + 70 技法的提示词改写技能）、模板 17（七件套公式，英文原句由 README 示例值拼成，适用 Nano Banana Pro）。community 本轮已核实 2 条 12-17 公开材料（腾讯云《2026 年 Skills 年度总结》、火山引擎 2026 火山杯 Agent 创新大赛收官），因单轮写入预算未落地，留待下一轮优先补写。另：gary23w/f-ck_data_brokers（10,544 星）是隐私退订脚本、microsooft/FreeHand 是 harness，均不作为 MCP / skill 本体收录。
- 2026-12-17 18:41：补齐今早未落地的三类写入——新增 8 条（skills 3 / image-prompts 2 / community 3），加上早上已写入的 mcp 3 条，今日合计 11 条，未触碰 12 条上限、未使用「官方大发布」例外。同时刷新 skills 49 条、image-prompts 18 条 Star（取值为 12-17 采集值；trailofbits/skills、anthropics/claude-plugins-community、VoltAgent/awesome-agent-skills 仍取不到，保留旧值并标注「Star 未更新」）。skills 三条：KnowifyLab/Understand-Anything（96,676 星，代码库 / 文档转可点可搜可追问的知识图谱，兼容 Claude Code、Devin、Codex、Cursor、Copilot、Gemini CLI）、VoltAgent/claude-code-skills（38,155 星，VoltAgent 手工挑选的 1,497+ 技能索引，自述非 AI 堆量）、alirezarezvani/claude-skills（31,357 星，410+ skills / 120+ subagent / 自定义命令的整套合集）。mcp 三条（早上已写入）：modelcontextprotocol/access（53 星，官方访问管理 IaC）、modelcontextprotocol/go-sdk（5,482 星，官方 Go SDK）、ffroliva/gflow-cli（2,338 星，Google Flow 的 MCP server + CLI，MIT、PyPI）。image-prompts 两条：wquguru/shisei（636 星，CC0 人体姿势参考库 280 姿势 × 5 机位，四语命名）、模板 16（同一人物「影棚 → 咖啡馆」两步换景，Nano Banana 3，两轮 prompt 原文来自 SeeAPI cases / @KhanWasdn）。community 三条均为 12-16 腾讯云官方文章：AI 办公智能体按生态选型、跨软件执行链路（连接器 / 桌面操作 / RPA 三路线）、长任务按探索-执行-验收分段换模型档位。另：image-prompts 本轮合并了一处历史重复（wquguru/shisei 原被并排写入两次），库统计由 41 修正为 40。

- 2026-12-17 06:38：本轮只完成 mcp.md 写入（新增 3 条 / 刷新 33 条 Star）；skills（新增 3 / 刷新 49）、image-prompts（新增 2 / 刷新 18）、community（新增 3）三类的去重与编辑已在本地完成，但整文件写入未能在本轮预算内落地，故目录统计保持写入前数值，下一轮优先补齐。mcp 三条：modelcontextprotocol/access（53 星，官方访问管理 IaC，TOML 描述身份与角色 + TypeScript 描述其余规则 + Pulumi 在合并时生效）、modelcontextprotocol/go-sdk（5,482 星，官方 Go SDK，12-14 仍有提交）、ffroliva/gflow-cli（2,338 星，Google Flow 的 MCP server + CLI，Veo 3.1 / Omni / Nano Banana，MIT、PyPI）。另：code-yeongyu/oh-my-openagent（71,544 星）形态是 TUI 型 agent 编排应用而非 skill 本体，未按 skills 收录；本轮未使用「官方大发布」例外。

- 2026-12-16 18:36：新增 12 条（skills 3 / mcp 3 / image-prompts 3 / community 3），刷新 skills 77 条、mcp 77 条、image-prompts 35 条 Star（走 ungh.cc 镜像批量取数，194 个仓库取到 189 个；VoltAgent/awesome-agent-skills、nextlevelbuilder/ui-ux-pro-max-skill、NVIDIA/SkillSpector、anthropics/claude-plugins-community、morluto/rea 未取到，保留旧值并标注「Star 未更新（2026-12-16）」）。本轮未使用「官方大发布」例外，合计 12 条为当日上限。skills 三条：microsoft/SkillOpt（20,000 星，微软官方 skill 优化器，把 epoch / 学习率 / 验证门控搬到文本空间训练技能，属 AgentOpt 系列，MIT + pip 安装）、virgiliojr94/book-to-skill（40,437 星，把书与文档编译成带 Search & Read 层的 Agent Skill，1,200+ 测试、v2.0）、OthmanAdi/planning-with-files（28,612 星，三个 Markdown 文件记下一步 / 理由 / 上次检查，/clear 后可续跑）。mcp 三条：modelcontextprotocol/ext-skills（890 星，官方 Skills 扩展规范仓，SEP-2640 已 Final、Beta 阶段）、pascalorg/editor（26,251 星，开源 3D 建筑编辑器，agent 经 MCP 读写校验保存同一场景）、modelcontextprotocol/conformance（157 星，官方 MCP 一致性测试框架，client / server 双向套件）。image-prompts 三条：EddieTYP/image-prompt-library（160 星，本地 SQLite 存图与 prompt 的检索库，AGPL）、QIUZHI27/Ecom-Prompt-Studio（1 星，中文电商视觉技能包 v3.1.1，主图 / 详情页 / SKU / 分镜）、模板 15（电商白底主图，中文原文可直用，出自 Ecom-Prompt-Studio README）。community 三条均为 12-16 腾讯云官方材料：ES 官方 MCP + 3 个运维 Skill 以连接器接入 WorkBuddy、美图设计室 Buddy 应用 100+ 设计入口（累计调用超百万）、Buddy 学院「解决方案」278 个场景标准答案。另：paperclipai/paperclip（122,078 星）与 nexu-io/open-design（112,307 星）虽星更高，但形态是 agent 工作台 / 商业设计产品而非 skill 本体，本轮未按 skills 收录。

- 2026-12-16 06:39：新增 10 条（skills 3 / mcp 3 / image-prompts 2 / community 2），刷新 skills 77 条、mcp 75 条、image-prompts 39 条 Star（GitHub 搜索 API 按 48 个仓库一批批量取数，201 个仓库取到 199 个；VoltAgent/awesome-agent-skills、Misakago/banana-live2d-studio、bayue-syj/shuixian-prompts 未取到，保留旧值）；本轮未使用「官方大发布」例外，合计 10 条未触达 12 条上限。skills 三条：microsoft/apm（4,579 星，微软官方 Agent 依赖管理器，apm.yml + 锁文件 + 组织策略管 skills/plugins/MCP）、anthropics/k12-teacher-skills（697 星，Anthropic 与 Learning Commons 共建的 K-12 教师技能 + eval rubrics）、JuliusBrussee/caveman（126,915 星，省 token 的 skill + 本地代理，附 Terminal-Bench 4 自测）。mcp 三条：awslabs/iam-policy-autopilot（508 星，AWS 官方 IAM 策略静态分析，CLI + MCP server 生成最小权限基线）、modelscope/FunASR（21,320 星，阿里 ModelScope 工业级 ASR，含 FunASR MCP server）、yikart/AiToEarn（29,359 星，一人公司内容营销智能体，抖音/小红书/快手等多平台发布 + MCP）。image-prompts 两条：museaigen/awesome-muse-prompts（263 星，Muse Image/Video 提示词库，带预览图、作者原帖与结构化 JSON）与模板 14（雪地回眸慢速肖像，Muse Video 9:16，原文直用）。community 两条：腾讯 WorkBuddy 近 50 家 AI 创作工具上线「Buddy应用」（12-15 官方口径，LibTV 调用超 700 万次）、网易号《同一任务，技能 92 个 token，MCP 服务器最高 3305 个》（12-15 实测对比）。

- 2026-12-15 18:39：新增 11 条（skills 3 / mcp 3 / image-prompts 3 / community 2），刷新 skills 68 条、mcp 56 条、image-prompts 21 条 Star（GitHub 网页抓取先跑一轮，被限流的 53 条改走 ungh.cc 镜像、仍缺的 15 条回退 GitHub API 单查，全部取到，无「Star 未更新」标注）；community 条目为平台消息，无 GitHub Star 可刷。本轮未使用「官方大发布」例外，合计 11 条未触达 12 条上限。skills 三条：hesreallyhim/awesome-claude-code（60,061 星，只收当批新入选的精选清单，老条目移到 README_ALTERNATIVES）、davila7/claude-code-templates（35,019 星，组件注册表 + CLI，agents / skills / hooks / MCP 按模板装）、AgriciDaniel/claude-seo（35,885 星，30 子技能 + 20 agent 的 SEO 审计插件，自带 4,700+ 测试）。mcp 三条：awslabs/cli-agent-orchestrator（1,964 星，AWS 官方多 CLI 编排器，supervisor 分派 Claude Code / Kiro / Codex）、microsoft/mcp-gateway（942 星，微软官方 MCP 网关，注意只收 MCP 2026-07-28 以上、不做协议降级）、mksglu/context-mode（40,763 星，把工具输出挡在上下文外，ELv2 许可、跨会话记忆属付费 Gateway）。image-prompts 三条：CoderLim/awesome-ai-image-prompts（30 星，1,729 条完整原文 prompt，14 + 19 类目）、shihaanhussain/odysseus（99 星，5,109 种风格带正负向 prompt 与镜头方案）、模板 13（多角色叙事编辑海报，GPT Image 2.5 / 2.6，9:16，@MrLarus 原文）。community 两条：腾讯 WorkBuddy 接入近 50 家 AI 创作工具、上线「Buddy 应用」（12-15 官方口径）、阿里云 Meoo × 小红书科技薯「小红书小工具」一句话生成 + 点选直发（12-15）。另：cathrynlavery/diagram-design 与已收录的 tt-a1i/archify 能力重叠且 archify Star 更高，本轮未重复收录。

- 2026-12-15 06:39：新增 11 条（skills 3 / mcp 3 / image-prompts 2 / community 3），刷新 skills 67 条、mcp 57 条、image-prompts 19 条 Star（GitHub API 未授权额度不足，Star 走 ungh.cc 镜像批量取数，取不到的保留旧值；community 条目多为文章/平台，无 GitHub Star 可刷）；四个分类文件均刷新「更新」日期与页首 Star 采集日；本轮未使用「官方大发布」例外，合计 11 条未触达 12 条上限。skills 三条：microsoft/skills（3,338 星，微软官方 Azure SDK / Foundry 175 个技能 + AGENTS.md 模板 + MCP 配置，自带 eval 流水线）、blader/humanizer（80,671 星，去 AI 味单点 skill）、Imbad0202/academic-research-skills（60,779 星，论文全链路 skill，CC BY-NC）。mcp 三条：modelcontextprotocol/mcpb（2,198 星，官方 .mcpb 桌面扩展一键安装格式，注意最近提交停在 2026-05）、Flux159/mcp-server-kubernetes（1,621 星，kubectl 封装给 agent）、microsoft/mcp-interviewer（158 星，接入前给 MCP server 做体检）。image-prompts 两条：f/prompts.chat（180,013 星，原 Awesome ChatGPT Prompts 平台化）、模板 12（@ZaraIrahh 的 2000 年代镜像自拍结构化 JSON，适用 Nano Banana / Pro）。community 三条：腾讯 CodeBuddy 更名 WorkBuddy Code（5.0 于 12-15 上线）、腾讯云《把每天重复的活写成一个"技能"》（12-14 21:00）、抖音「每周热门 SKILLS 排行（12-14）」。

- 2026-12-14 18:30：新增 8 条（skills 3 / mcp 3 / community 3；image-prompts 本轮无符合优先级的更新），刷新 skills 4 条、mcp 1 条 Star（本轮不重刷全量——06:30 已全量刷新过，同日二次刷新无意义，只更新本轮实测到的数值）；image-prompts.md 未写入。skills：nexu-io/opengame（6,875 星，把做游戏打包成 agent skill，Unity/Unreal 双链路 + 100+ 可 remix 小游戏，可发 TapTap/微信/抖音/itch.io）、clipy-recorder/clipy（3,342 星，录屏即生成 transcript + 关键时刻截图喂给 coding agent，同时挂 claude-code-plugin 与 mcp-server）、Misakago/banana-live2d-studio（3,179 星，Live2D 虚拟形象工作室，进候选待观察）。mcp：wrong-nebula/sculta（24,977 星，1.2 MB 纯 Rust B-rep 建模引擎 + MCP server，headless Blender 替代）、EL4CTEO/fast-anything（7,523 星，把「这条命令慢」做成 profile + 省时账单的 MCP server/CLI）、sol1560/Captae（2,440 星，本地媒体库 + MCP server）。community：腾讯云《规程要写进结构，不是提示词》（12-13）、腾讯云《JFlow Studio v1.1.0 + MCP 接入》、新浪《WorkBuddy 把一场比赛办成二十个作品》（12-14）。本轮未使用「官方大发布」例外。

- 2026-12-14 06:30：新增 11 条（skills 3 / mcp 3 / image-prompts 2 / community 3），刷新 skills 66 条、mcp 64 条、image-prompts 19 条 Star，四个文件均刷新「更新」日期；未用「官方大发布」例外，合计 11 条未触达 12 条上限。skills 三条：sickn33/agentic-awesome-skills（51,431 星，3,778+ 个 SKILL.md 的本地可检索目录 + 装配预览，12-13 仍在同步）、wshobson/agents（43,553 星，一份仓库打包 Claude Code / Codex CLI / Cursor / OpenCode 的插件 / subagent / skill / 命令，12-12 仍有提交）、alchaincyf/nuwa-skill（40,379 星，中文「蒸馏一个人」skill，把心智模型 / 决策启发式 / 表达 DNA 拆成可复用技能）。mcp 三条：ruvnet/ruflo（84,261 星，多智能体编排 harness，带 mcp / mcp-server 主题，12-13 有提交）、1Panel-dev/MaxKB（23,303 星，国产企业级智能体平台，工作流引擎直接支持 MCP 工具调用）、microsoft/mcp-for-beginners（17,859 星，微软官方 MCP 入门课程，六语言最小实现 + 安全章节）。image-prompts 两条：EvoLinkAI/Awesome-Nano-Banana-3-usecases-library（298 星，Nano Banana 3 用例库，每条带独立详情页与原文 prompt）、模板 11（坐标 + 日期生成历史现场，原文 `Create a realistic photograph at 48.8584° N, 2.2945° E, May 6, 1889, 14:00 hours.`，适用 gemini-nano-banana-3）。community 三条均为 12-13 公开材料：腾讯云 WorkBuddy「扁平绘本微缩城市视频」技能（先搜实景再生成 + 帧锁定运镜）、腾讯云 WorkBuddy「网文签约变现顾问·稿叔」专家（专家型 skill 只做决策不做生成）、"Skill 指北"323 个开源 Agent Skills 精选库（2026-12-13 快照，11 类 / 173 个带演示）。VoltAgent/awesome-agent-skills 本轮 Star 抓取失败，保留旧值并标注「Star 未更新（2026-12-14）」。

- 2026-12-13 06:30：新增 9 条（skills 3 / mcp 3 / community 3；image-prompts 本轮无合格新增），skills / mcp / community 三个文件共刷新 129 条 Star（skills 65 / mcp 63 / community 1）；image-prompts.md 本轮未写入（单文件 6.7 万字符超出单次写入预算），其 Star 仍为 12-12 采集值。skills 三条：anthropics/commerce-agents（3,589 星）、career-ops-hq/career-ops（88,104 星）、emilkowalski/skills（64,963 星）。mcp 三条：microsoft/DebugMCP（596 星）、Panniantong/Agent-Reach（119,858 星）、microsoft/azure-devops-mcp（2,114 星）。community 三条：NVIDIA DOCA 技能包上线 SkillHub、微信小游戏开发者助手 Skill、奇安信 OpenClaw 恶意 Skill 专题。

- 2026-12-12 18:30：新增 9 条（skills 3 / mcp 3 / community 3），刷新 Star 123 条；image-prompts.md 本轮未写入。skills：thedotmack/claude-mem、ayghri/i-have-adhd、K-Dense-AI/scientific-agent-skills；mcp：BeehiveInnovations/pal-mcp-server、qybaihe/bla、DIYgod/pinky；community：腾讯云《12 月 WorkBuddy 最值得落地的 10 个 Skills》、腾讯云《每天对账运行时权限》、CSDN《Agent Skills 的「npm 时刻》」。
- 2026-12-12 06:30：新增 12 条（skills 3 / mcp 3 / image-prompts 3 / community 3），刷新 145 条 Star。skills：openai/plugins、awslabs/aidlc-workflows、google-labs-code/design.md；mcp：openai/mcp-extensions、openai/tunnel-client、google/three-live；image-prompts 三条模板取自 ZeroLu/awesome-gpt-image；community：苏宁易购 × 腾讯云 WorkBuddy、扫描全能王 AI Agent、科大讯飞 × 星盾智能。
- 2026-12-11 06:39：新增 12 条（skills 3 / mcp 3 / image-prompts 3 / community 3），刷新 139 条 Star。skills 三条全为官方：Tencent/BrowserSkill、forcedotcom/sf-skills、craftsharingprotocol/craftsharingprotocol；mcp：openai/mcpfs、Tencent/WeKnora、Evil0ctal/Douyin_TikTok_Download_API；community：妙手 ERP MCP 上线、微博 #WorkBuddy被曝删光一天工作#、网易《AI 越用越难换？》。

- 2026-12-10 19:00：新增 1 条（community 1），刷新 104 条 Star；新增为腾讯云《微软开源神器 Skill Recorder》（对应 microsoft/skill-recorder，6,008 星，MIT）。

- 2026-12-10 06:58：新增 11 条（skills 3 / mcp 3 / image-prompts 3 / community 2），刷新 Star 133 条。skills：pbakaus/impeccable、tt-a1i/archify、coreyhaines31/marketingskills；mcp：modelcontextprotocol/typescript-sdk、budtmo/docker-android、casdoor/casdoor；image-prompts：BeatAPI/awesome-nano-banana-3-prompts 与模板 23、24；community：掘金《用好 Antigravity》与腾讯云《GitHub 日榜趋势速报 | 2026-12-09》。

- 2026-12-09 18:52：新增 9 条（skills 3 / mcp 2 / image-prompts 2 / community 2），刷新 110 条 Star。skills：xikhar/pixelcore、mocasus/unprompted、sidharthrajaram/walle；mcp：EL4CTEO/rust-blender-mcp、meka-im/google-trends-for-agent；image-prompts：模板 21、22；community：AWS Shared Kiro Crew、CSDN《Cursor Agent Skills 实战》。

- 2026-12-08 18:55：新增 2 条（image-prompts 1 / community 1），刷新 104 条 Star；新增模板 20 与网易号《6个AI机器人组队，第4天全成了失忆实习生》。

- 2026-12-08 06:55：新增 10 条（skills 3 / mcp 3 / image-prompts 2 / community 2），刷新 97 条 Star。skills：anthropics/claude-plugins-community、garrytan/gstack、Leonxlnx/taste-skill；mcp：microsoft/mcp、modelcontextprotocol/modelcontextprotocol、xerj-org/xerj；image-prompts：atuizz/posewear、YouMind-OpenLab/awesome-gemini-3-prompts；community：腾讯云《告别个人提示词复制粘贴》、抖音「每日 GitHub 热门 Skill · 12-07」。

- 2026-12-07 18:30：新增 1 条（image-prompts 1），刷新 95 条 Star；新增 rockbenben/img-prompt（IMGPrompt，378 星）。

- 2026-12-06 19:02：新增 2 条（image-prompts 1 / community 1），刷新 111 条 Star；新增 bayue-syj/shuixian-prompts 与腾讯云《腾讯开源 TeamAI 把规则、Skills 和经验收进 Git》。
- 2026-12-06 06:57：新增 9 条（skills 3 / mcp 3 / image-prompts 1 / community 2），刷新 84 条 Star。skills：NVIDIA/SkillSpector、google/elephant-goldfish-model、anthropics/claude-for-legal；mcp：google/mcp-security、sansan0/TrendRadar、ahujasid/mcp-for-blender；image-prompts：sjh9714/krea2-wildcards；community：网易号《15 个点点 Prompt》、人邮教育《从提示词到 Skill》。

- 2026-12-05 18:38：新增 1 条（image-prompts 1），刷新 89 条 Star；新增 dongyubin/Awesome-AI-Images-Prompts（309 星）。

- 2026-12-05 06:31：新增 11 条（skills 3 / mcp 3 / image-prompts 2 / community 3），刷新 46 条 Star。skills：google-deepmind/robotics-antigravity-plugin、xikhar/papercraft、erkamyaman/unslop-anything；mcp：DayuanJiang/next-ai-draw-io、t8y2/dbx、activepieces/activepieces；image-prompts：fujc683/awesome-gpt-image-2-6-prompts 与模板 18；community：腾讯云《AI 圈都在装 Skill》、研趣考研真题 Skill、网易号 AI 编程助手权限自查清单。

- 2026-12-04 18:40：新增 6 条（image-prompts 3 / community 3），刷新 73 条 Star；prompts 新增 yawiii/ComfyUI-Prompt-Assistant 与模板 16、17；community：小红书「点点」GEO 违规营销公告、腾讯云《OpenClaw 的技能化与自动化》、《专注流 Skill。

- 2026-12-04 06:30：新增 6 条（skills 3 / mcp 3），刷新 skills 34 条、mcp 32 条 Star。skills：vercel-labs/skills、janestreet/agent_skills、scenario-labs/skills；mcp：exa-labs/exa-mcp-server、1Panel-dev/mcp-1panel、haris-musa/excel-mcp-server。

- 2026-12-03 18:30：无新增——当日 12 条新增配额已由 06:30 轮用满，按 v7 规则不突破上限；实际刷新 skills 33 条、mcp 31 条 Star。

- 2026-12-03 06:30：新增 11 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 71 条 Star。skills：cursor/plugins、trailofbits/skills、mvanhorn/last30days-skill；mcp：firecrawl/firecrawl-mcp-server、apache/gravitino、zhouxiaoka/autoclip；prompts：jamez-bondos/awesome-gpt4o-images、NanmiCoder/open-image-prompts 与模板 15；community：腾讯云《Agent Skills 完全指南》、CSDN《Agent Skills 工程化系列（二）》、什么值得买《装十个不如装对三个》。

- 2026-12-02 18:30：新增 1 条（mcp 1），刷新 7 条 Star；新增 koala73/worldmonitor（91,406 星）。
- 2026-12-02 06:30：新增 10 条（skills 3 / mcp 2 / prompts 2 / community 3），刷新 61 条 Star。skills：elementalsouls/Claude-BugHunter、DeadInternetStudios/100x-engineer-skill、sybil-solutions/inference-optimisation-skill；mcp：shanselman/sandbox-mcp、hridaya423/phonedriver；prompts：Yila-AI/awesome-scientific-figure-prompts 与模板 14；community：腾讯 Chatterfly 首批 6 个 Skill、腾讯云 WorkBuddy Expert/Skill/Connector 教程、腾讯云 GitHub 日榜速报。
- 2026-12-01 18:30：新增 2 条（prompts 1 / community 1），刷新 62 条 Star；新增 LunarXuan/image-prompt-reverse 与博客园《把 Skill 做成应用》。

- 2026-12-01 06:40：新增 10 条（skills 3 / mcp 3 / prompts 2 / community 2），刷新 65 条 Star。skills：google/skills、google/agents-cli、nextlevelbuilder/ui-ux-pro-max-skill；mcp：modelcontextprotocol/registry、modelcontextprotocol/ext-apps、headroomlabs-ai/headroom；prompts：youart-open-source/awesome-gpt-image-2-5-prompts 与模板 13；community：中国移动「短信通知」SkillHub 官方技能、钛动科技 × 腾讯云 WorkBuddy 技能市场。

- 2026-11-30 18:45：无新增——当日 12 条新增配额已由 06:30 轮用满，仅刷新 57 条 Star，并修正 prometheus 仓库改名为 prometheus/prometheus-mcp。

- 2026-11-30 06:58：新增 12 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 51 条 Star。skills：anthropics/knowledge-work-plugins、cloudflare/security-audit-skill、addyosmani/skills；mcp：cloudflare/mcp、vercel/next-devtools-mcp、prometheus/prometheus-mcp-server；prompts：HisMax/RedInk 与模板 11、12；community：掘金 Code Mode 实测、启元机器人 × 小红书机器人 IP 大赛、掘金招聘 Agent 工具越权注入实验。
- 2026-11-29 18:51：新增 1 条、刷新 53 条 Star；新增 1 条为小红书小工具官方「复制口令让 AI 按 SKILL.md 开发送审」流程。
- 2026-11-29 06:35：新增 11 条（skills 3 / mcp 3 / prompts 3 / community 2），刷新 44 条 Star。skills：mattpocock/skills、EveryInc/compound-engineering-plugin、Graphify-Labs/graphify；mcp：PrefectHQ/fastmcp、apify/apify-mcp-server、czlonkowski/n8n-mcp；prompts：wuyoscar/GPT-Image2-Skill、shanliuling/dsh-image-gen 与模板 10；community：腾讯云小红书笔记 Skill 工作流、WorkBuddy「小白解释器」教程。
- 2026-11-28 18:30：新增 11 条（skills 3 / mcp 3 / prompts 2 / community 3），刷新 36 条 Star；新增以官方来源为主（anthropics/claude-plugins-official、google-labs-code/stitch-skills、github/awesome-copilot、googleapis/mcp-toolbox、modelcontextprotocol/inspector），另补 MCP 总索引 punkpeye/awesome-mcp-servers、跨模型提示词 skill 与 1 个新中式茶饮海报模板。
- 2026-11-28 06:30：新增 12 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 32 条 Star；新增来源以官方团队与高星为主（obsidianmd/obsidian-skills、affaan-m/ECC、DietrichGebert/ponytail、redhat-et/ripwire、D4Vinci/Scrapling、DeusData/codebase-memory-mcp、ZeroLu/awesome-gpt-image、YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill）。
- 2026-11-27 18:30：本轮无新增——当日 12 条新增配额已于 06:30 用满（含 1 条「例外：官方大发布」），仅刷新 28 条 Star。
- 2026-11-27 06:30：新增 12 条（skills 3 / mcp 4 / prompts 3 / community 2），刷新 19 条 Star；mcp 其中 1 条为「例外：官方大发布」（Anthropic Skills over MCP 公测、Tasks/Elicitation 正式可用）。
- 2026-11-26 18:30：新增 12 条（skills 3 / mcp 3 / prompts 3 / community 3），刷新 9 条 Star，共 21 次写入；新增来源以官方仓库为主。
