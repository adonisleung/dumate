# Skill / 插件（Agent Skills）

> 面向 Claude Code、Codex、Cursor 等编码 agent 的 Skill 与插件仓库。
> 维护：每天 06:30 / 18:30 增量追加，已收录条目不再重复写入。
> Star 为采集当日数值（2026-12-10），仅作参考。

## 官方与高星

### anthropics/skills — 206,553 ★
Anthropic 官方 Agent Skills 仓库，生产级文档技能（docx / pdf / pptx / xlsx）开源，附 skill 规范与模板。

- 亮点：可直接当作 skill 写法参考；官方维护，兼容性最好。
- 链接：https://github.com/anthropics/skills
- 收录：2026-11-26
- 更新：2026-12-10

### obra/superpowers — 335,739 ★
agentic 技能框架与软件开发方法论。

- 亮点：`/brainstorm` → `/write-plan` → `/execute-plan` 三段式，强制先问清需求再动手。
- 链接：https://github.com/obra/superpowers
- 收录：2026-11-26
- 更新：2026-12-10

### VoltAgent/awesome-agent-skills — 37,969 ★
1000+ 精选技能目录，人工筛选并标注兼容 Claude Code / Codex / Cursor / Gemini CLI 等。

- 亮点：找技能比翻 GitHub topics 快，适合当索引用。
- 链接：https://github.com/VoltAgent/awesome-agent-skills
- 收录：2026-11-26
- 更新：2026-12-10

### heygen-com/hyperframes — 98,163 ★
HeyGen 官方开源的 AI 视频编辑器：改自己的素材，或用 Claude Code / Codex 从零重做一条视频。

- 亮点：写 HTML 再渲成 MP4，动效走 GSAP，成片可版本化；Apache-2.0，另有免费 Studio 桌面版。
- 链接：https://github.com/heygen-com/hyperframes
- 收录：2026-11-26
- 更新：2026-12-10

### alibaba/open-code-review — 59,149 ★
阿里开源的代码审查工具：确定性流水线 + LLM Agent 混合架构，精确到行级评论。

- 亮点：内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI / Anthropic 接口，可挂 Claude Code、Codex、Cursor。
- 链接：https://github.com/alibaba/open-code-review
- 收录：2026-11-26
- 更新：2026-12-10

### obsidianmd/obsidian-skills — 57,778 ★
Obsidian 官方开源的 Agent Skills 集合：让 agent 读写 Obsidian 库，以及 Markdown、Bases、JSON Canvas 这些开放格式。

- 亮点：严格按 Agent Skills 规范写，Claude / ChatGPT / Codex / Cursor / Copilot / OpenCode 都能装；Obsidian 本身已是 Claude、ChatGPT、Cursor、Kiro 的官方插件；Claude Code 里 `claude plugin marketplace add obsidianmd/obsidian-skills` 两行装完，之后 `claude plugin update` 跟着官方升级。
- 链接：https://github.com/obsidianmd/obsidian-skills
- 收录：2026-11-28
- 更新：2026-12-10

### affaan-m/ECC — 320,526 ★
agent harness 性能优化系统：skills、instincts、memory、安全约束与研究优先的开发流程，一套装到 Claude Code / Codex / OpenCode / Cursor。

- 亮点：年初建仓、11 月已 31 万星，是 skills 类里星数最高的一档；以 `ecc@ecc` 插件形态安装，MIT 永久开源，Pro 是面向私有仓库的托管 GitHub App（19 美元/席位/月起）；11-23 仍有提交。
- 注意：README 反复强调只从官方渠道（GitHub 仓库、npm 包 ecc-universal / ecc-agentshield、GitHub App、ecc.tools）安装，第三方镜像可能被投毒；模块多，先按 guided setup 跑一遍再决定留哪些。
- 链接：https://github.com/affaan-m/ECC
- 收录：2026-11-28
- 更新：2026-12-10

### anthropics/claude-plugins-official — 49,554 ★
Anthropic 官方的 Claude 插件市场与自维护插件仓库，第三方插件的提交入口已统一到 claude.ai/directory/manage。

- 亮点：官方一手渠道，`/plugin install {plugin-name}@claude-plugins-official` 直接装；仓库分 `/plugins`（Anthropic 团队自研）与 `/external_plugins`（早期收录的第三方，以及 Discord、iMessage、Telegram 等通道插件）；`/plugins/example-plugin` 是官方给的插件写法参考实现，每个插件目录在 PR 时都会过检查。
- 注意：官方明确声明不审核插件内含的 MCP server 与文件行为，装前仍要看插件主页；`marketplace.json` 正在收缩为只列 Anthropic 自家插件，第三方走网页目录。
- 链接：https://github.com/anthropics/claude-plugins-official
- 收录：2026-11-28
- 更新：2026-12-10

### google-labs-code/stitch-skills — 17,652 ★
Google Stitch 的 Agent Skills 与插件集，按 Agent Skills 开放标准组织，把「设计稿 → 可运行前端」这一段落进编码 agent。

- 亮点：拆成 stitch-design / stitch-build / stitch-utilities 三个插件，按需要装；Codex、Antigravity、Gemini CLI、Claude Code、Cursor、OpenCode 均支持，Codex 可用 `codex plugin marketplace add ... --sparse` 只拉插件目录，clone 快；11-28 仍在提交。
- 注意：依赖 Stitch 服务与 Google 账号；OpenCode 走手动安装，不是 marketplace 一条命令。
- 链接：https://github.com/google-labs-code/stitch-skills
- 收录：2026-11-28
- 更新：2026-12-10

### github/awesome-copilot — 41,992 ★
GitHub 官方组织维护的 Copilot 定制合集：agents、instructions、skills、hooks、workflows、plugins，内容由社区贡献。

- 亮点：官网 awesome-copilot.github.com 支持全文检索与筛选，另有机器可读的 `llms.txt`，agent 可直接取清单；skills 以自包含文件夹交付（说明 + 随附资源），与 Agent Skills 结构一致，能当跨生态的写法参照；11-27 仍有提交。
- 注意：社区投稿，条目质量参差，选中的 skill 仍要读一遍再装。
- 链接：https://github/awesome-copilot
- 收录：2026-11-28
- 更新：2026-12-10

### mattpocock/skills — 344,004 ★
Matt Pocock 公开的日常工程技能集，口号是「做真工程，不是 vibe coding」：不接管你的流程，每个 skill 都小而可改、可组合，任何模型都能用。

- 亮点：刻意区别于 GSD / BMAD / Spec-Kit 那种「包住整个流程」的做法，技能本身就是可改的文件，改坏了容易定位；Claude Code 走 `claude plugin install mattpocock-skills@claude-plugins-official` 自动更新，Codex / Copilot / Gemini CLI 各有安装入口，skills.sh 上有独立页面。
- 注意：插件与 skills.sh 两条路只能选一条，都装会让每个技能出现两份；作者写明「拿去改成自己的」才算用对。
- 链接：https://github.com/mattpocock/skills
- 收录：2026-11-29
- 更新：2026-12-10

### EveryInc/compound-engineering-plugin — 26,395 ★
Every 官方维护的 Compound Engineering 插件：38 个技能围成「头脑风暴 → 计划 → 构建 → 评审 → 把学到的东西写下来」的闭环，让每次改动的经验能被下一次读到。

- 亮点：官方团队（Kieran Klaassen、Trevin Chow）维护，覆盖 14 个 agent 宿主（Claude Code / Cursor / Codex / Grok Bot 等），Claude Code 两条 marketplace 命令装完；`ce-explain` 先问清既有行为与原因、`ce-pov` 给方案倾向，「oracle this」拉独立模型意见。
- 注意：升级前要先刷新 marketplace，只跑 `/plugin update` 会停在旧版本。
- 链接：https://github.com/EveryInc/compound-engineering-plugin
- 收录：2026-11-29
- 更新：2026-12-10

### anthropics/knowledge-work-plugins — 37,829 ★
Anthropic 官方开源的 Knowledge Work 插件集：11 个按岗位打包的插件，面向 Claude Cowork，同时兼容 Claude Code。

- 亮点：一个插件 = 一套岗位打法（productivity / sales / legal / finance 等），把 skills、连接器、斜杠命令与子 agent 打成一包，接 Slack、Notion、Asana、Linear、Jira、Microsoft 365；官方定位是「先告诉 Claude 你们团队怎么干活」，改的是插件里的流程与术语，而不是每次重写提示词；11-26 仍有提交。
- 注意：为 Cowork 场景设计，Claude Code 里能用但不是主形态；插件含连接器、预授权工具，整包安装前先按岗位挑。

- 链接：https://github.com/anthropics/knowledge-work-plugins
- 收录：2026-11-30
- 更新：2026-12-10

### cloudflare/security-audit-skill — 83,914 ★
Cloudflare 官方开源的安全审计 skill：把编码 agent 变成安全审计员，六阶段跑完侦察 → 覆盖式排查 → 候选验证 → 结构化输出 → 独立复核 → 中立报告。

- 亮点：就是 Cloudflare 内部漏洞挖掘 harness 的起点版本（官方博客 Build your own vulnerability harness 有完整说明）；每个候选漏洞都交给全新的 verifier 去「证伪」，findings 按 report-schema.json 落成 confirmed / needs_validation / rejected，比让模型整体扫一遍的误报率低得多。
- 注意：末次提交 2026-09-14，不算近 30 天活跃，价值在官方一手实现与可复现流程；只对有权测试的目标用。

- 链接：https://github.com/cloudflare/security-audit-skill
- 收录：2026-11-30
- 更新：2026-12-10

### addyosmani/agent-skills — 123,881 ★
Addy Osmani 公开的工程技能集：25 个技能 + 9 个斜杠命令，把「定义 → 计划 → 构建 → 验证 → 评审 → 发布」做成一条可执行流水线。

- 亮点：`/spec` `/plan` `/build` `/test` `/review` `/ship` 首尾相接，技能也会按任务自动触发（设计 API 时触发 API design 这类）；11-24 仍在提交，是工程流程类里星数最高的一档。
- 注意：作者个人维护（非官方组织），偏向「按阶段推进」的重流程，小改动会显得繁琐；单技能 npx 安装会漏掉 references/ 目录，建议整仓 clone 或走插件市场。

- 链接：https://github.com/addyosmani/agent-skills
- 收录：2026-11-30
- 更新：2026-12-10

### google/skills — 25,875 ★
Google 官方 Agent Skills 仓库，把 Google Cloud 及 Google 各产品线的操作整理成可安装技能，`npx skills add google/skills` 一条命令装进 Claude Code / Codex / Cursor。

- 亮点：13 个分类覆盖上手 Google Cloud、AI/ML、基础设施、数据库与分析、开发工具、应用开发、安全与身份、广告、Well-Architected 等；官方维护并提供 `npx skills update` 升级与清理过期技能。
- 注意：技能几乎都围绕 GCP 服务，非 Google Cloud 用户价值有限。
- 链接：https://github.com/google/skills
- 收录：2026-12-01
- 更新：2026-12-10

### google/agents-cli — 6,548 ★
Google 官方 agents-cli：一套 CLI + 7 个 Agent Skills，把任意编码 agent 变成「在 Gemini 平台上建、评测、部署 agent」的专家。

- 亮点：技能分为工作流、ADK Python API、脚手架（create / enhance / upgrade）、评测方法论（指标、数据集、LLM-as-judge、自适应 rubric）、部署（Agent Runtime / Cloud Run / GKE、CI/CD、密钥）、发布与可观测性；PyPI 包 google-agents-cli，官方兼容 Antigravity CLI / Claude Code / Codex。
- 注意：定位是 Google Cloud 上的 agent 工程，本地玩具项目用不上。
- 链接：https://github.com/google/agents-cli
- 收录：2026-12-01
- 更新：2026-12-10

### nextlevelbuilder/ui-ux-pro-max-skill — 161,957 ★
给编码 agent 装「设计智能」的 skill，v2.0 用 194 条行业推理规则现场生成整套设计系统，而不是给一堆泛泛的设计原则。

- 亮点：80 种可检索 UI 风格（51 种启用）、194 个行业配色、74 组字体搭配、34 种落地页结构；内置 BM25 检索按产品类型匹配风格，输出含风格优先级、配色情绪与字体组合的完整系统；扩展技能覆盖品牌 VI、Logo、Banner、演示文稿与图标。
- 注意：非官方团队维护，星数高但版本迭代快，规则集会随 release 变动，升级前先看 release notes。
- 链接：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 收录：2026-12-01
- 更新：2026-12-10

### elementalsouls/Claude-BugHunter — 37,185 ★
一套面向漏洞挖掘与外网红队工作的 Claude Code 技能包，仓库自述收录 85 个技能，覆盖侦察、攻击链构建、证据管理与报告交付。

- 亮点：把「找洞 → 串联攻击链 → 存证 → 出报告」做成一条可复用的流水线，而不是单点提示词；2026-05-05 建库、12-01 仍有提交，24 小时涨星约 1,500（腾讯云 GitHub 日榜 12-01 记 30,114 星）。
- 注意：仅限授权范围内的安全测试；技能包会调用命令行工具，装前先读 SKILL.md 与脚本。
- 链接：https://github.com/elementalsouls/Claude-BugHunter
- 收录：2026-12-02
- 更新：2026-12-10

### cursor/plugins — 22,924 ★
Cursor 官方的插件规范与官方插件仓库：一个插件可以同时带 skills、斜杠命令、subagent 配置与 MCP 声明，Cursor 自家的一等实现也在这里。

- 亮点：插件规范公开，第三方按同一份 manifest 就能写跨宿主插件，不必为每个 IDE 各写一套；官方插件跟着 Cursor 版本走，兼容性由官方兜底；12-02 仍在提交，当日登上 GitHub 日榜（24 小时 +232 星）。
- 注意：规范与 IDE 版本绑定较紧，动笔前先核对仓库里的 spec 版本号；官方插件不等于审计过的插件，带脚本的仍要看一遍。
- 链接：https://github.com/cursor/plugins
- 收录：2026-12-03
- 更新：2026-12-10

### trailofbits/skills — 8,748 ★
Trail of Bits 官方的安全技能集：把审计工作流拆成可加载的 skills，覆盖漏洞识别、代码审计、逆向与密码学实现检查。

- 亮点：安全公司自家审计流程的直接沉淀，不是社区拼凑出来的清单；按 Agent Skills 标准组织，Claude Code / Codex 等宿主都能装；12-02 仍有提交。
- 注意：面向专业审计场景，技能会调用外部工具与脚本，装前先读 SKILL.md 与 scripts/，并确认被测目标的授权范围。
- 链接：https://github.com/trailofbits/skills
- 收录：2026-12-03
- 更新：2026-12-10

### vercel-labs/skills — 43,058 ★
Vercel 官方的开放 Agent Skills 工具链（`npx skills`）：一条命令把技能装进 Claude Code / Codex / Cursor 等宿主，也能把自己写的技能发布出去。

- 亮点：官方维护、MIT；`npx skills add` 与 `update` 覆盖安装和升级，同一份技能目录跨宿主通用，团队不用为每个 IDE 各维护一套；12-03 仍有提交。
- 链接：https://github.com/vercel-labs/skills
- 收录：2026-12-04
- 更新：2026-12-10

### janestreet/agent_skills — 18,160 ★
Jane Street 官方开源的 agent 技能仓库，首发一个 `socratic-tutor`：先做诊断，再给 0–5 级技能图谱，一次只问一个问题，配间隔复习。

- 亮点：量化机构官方出手，把「怎么教」写成可加载的技能而不是一段提示词；11-03 建库、11-30 仍有提交，MIT。
- 链接：https://github.com/janestreet/agent_skills
- 收录：2026-12-04
- 更新：2026-12-10

### google-deepmind/robotics-antigravity-plugin — 549 ★
Google DeepMind 官方机器人插件：agent 写控制器，先在 MuJoCo 仿真里跑通，再把同一份代码放到真实机械臂上执行。

- 亮点：官方一手仓库；没有硬件也能只在仿真里做闭环控制与硬件 bring-up，README 自带可套用的示例 prompt（饼干分拣、双臂咖啡店场景）。
- 注意：面向 Antigravity / Agent Skills 运行时，需要 MuJoCo 与机械臂 SDK；近期活跃度一般（最近提交 2026-11-25）。
- 链接：https://github.com/google-deepmind/robotics-antigravity-plugin
- 收录：2026-12-05
- 更新：2026-12-10

### NVIDIA/SkillSpector — 29,355 ★
NVIDIA 官方的 agent skill 安全扫描器：安装前查 SKILL.md 与资源包里的漏洞、恶意模式与供应链风险。

- 亮点：官方援引的研究子集里 3.1 万个 skill 有 26.1% 含漏洞、5.2% 疑似恶意；扫描结果是 NVIDIA Verified Skills 上架前的签名闸门，Apache-2.0，可本地跑也可接进 agent 会话。
- 链接：https://github.com/NVIDIA/SkillSpector
- 收录：2026-12-06
- 更新：2026-12-10

### google/elephant-goldfish-model — 26,502 ★
Google 开源的设计 / 评审插件：Elephant 带上下文起草规格，Goldfish 在无上下文状态下挑盲点。

- 亮点：把「先写规格、再换一双眼睛审」固化成 draft → review → 人拍板的循环；支持 Antigravity CLI、Claude Code（`/plugin`）、Codex 桌面端，专治自审自过。
- 链接：https://github.com/google/elephant-goldfish-model
- 收录：2026-12-06
- 更新：2026-12-10

### anthropics/claude-for-legal — 10,217 ★
Anthropic 官方法务插件套件：法务、隐私、产品、劳动、诉讼、监管、IP 与法学院场景的 agent、skill 与数据连接器。

- 亮点：同一份源码既能装成 Cowork / Claude Code 插件，也能经 Managed Agents API 部署；每条引用带出处，输出默认标「草案需律师复核」。
- 链接：https://github.com/anthropics/claude-for-legal
- 收录：2026-12-06
- 更新：2026-12-10

### vercel-labs/agent-skills — 35,761 ★
Vercel 官方的 Agent Skills 合集：把 Vercel 平台与前端工程经验做成可安装的技能。
- 亮点：已含 `vercel-optimize`（先拉 Vercel 指标、再只查指标指向的路由，输出按成本 / 性能排序的报告）、`react-best-practices`（Vercel 工程团队的 React / Next.js 40+ 条规则，8 个类别按影响排序）、`web-design-guidelines`（100+ 条前端 UI 审查规则）；遵循 agentskills.io 规范，`npx skills` 可装进 Claude Code / Cursor / Codex。
- 链接：https://github.com/vercel-labs/agent-skills
- 收录：2026-12-07
- 更新：2026-12-10

### TencentCloud/TencentDB-Agent-Memory — 31,437 ★
腾讯云官方的团队级 Agent 记忆中枢：把对话、文档、代码沉淀成可流通的资产，其中 Skill 会从对话与工具调用里被提炼成带版本、触发边界与验证规则的可复用单元。
- 亮点：符号化短期记忆（把冗长工具日志压成 Mermaid 符号，省 token 同时提升任务成功率）+ 分层长期记忆；npm 包 `@tencentdb-agent-memory/memory-tencentdb`，MIT，适配 OpenClaw 与 Hermes Gateway。
- 链接：https://github.com/TencentCloud/TencentDB-Agent-Memory
- 收录：2026-12-07
- 更新：2026-12-10

### NVIDIA/skills — 4,415 ★
NVIDIA 官方的 Agent Skills 与插件目录：把 NVIDIA 产品栈的使用知识做成技能（Physical AI / 机器人、仿真、CUDA-X 库、RAG 与 AI Blueprints、平台工具）。
- 亮点：技能在各自产品仓库维护、每日镜像到此目录；插件把「某产品的技能 + 本地 MCP server」打成一个安装包，适配 Claude Code / Codex / Cursor；Apache-2.0 + CC-BY-4.0，另有 docs.nvidia.com/skills 技能文档站。
- 注意：与已收录的 NVIDIA/SkillSpector（装 skill 前的安全扫描器）不是同一仓库。
- 链接：https://github.com/NVIDIA/skills
- 收录：2026-12-07
- 更新：2026-12-10

### anthropics/claude-plugins-community — 5,004 ★
Anthropic 官方维护的社区插件市场只读镜像：`.claude-plugin/marketplace.json` 每晚从内部审核流水线同步，每个插件都过自动安全扫描才准上架。

- 亮点：`claude plugin marketplace add anthropics/claude-plugins-community` + `claude plugin install <name>@claude-community` 两行装完；PR 直接提会被自动关闭，只能走 clau.de 提交入口，避免仓库被投稿污染；与 claude-plugins-official（Anthropic 自维护）分工是「官方审核的第三方」vs「官方自研」。
- 链接：https://github.com/anthropics/claude-plugins-community
- 收录：2026-12-08
- 更新：2026-12-10

### garrytan/gstack — 143,234 ★
YC 总裁 Garry Tan 开源的一套「让 agent 写的代码敢上线」技能组：`/office-hours` 先怼你的方案、`/review` 读 diff 找生产级 bug、QA 真开浏览器、release 工程师开 PR。

- 亮点：`/gstack-ship` 一次跑完评审面板 + 测试 + 提 PR；作者公开对照实验（30 个植入 bug 的真实 PR，每个 3 次共 90 次）：评审面板抓到 78.9%，单次通读只有 42.2%；MIT，slash command 调用，Codex CLI 用 `$skill` 调用。
- 链接：https://github.com/garrytan/gstack
- 收录：2026-12-08
- 更新：2026-12-10


### pbakaus/impeccable — 124,774 ★
给编码 agent 的「设计词汇表」：把「好看」拆成可下达的动词——用 `polish` / `bolder` 调方向，用 `critique` / `audit` 做评审，先删掉 AI 味的样板感再谈发挥。

- 亮点：`npx impeccable install` 一行装完，免账号，覆盖 Claude Code / Cursor / Codex / Copilot / Antigravity 等二十多个宿主；官方对比图用同一模型同一 brief（Fable 5.1）演示「默认奶油色+细衬线」与「整幅版画夜景」的差距，是少见的把审美差异做成可复现实验的 skill。
- 链接：https://github.com/pbakaus/impeccable
- 收录：2026-12-10
- 更新：2026-12-10

### tt-a1i/archify — 107,185 ★
把一句需求、一份计划或一个代码库变成可交互的 HTML 图：10 种图类型、4 种单页答案样式，另有架构诊断、PR/MR 走查与 1080p 讲解视频。

- 亮点：输出是可点可改的 HTML 而不是死图，适合把 PRD、系统结构讲给非技术同事；带架构诊断模式，能对着现有仓库直接指问题。
- 注意：与 cathrynlavery/diagram-design（81,088 ★）能力高度重叠，本轮按 Star 更高者收录，另一个暂不重复入库。
- 链接：https://github.com/tt-a1i/archify
- 收录：2026-12-10
- 更新：2026-12-10

### coreyhaines31/marketingskills — 65,535 ★
给编码 agent 补商业侧能力的营销技能包：转化率优化、文案、SEO、分析与增长工程，兼容 Claude Code / Codex / Cursor / Windsurf 及 Agent Skills 规范。

- 亮点：作者 Corey Haines 是营销技术圈常驻作者，技能按「转化优化 → 文案 → SEO → 分析 → 增长实验」拆开，写落地页、定价页时不必再从零编 prompt。
- 注意：仓库内多处指向作者自己的付费社群与代理服务，当作 skill 源即可，别把推广内容一起带进项目。
- 链接：https://github.com/coreyhaines31/marketingskills
- 收录：2026-12-10

## 单点能力 skill

### morluto/rea — 495,218 ★
把逆向分析装进 agent：本地读取原生二进制、Electron / JS、.NET 程序集与网站，讲清某个功能是怎么实现的。

- 亮点：`npx rea-agents setup` 自动注册 MCP 连接与调查 skill；可复用已有的 Hopper / Ghidra / IDA，分析全程在本地，结论附证据与局限。
- 注意：面向逆向与安全研究，先确认被测对象的授权范围。
- 链接：https://github.com/morluto/rea
- 收录：2026-11-26
- 更新：2026-12-10
