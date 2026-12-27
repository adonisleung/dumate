# Skill / 插件（Agent Skills）

> 面向 Claude Code、Codex、Cursor 等编码 agent 的 Skill 与插件仓库。
> 维护：每天 06:30 / 18:30 增量追加，已收录条目不再重复写入。
> Star 为最近一次采集值（2026-12-25 或之后），本轮新增条目为 2026-12-28 采集值；既有条目本轮未批量重刷，沿用旧值。

## 官方与高星

### android/skills — 11,187 ★
Google Android 团队官方的 Agent Skills 仓库：只把「评测里 LLM 做得不好」的 Android 任务写成 SKILL.md，覆盖 AGP 9 迁移、CameraX、Compose、性能、Play、安全、测试、车机、Wear、XR 等。

- 亮点：官方一手、Apache-2.0，明确「Jetpack Compose 基础这类模型已经擅长的先不做」，所以技能都冲着真实短板去；用 Android CLI 安装（`android skills add <name>`），文档在 developer.android.com/tools/agents/android-skills，也可在 Android Studio 的 Gemini 里直接用；12-24 仍有提交。
- 注意：当前不接受公开贡献，只能提 issue 申请；只服务 Android 技术栈，跨栈项目装了多半用不上。
- 链接：https://github.com/android/skills
- 收录：2026-12-28

### unitreerobotics/unitree_robotskills — 381 ★
宇树（Unitree）官方的机器人 Skill 库：16 个「SKILL.md + 代码工具」把 R1-D / R1-7a / G1-D 接给 Codex、Claude Code、DeepSeek-Harness 等 agent，不采数据、不训模型。

- 亮点：官方一手、Apache-2.0；任务含导航、画画、下中国象棋、五子棋、做三明治、整理卧室 / 会议室 / 洗手台、微波炉热面包、叠衣服、分拣马克笔；`git sparse-checkout` 可只取需要的技能；供组合的模型含 GPT6-Astra、Claude Fable 5.2、DeepSeek 4.1 Flash、Gemini4-Neon。
- 注意：部分家用技能的 R1-D 真机全量验证尚未完成，演示视频有加速与剪辑；操作实体机器人有物理风险，测试时保持急停可达。
- 链接：https://github.com/unitreerobotics/unitree_robotskills
- 收录：2026-12-28

### googlecreativelab/agent-skills — 285 ★
Google Creative Lab 开源的 Agent Skills 仓库，首个合集 GemJam：8 个技能把音乐理论、记谱、MIDI 与 Web Audio 拆成 agent 能读的 SKILL.md、参考文档与脚本，用来搭浏览器音乐应用。

- 亮点：官方 Creative Lab 出品、Apache-2.0；覆盖拍点级音乐数据与调性识别、VexFlow 乐谱、钢琴卷帘、Web Audio 合成与走带、键盘 / MIDI 输入、演奏打分、Gemini 生成练习与录音和声分析，技能可自由组合；12-22 官方在 X 公布、12-14 仍有提交。
- 注意：仓库只授予代码与技能文档，不授予第三方歌曲 / 乐谱 / MIDI / 录音的权利；示例应用的 Gemini 功能要自备 GEMINI_API_KEY 与额度。
- 链接：https://github.com/googlecreativelab/agent-skills
- 收录：2026-12-28

### google-gemini/demolab — 10,145 ★
Gemini 团队开源的「demo 配方」技能库：4 个技能把 Gemini 模型演示里用到的检索、前端设计、2.5D 视差与信息图做法做成可安装的 Agent Skills。

- 亮点：官方团队维护、Apache-2.0；四个技能分别是 deep-research（并行子代理检索并交叉核实一手来源，带引用的报告）、gemini-frontend-design（版式 / 配色 / 字体 / 动效，官方称用户偏好度比无技能高 67%、比流行第三方前端设计技能高 75%）、nano-banana-parallax（用 Nano Banana 3 原生透明通道 + Node.js/sharp 做滚动驱动 4K 多层视差站，带 Playwright 对比度 QA）、research-visuals（把证据变成 HTML/SVG 图表与剖面图）；12-24 仍在提交。
- 注意：效果数据是 Gemini 4 模型下测的，换模型要自己重测；nano-banana-parallax 依赖 Nano Banana 3 的透明输出与 Playwright，环境不全跑不起来。
- 链接：https://github.com/google-gemini/demolab
- 收录：2026-12-26

### githubnext/pdd-kit — 1,067 ★
GitHub Next 与 Microsoft Research 的研究原型 PDD Kit（Proof-Driven Development）：给编码 agent 一整套「把需求写成逻辑规则 → 证明代码满足规则 → 把证明接进 CI」的技能与工具。

- 亮点：官方出品、MIT；一条安装脚本把技能装进它找到的 Claude Code / Codex / Copilot CLI / Droid / OpenCode / Amp，并提示重启哪几个；按语言接不同证明后端——Lean、Rust（Verus）、TypeScript（LemmaScript）、C / C#（Pulse）、Go（Gobra），协议类可用 TLA+ 模型对照实现。
- 注意：README 自述是研究原型，版本间可能大改；首次要装各语言证明工具链（Lean / Z3 / TLA+ 等），比普通 skill 重得多；证明只覆盖被建模的那部分代码，别当成整仓保证。
- 链接：https://github.com/githubnext/pdd-kit
- 收录：2026-12-26

### facebookresearch/code-proof — 556 ★
Meta FAIR 的 code-proof 技能：用 Lean 4 在真实代码里找 bug，并对 C 代码证明「不存在未定义行为」，按工作量分三条通道。

- 亮点：breeze 几分钟内把小范围函数编码成 Lean 模型、证伪就回放反例；flight 跨函数与协议、把 15 种语言的语义引导翻译后证明；cert 把 C 抽到 CompCert 的 Csem 上证明无 UB；报告强制写明所用通道、定理覆盖范围与未检查项，禁止直接说「已验证」；`npx skills add facebookresearch/code-proof` 或 Claude Code 插件市场可装。
- 注意：cert 只支持 Linux x86_64 的 C；flight 自带的语言语义是引导样例而非完整规范；需要 bash / python3.13+ / Lean(elan) 等工具链，flight 首次还要联网拉 Mathlib。
- 链接：https://github.com/facebookresearch/code-proof
- 收录：2026-12-26

### cloudflare/skills — 3,779 ★
Cloudflare 官方 Agent Skills 集合：教 agent 在 Workers、Agents SDK 与整个 Cloudflare 开发者平台上动手，同一仓库同时充任 Codex / Claude Code / VS Code / Cursor 的插件市场源。

- 亮点：一次把「Cloudflare 知识 + Cloudflare MCP server」装进 agent，`npx skills add`、`/plugin marketplace add cloudflare/skills`、Codex marketplace 三条通道都能装；Apache-2.0，12-17 仍有提交。
- 注意：内容偏平台构建（Workers、D1、R2、Agents SDK），不做 Cloudflare 部署的项目装了用不上；插件形态与纯 SKILL.md 形态在不同工具里装法不同，别混装。
- 链接：https://github.com/cloudflare/skills
- 收录：2026-12-25

### microsoft/hve-core — 1,710 ★
微软 HVE（Hypervelocity Engineering）核心包：按 Agent Plugins 规范把 instructions / prompts / agents / skills 编进 `plugins/` 目录，v4.0.0 起可从 VS Code 市场、VSIX 与 GitHub Release 安装。

- 亮点：官方维护，仓库自带 OpenSSF Scorecard、CodeQL 与依赖审查流水线，另有独立文档站（microsoft.github.io/hve-core）；把 RPI（Research-Plan-Implement）这类工程流程固化成可安装组件，适合团队统一 agent 行为。
- 注意：定位是给微软 / Azure 技术栈加工程护栏，非微软栈收益有限；4.0 改了包与 prompt 目录结构，旧包升级要照 Migration Guide 走。
- 链接：https://github.com/microsoft/hve-core
- 收录：2026-12-25

### KKKKhazix/khazix-skills — 24,663 ★
数字生命卡兹克开源的 7 个自用 AI Skill 合集：agent-cast（把本机其它模型叫来一起出方案 / 审改动）、leader（把模糊想法问成能跑数小时的目标）、storage-analyzer（整机磁盘扫描与三色分级）、aihot、neat-freak、hv-analysis、khazix-writer。

- 亮点：全中文、遵循 Agent Skills 开放标准，Claude Code / Codex / Cursor 等 40+ agent 可装；每个技能配一篇公众号讲解，作者称在自己项目里跑通一段时间才开源；MIT，12-09 仍有提交。
- 注意：安装要连整个 skill 文件夹（含配套脚本与参考资料），只复制 SKILL.md 跑不起来；扫盘、联网调研、写文件都需要 agent 有对应权限，纯网页聊天框用不了。
- 链接：https://github.com/KKKKhazix/khazix-skills
- 收录：2026-12-25

### cathrynlavery/diagram-design — 83,982 ★
给编码 agent 的「编辑级图表」技能：把图直接画成自包含的 HTML + SVG，54 种图型，按品牌样式出图。

- 亮点：不用 Mermaid、不靠截图拼贴，产物是单文件可交付；skills.sh 有安装量徽章；12-22 仍在提交。
- 注意：偏信息图 / 架构图设计，数据管道类任务用不上；品牌配色要自己给，默认样式偏杂志风。
- 链接：https://github.com/cathrynlavery/diagram-design
- 收录：2026-12-23
- 更新：2026-12-25

### awslabs/agent-plugins — 972 ★
AWS 官方 Agent Plugins 集合：给 Claude Code、Codex、Cursor、GitHub Copilot、Kiro 等装上「架构 → 部署 → 运维 AWS」的插件与技能，遵循 Agent Plugins 规范。

- 亮点：云厂商把自家最佳实践做成 agent 插件而不是散装提示词，装上就能对着真实账号干活；官方 README 同时指明后继方案 Agent Toolkit for AWS（IAM 条件键区分 agent 与人、CloudWatch / CloudTrail 可观测）。
- 注意：仓库进入维护期，官方写明「有用的项目会逐步迁往 Agent Toolkit for AWS」，新项目应优先评估后者。
- 链接：https://github.com/awslabs/agent-plugins
- 收录：2026-12-19
- 更新：2026-12-25

### microsoft/SkillOpt — 20,293 ★
微软官方的 skill 优化器：借训练神经网络的那套（epoch、batch、学习率、验证门控）在文本空间里训练可复用的自然语言 skill，全程不动模型权重，属 AgentOpt 系列（SkillLens / Resource2Skill / EnvOpt / EvalOpt 等）。

- 亮点：把「skill 写得好不好」变成可度量的训练—验证流程，有 arXiv 论文与项目页；MIT，`pip install skillopt` 即可跑，适合对同一个技能反复迭代的团队。
- 注意：训练要评测集与模型调用预算，任务越窄收益越明显；官方定位是研究工具，不是开箱即用的技能市场。
- 链接：https://github.com/microsoft/SkillOpt
- 收录：2026-12-16
- 更新：2026-12-25

### virgiliojr94/book-to-skill — 40,913 ★
把技术书、文档文件夹或一批资料编译成一个统一 Agent Skill：产出结构化、可边干活边查的技能，支持 Claude Code、Codex、Copilot CLI、Amp、OpenCode、OpenClaw 等。

- 亮点：输入可以是本地文件、目录或联网检索，生成物带 Search & Read（MCP）层按需取用；1,200+ 测试、已发 v2.0，MIT，文档含简体中文。
- 注意：原书来源要自己保证版权合规；编译质量吃原目录结构，扫描版 PDF 先 OCR 再喂。
- 链接：https://github.com/virgiliojr94/book-to-skill
- 收录：2026-12-16
- 更新：2026-12-25

### OthmanAdi/planning-with-files — 28,792 ★
给 coding agent 的「可重开计划」skill：用三个 Markdown 文件记下下一步、这么做的理由、上一次跑过的检查，`/clear` 或上下文重置后能接着干。

- 亮点：专治长任务中途断线——v3.33 起加了写回提醒与六组恢复试验，验收直接对着「上下文重置」这个真实痛点做。
- 注意：要多维护三份文件，短任务反而成负担；恢复靠文件内容而非模型记忆，写得含糊等于没写。
- 链接：https://github.com/OthmanAdi/planning-with-files
- 收录：2026-12-16
- 更新：2026-12-25

### microsoft/apm — 4,661 ★
微软官方的 Agent 依赖管理器（Agent Package Manager）：一个 `apm.yml` 锁文件 + 组织策略，统一管理 skills、plugins、prompts 与 MCP servers。

- 亮点：把 skill/MCP 当依赖管——`apm install` 按各 harness 自己的格式落盘，锁文件记录精确 commit 与每个文件的 SHA-256，换机与 CI 可复现，含传递依赖解析；官方文档在 microsoft.github.io/apm。
- 注意：偏团队/工程治理，单人临时试 skill 会显得重；适配面很长（Copilot、Claude Code、Cursor、Codex、Gemini CLI、VS Code 等），各端成熟度不一。
- 链接：https://github.com/microsoft/apm
- 收录：2026-12-16
- 更新：2026-12-25

### anthropics/k12-teacher-skills — 713 ★
Anthropic 官方与美国 Learning Commons 共建的 K-12 教师技能库，技能与 eval 评分表（rubrics）一起开源。

- 亮点：官方首个面向基础教育的 skills 集合，评测口径随技能一同交付，学校或教研组可按同一标准验收；备课、课堂活动设计这类重复劳动最适合先固化。
- 注意：锚定美国 K-12 课标，迁移到国内教材需改学段与课标描述，别直接搬。
- 链接：https://github.com/anthropics/k12-teacher-skills
- 收录：2026-12-16
- 更新：2026-12-25

### microsoft/skills — 3,375 ★
微软官方 Agent Skills 仓库：面向 Azure SDK 与 Microsoft AI Foundry 的 175 个技能，外加 custom agents、AGENTS.md 模板与 MCP 配置。

- 亮点：官方维护，自带 eval 流水线（test-harness、Copilot SDK skill-evaluation），技能不是"写完就发"；`npx skills add microsoft/skills` 一行安装，microsoft.github.io/skills 可逐条浏览并一键装。
- 注意：仓库自标 WIP，技能仍在迁到最新 SDK 写法，条目会持续变动。
- 链接：https://github.com/microsoft/skills
- 收录：2026-12-15
- 更新：2026-12-25

### anthropics/skills — 212,229 ★
Anthropic 官方 Agent Skills 仓库，生产级文档技能（docx / pdf / pptx / xlsx）开源，附 skill 规范与模板。

- 亮点：可直接当作 skill 写法参考；官方维护，兼容性最好。
- 链接：https://github.com/anthropics/skills
- 收录：2026-11-26
- 更新：2026-12-25

### obra/superpowers — 343,714 ★
agentic 技能框架与软件开发方法论。

- 亮点：`/brainstorm` → `/write-plan` → `/execute-plan` 三步式，强制先问清需求再动手。
- 链接：https://github.com/obra/superpowers
- 收录：2026-11-26
- 更新：2026-12-25

### VoltAgent/awesome-agent-skills — 38,558 ★
1000+ 精选技能目录，人工筛选并标注兼容 Claude Code / Codex / Cursor / Gemini CLI 等。

- 亮点：找技能比翻 GitHub topics 快，适合当索引。
- 链接：https://github.com/VoltAgent/awesome-agent-skills
- 收录：2026-11-26
- 更新：2026-12-25

### heygen-com/hyperframes — 113,614 ★
HeyGen 官方开源的 AI 视频编辑器：改自己的素材，或用 Claude Code / Codex 从零重做一条视频。

- 亮点：写 HTML 再渲成 MP4，动效走 GSAP，成片可版本化；Apache-2.0，另有免费 Studio 桌面版。
- 链接：https://github.com/heygen-com/hyperframes
- 收录：2026-11-26
- 更新：2026-12-25

### alibaba/open-code-review — 61,056 ★
阿里开源的代码审查工具：确定性流水线 + LLM Agent 混合架构，精确到行级评论。

- 亮点：内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI / Anthropic 接口，可挂 Claude Code、Codex、Cursor。
- 链接：https://github.com/alibaba/open-code-review
- 收录：2026-11-26
- 更新：2026-12-25

### obsidianmd/obsidian-skills — 59,877 ★
Obsidian 官方开源的 Agent Skills 集合：让 agent 读写 Obsidian 库，以及 Markdown、Bases、JSON Canvas 这些开放格式。

- 亮点：严格按 Agent Skills 规范写，Claude / ChatGPT / Codex / Cursor / Copilot / OpenCode 都能装；Claude Code 里 `claude plugin marketplace add obsidianmd/obsidian-skills` 两行装完，之后 `claude plugin update` 跟着官方升级。
- 链接：https://github.com/obsidianmd/obsidian-skills
- 收录：2026-11-28
- 更新：2026-12-25

### affaan-m/ECC — 328,878 ★
agent harness 性能优化系统：skills、instincts、memory、安全约束与研究优先的开发流程，一套装到 Claude Code / Codex / OpenCode / Cursor。

- 亮点：以 `ecc@ecc` 插件形态安装，MIT 永久开源，Pro 是面向私有仓库的托管 GitHub App。
- 注意：README 反复强调只从官方渠道安装，第三方镜像可能被投毒；模块多，先按 guided setup 跑一遍再决定留哪些。
- 链接：https://github.com/affaan-m/ECC
- 收录：2026-11-28
- 更新：2026-12-25

### anthropics/claude-plugins-official — 50,619 ★
Anthropic 官方的 Claude 插件市场与自维护插件仓库，第三方插件的提交入口已统一到 claude.ai/directory/manage。

- 亮点：官方一手渠道，`/plugin install {plugin-name}@claude-plugins-official` 直接装；仓库分 `/plugins`（Anthropic 团队自研）与 `/plugins/example-plugin` 参考实现。
- 注意：官方明确声明不审核插件内含的 MCP server 与文件行为，装前仍要自己看插件主页；`marketplace.json` 正在收窄为只列 Anthropic 自家插件。
- 链接：https://github.com/anthropics/claude-plugins-official
- 收录：2026-11-28
- 更新：2026-12-25

### google-labs-code/stitch-skills — 18,964 ★
Google Stitch 的 Agent Skills 与插件集，按 Agent Skills 开放标准组织，把「设计稿 → 可运行前端」这一段落进编码 agent。

- 亮点：拆成 stitch-design / stitch-build / stitch-utilities 三个插件，按需要装；Codex、Antigravity、Gemini CLI、Claude Code、Cursor、OpenCode 均支持。
- 注意：依赖 Stitch 服务与 Google 账号；OpenCode 走手动安装，不是 marketplace 一条命令。
- 链接：https://github.com/google-labs-code/stitch-skills
- 收录：2026-11-28
- 更新：2026-12-25

### github/awesome-copilot — 42,437 ★
GitHub 官方组织维护的 Copilot 定制合集：agents、instructions、skills、hooks、workflows、plugins，内容由社区贡献。

- 亮点：官网 awesome-copilot.github.com 支持全文检索，另有机器可读的 `llms.txt`；skills 以自包含文件夹交付，与 Agent Skills 结构一致。
- 注意：社区投稿，条目质量参差，选中的 skill 仍要读一遍再装。
- 链接：https://github.com/github/awesome-copilot
- 收录：2026-11-28
- 更新：2026-12-25

### mattpocock/skills — 357,484 ★
Matt Pocock 公开的日常工程技能集，口号是「做真工程，不是 vibe coding」：不接管你的流程，每个 skill 都小而可改。

- 亮点：Claude Code 走 `claude plugin install mattpocock-skills@claude-plugins-official` 自动更新，Codex / Copilot / Gemini CLI 各有安装入口。
- 注意：插件与 skills.sh 两条路只能选一条，都装会让每个技能出现两份。
- 链接：https://github.com/mattpocock/skills
- 收录：2026-11-29
- 更新：2026-12-25

### EveryInc/compound-engineering-plugin — 26,561 ★
Every 官方维护的 Compound Engineering 插件：38 个技能围成「头脑风暴 → 计划 → 构建 → 评审 → 沉淀」的闭环。

- 亮点：官方团队维护，覆盖 14 个 agent 宿主；`ce-explain` 先问清既有行为与原因、`ce-pov` 给方案倾向。
- 注意：升级前要先刷新 marketplace，只跑 `/plugin update` 会停在旧版本。
- 链接：https://github.com/EveryInc/compound-engineering-plugin
- 收录：2026-11-29
- 更新：2026-12-25

### anthropics/knowledge-work-plugins — 38,604 ★
Anthropic 官方开源的 Knowledge Work 插件集：11 个按岗位打包的插件，面向 Claude Cowork，同时兼容 Claude Code。

- 亮点：一个插件 = 一套岗位打法，把 skills、连接器、斜杠命令与子 agent 打成一包，接 Slack、Notion、Asana、Linear、Jira、Microsoft 365。
- 注意：为 Cowork 场景设计，Claude Code 里能用但不是主形态；插件含连接器与预授权工具，整包安装前先按岗位挑。

- 链接：https://github.com/anthropics/claude-plugins-official
- 收录：2026-11-30
- 更新：2026-12-25

### cloudflare/security-audit-skill — 90,161 ★
Cloudflare 官方开源的安全审计 skill：把编码 agent 变成安全审计员，六阶段跑完侦察 → 覆盖式排查 → 候选验证 → 结构化输出 → 独立复核 → 中立报告。

- 亮点：就是 Cloudflare 内部漏洞挖掘 harness 的起点版本；每个候选漏洞都交给全新的 verifier 去「证伪」，findings 落成 confirmed / needs_validation / rejected。
- 注意：末次提交 2026-09-14，不算近 30 天活跃，价值在官方一手实现与可复现流程；只对有权测试的目标用。

- 链接：https://github.com/cloudflare/security-audit-skill
- 收录：2026-11-30
- 更新：2026-12-25

### addyosmani/agent-skills — 126,755 ★
Addy Osmani 公开的工程技能集：25 个技能 + 9 个斜杠命令，把「定义 → 计划 → 构建 → 验证 → 审查 → 发布」做成一条可执行流水线。

- 亮点：`/spec` `/plan` `/build` `/test` `/review` `/ship` 首尾相接，技能也会按任务自动触发。
- 注意：作者个人维护（非官方组织），偏向重流程；单技能 npx 安装会漏掉 references/ 目录，建议整仓 clone 或走插件市场。

- 链接：https://github.com/addyosmani/agent-skills
- 收录：2026-11-30
- 更新：2026-12-25

### google/skills — 27,626 ★
Google 官方 Agent Skills 仓库，把 Google Cloud 及各产品线的操作整理成可安装技能，`npx skills add google/skills` 一条命令装进 Claude Code / Codex / Cursor。

- 亮点：13 个分类覆盖上手 Google Cloud、AI/ML、基础设施、数据库与分析、开发工具、安全与身份等；官方维护并提供 `npx skills update` 升级与清理。
- 注意：技能几乎都围绕 GCP 服务，非 Google Cloud 用户价值有限。
- 链接：https://github.com/google/skills
- 收录：2026-12-01
- 更新：2026-12-25

### google/agents-cli — 6,641 ★
Google 官方 agents-cli：一套 CLI + 7 个 Agent Skills，把任意编码 agent 变成「在 Gemini 平台上建、评测、部署 agent」的专家。

- 亮点：技能分为工作流、ADK Python API、脚手架、评测方法论（指标、数据集、LLM-as-judge、自适应 rubric）、部署与可观测性；PyPI 包 google-agents-cli。
- 注意：定位是 Google Cloud 上的 agent 工程，本地玩具项目用不上。
- 链接：https://github.com/google/agents-cli
- 收录：2026-12-01
- 更新：2026-12-25

### nextlevelbuilder/ui-ux-pro-max-skill — 169,523 ★
给编码 agent 装「设计智能」的 skill，v2.0 用 194 条行业推理规则现场生成整套设计系统。

- 亮点：80 种可检索 UI 风格、194 个行业配色、74 组字体搭配、34 种落地页结构；内置 BM25 检索按产品类型匹配风格。
- 注意：非官方团队维护，星数高但版本迭代快，规则集会随 release 变动。
- 链接：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 收录：2026-12-01
- 更新：2026-12-25

### elementalsouls/Claude-BugHunter — 40,572 ★
一套面向漏洞挖掘与外网工作的 Claude Code 技能包，仓库自述收录 85 个技能，覆盖侦察、攻击链构建、证据管理与报告交付。

- 亮点：把「找洞 → 串联攻击链 → 存证 → 出报告」做成一条可复用的流水线，12-01 仍有提交。
- 注意：仅限授权范围内的安全测试；技能包会调用命令行工具，装前先读 SKILL.md 与脚本。
- 链接：https://github.com/elementalsouls/Claude-BugHunter
- 收录：2026-12-02
- 更新：2026-12-25

### cursor/plugins — 27,571 ★
Cursor 官方的插件规范与官方插件仓库：一个插件可以同时带 skills、斜杠命令、subagent 配置与 MCP 声明。

- 亮点：插件规范公开，第三方按同一份 manifest 就能写跨宿主插件；官方插件跟着 Cursor 版本走。
- 注意：规范与 IDE 版本绑定较紧，动笔前先核对仓库里的 spec 版本号；官方插件不等于审计过的插件。
- 链接：https://github.com/cursor/plugins
- 收录：2026-12-03
- 更新：2026-12-25

### trailofbits/skills — 9,132 ★
Trail of Bits 官方的安全技能集：把审计工作流拆成可加载的 skills，覆盖漏洞识别、代码审计、逆向与密码学实现检查。

- 亮点：安全公司自家审计流程的直接沉淀，按 Agent Skills 标准组织。
- 注意：面向专业审计场景，装前先读 SKILL.md 与 scripts/，并确认被测目标的授权范围。
- 链接：https://github.com/trailofbits/skills
- 收录：2026-12-03
- 更新：2026-12-25

### vercel-labs/skills — 45,078 ★
Vercel 官方的开放 Agent Skills 工具链（`npx skills`）：一条命令把技能装进 Claude Code / Codex / Cursor 等宿主，也能把自己写的技能发布出去。

- 亮点：官方维护、MIT；`npx skills add` 与 `update` 覆盖安装和升级，同一份技能目录跨宿主通用。
- 链接：https://github.com/vercel-labs/skills
- 收录：2026-12-04
- 更新：2026-12-25

### janestreet/agent_skills — 21,544 ★
Jane Street 官方开源的 agent 技能仓库，首发一个 `socratic-tutor`：先做诊断，再给 0–5 级技能图谱，一次只问一个问题，配间隔复习。

- 亮点：量化机构官方出手，把「怎么教」写成可加载的技能而不是一段提示词；11-30 仍有提交，MIT。
- 链接：https://github.com/janestreet/agent_skills
- 收录：2026-12-04
- 更新：2026-12-25

### google-deepmind/robotics-antigravity-plugin — 622 ★
Google DeepMind 官方机器人插件：agent 写控制器，先在 MuJoCo 仿真里跑通，再把同一份代码放到真实机械臂上执行。

- 亮点：官方一手仓库；没有硬件也能只在仿真里做闭环控制与硬件 bring-up，README 自带可套用的 prompt 示例。
- 注意：面向 Antigravity / Agent Skills 运行时，需要 MuJoCo 与机械臂 SDK；最近提交 2026-11-25。
- 链接：https://github.com/google-deepmind/robotics-antigravity-plugin
- 收录：2026-12-05
- 更新：2026-12-25

### NVIDIA/SkillSpector — 30,539 ★
NVIDIA 官方的 agent skill 安全扫描器：安装前查 SKILL.md 与资源包里的漏洞、恶意模式与供应链风险。

- 亮点：官方援引的研究子集里 3.1 万个 skill 有 26.1% 含漏洞、5.2% 疑似恶意；Apache-2.0，可本地跑也可接进 agent 会话。
- 链接：https://github.com/NVIDIA/SkillSpector
- 收录：2026-12-06
- 更新：2026-12-25

### google/elephant-goldfish-model — 28,081 ★
Google 开源的设计 / 评审插件：Elephant 带上下文起草规格，Goldfish 在无上下文状态下挑盲点。

- 亮点：把「先写规格、再换一双眼睛审」固化成 draft → review → 人拍板的循环；支持 Antigravity CLI、Claude Code、Codex 桌面端。
- 链接：https://github.com/google/elephant-goldfish-model
- 收录：2026-12-06
- 更新：2026-12-25

### anthropics/claude-for-legal — 10,314 ★
Anthropic 官方法务插件套件：法务、隐私、产品、劳动、诉讼、监管、IP 与法学院场景的 agent、skill 与数据连接器。

- 亮点：同一份源码既能装成 Cowork / Claude Code 插件，也能经 Managed Agents API 部署；每条引用带出处。
- 链接：https://github.com/anthropics/claude-for-legal
- 收录：2026-12-06
- 更新：2026-12-25

### vercel-labs/agent-skills — 36,290 ★
Vercel 官方的 Agent Skills 合集：把 Vercel 平台与前端工程经验做成可安装的技能。
- 亮点：已含 `vercel-optimize`（先拉 Vercel 指标、再只查指标指向的路由）、`react-best-practices`（Vercel 工程团队的 React / Next.js 40+ 条规则，8 个类别按影响排序）、`web-design-guidelines`（100+ 条前端 UI 审查规则）；遵循 agentskills.io 规范，`npx skills` 可装进 Claude Code / Cursor / Codex。
- 链接：https://github.com/vercel-labs/agent-skills
- 收录：2026-12-07
- 更新：2026-12-25

### TencentCloud/TencentDB-Agent-Memory — 31,638 ★
腾讯云官方的团队级 Agent 记忆中枢：把对话、文档、代码沉淀成可流通的资产，Skill 会被提炼成带版本、触及边界与验证规则的可复用单元。

- 亮点：符号化短期记忆（把冗长工具日志压成 Mermaid 符号，省 token）+ 分层长期记忆；npm 包 `@tencentdb-agent-memory/memory-tencentdb`，MIT。
- 链接：https://github.com/TencentCloud/TencentDB-Agent-Memory
- 收录：2026-12-07
- 更新：2026-12-25

### NVIDIA/skills — 4,608 ★
NVIDIA 官方的 Agent Skills 与插件目录：把 NVIDIA 产品栈的使用知识做成技能（Physical AI / 机器人、仿真、CUDA-X 库、RAG 与 AI Blueprints）。
- 亮点：技能在各自产品仓库维护、每日镜像到此目录；插件把「某产品的技能 + 本地 MCP server」打成一个安装包，适配 Claude Code / Codex / Cursor。
- 注意：与已收录的 NVIDIA/SkillSpector（装 skill 前的安全扫描器）不是同一仓库。
- 链接：https://github.com/NVIDIA/skills
- 收录：2026-12-07
- 更新：2026-12-25

### anthropics/claude-plugins-community — 5,020 ★
Anthropic 官方维护的社区插件市场只读镜像：`.claude-plugin/marketplace.json` 每晚从内部审核流水线同步，每个插件都过自动安全扫描才准上架。

- 亮点：`claude plugin marketplace add anthropics/claude-plugins-community` + `/plugin install <name>@claude-community` 两行装完；PR 直提会被自动关闭，只能走 clau.de 提交入口。
- 链接：https://github.com/anthropics/claude-plugins-community
- 收录：2026-12-08
- 更新：2026-12-25

### garrytan/gstack — 145,658 ★
YC 总裁 Garry Tan 开源的一套「让 agent 写的代码敢上线」技能组：`/office-hours` 先懋你的方案、`/review` 读 diff 找生产级 bug、QA 真开浏览器。

- 亮点：`/gstack-ship` 一次跑完评审面板 + 测试 + 提 PR；作者公开对照实验（29 个植入 bug 的真实 PR，90 次）：评审面板抓到 78.9%，单次通读只有 42.9%。
- 链接：https://github.com/garrytan/gstack
- 收录：2026-12-08
- 更新：2026-12-25

### pbakaus/impeccable — 130,153 ★
给编码 agent 的「设计词汇表」：把「好看」拆成可下达的动词——用 `polish` / `bolder` 调方向，用 `critique` / `audit` 做评审。

- 亮点：`npx impeccable install` 一行装完，免账号，覆盖 Claude Code / Cursor / Codex / Copilot / Antigravity 等二十多个宿主。
- 链接：https://github.com/pbakaus/impeccable
- 收录：2026-12-10
- 更新：2026-12-25

### tt-a1i/archify — 113,891 ★
把一句需求、一份计划或一个代码库变成可交互的 HTML 图：10 种图类型、4 种单页答案样式，另有架构诊断与 PR/MR 走查。

- 亮点：输出是可点可改的 HTML 而不是死图，适合把 PRD、系统结构讲给非技术同事。
- 注意：与 cathrynlavery/diagram-design（81,088 ★）能力高度重叠，本轮按 Star 更高者收录。
- 链接：https://github.com/tt-a1i/archify
- 收录：2026-12-10
- 更新：2026-12-25

### coreyhaines31/marketingskills — 68,268 ★
给编码 agent 补商业侧能力的营销技能包：转化率优化、文案、SEO、分析与增长工程。

- 亮点：作者 Corey Haines 是营销技术圈常驻作者，技能按「转化优化 → 文案 → SEO → 分析 → 增长实验」拆开。
- 注意：仓库内多处指向作者自己的付费社群与代理服务，当作 skill 源即可。
- 链接：https://github.com/coreyhaines31/marketingskills
- 收录：2026-12-10
- 更新：2026-12-25

### Tencent/BrowserSkill — 11,218 ★
腾讯官方开源的浏览器 Skill：把 agent 接到你已登录的 Chrome / Edge，在独立的 Agent Window 里读页面、点击、填表，标签页可借用、用完归还。

- 亮点：TypeScript + MIT，CLI 与浏览器扩展两条路，任何能跑 shell 的 agent 都能接；任务过程可见、可随时接管。
- 注意：走的是真实登录态，支付、后台、生产环境等站点先用域名白名单收窄。
- 链接：https://github.com/Tencent/BrowserSkill
- 收录：2026-12-11
- 更新：2026-12-25

### forcedotcom/sf-skills — 1,796 ★
Salesforce 官方维护的 agent skills 合集，面向 Agentforce / Apex / LWC / Flow 等平台开发。

- 亮点：Python 编写、Apache-2.0，12-09 仍有提交；企业平台厂商开始把「在自家平台上正确写代码」沉淀成 skill。
- 注意：深度绑定 Salesforce 技术栈，非该生态的团队价值有限。
- 链接：https://github.com/forcedotcom/sf-skills
- 收录：2026-12-11
- 更新：2026-12-25

### craftsharingprotocol/craftsharingprotocol — 42 ★
ServiceNow 官方开源（2026-12-09 发布）的 Craft Sharing Protocol：把人和 agent 一起解决问题时学到的经验打包成可检索、可复用的 craft。

- 亮点：与 MCP（连工具）、A2A（连 agent）互补，补的是「know-how」这一层；每次写入需具名的人批准、每个修订带 SHA-256 指纹。
- 注意：v0.19 早期规范、建库仅几天，Star 数不具参考意义。
- 链接：https://github.com/craftsharingprotocol/craftsharingprotocol
- 收录：2026-12-11
- 更新：2026-12-25

### openai/plugins — 12,974 ★
OpenAI 官方维护的 Codex 插件示例合集：每个插件放在 `plugins/<name>/`，必须带 `.codex-plugin/plugin.json` 清单。

- 亮点：官方把「一个插件该有哪些面」写成可直接照抄的目录结构，figma、notion、build-web-apps 都是公开示例；skill 与 MCP 混装。
- 注意：面向 Codex 的插件规范，不是通用 SKILL.md 分发包，搬到 Claude Code / Cursor 要自己改清单。
- 链接：https://github.com/openai/plugins
- 收录：2026-12-12
- 更新：2026-12-25

### awslabs/aidlc-workflows — 7,280 ★
AWS 官方 AI-DLC（AI-Driven Development Life Cycle）：一套 harness 无关的内核，把编码助手拉进「需求 → 设计 → 实现 → 校验」的结构化交付流程。

- 亮点：v2.12.0、MIT-0；把「steering rules」这种软约束做成可安装的流程件，适合要逐步审计产出的团队。
- 注意：流程比自由对话重，小改动会觉得啰嗦。
- 链接：https://github.com/awslabs/aidlc-workflows
- 收录：2026-12-12
- 更新：2026-12-25

### thedotmack/claude-mem — 124,036 ★
给所有 agent 加跨会话持久记忆：自动抓取会话中的动作与上下文，下次开新会话直接接上。

- 亮点：解决「换个会话就失忆」，一次安装覆盖 Claude Code / Codex 等多种 agent；当日仍有提交。
- 链接：https://github.com/thedotmack/claude-mem
- 收录：2026-12-12
- 更新：2026-12-25

### ayghri/i-have-adhd — 67,555 ★
专治 agent 把答案埋在长文里：强制先给结论、再给细节的「ADHD 友好」输出技能。

- 亮点：纯指令层约束，装上就生效；适合嫌 agent 回复啰嗦、只想一眼看到结果的人。
- 链接：https://github.com/ayghri/i-have-adhd
- 收录：2026-12-12
- 更新：2026-12-25

### K-Dense-AI/scientific-agent-skills — 61,650 ★
面向科研的 Agent Skills 库，把编码 agent 变成「AI 科学家」，官方称已有 25 万+ 科研用户。

- 亮点：机构账号维护，覆盖文献、数据、实验流程等科研场景；近 30 天持续提交。
- 链接：https://github.com/K-Dense-AI/scientific-agent-skills
- 收录：2026-12-12
- 更新：2026-12-25

### anthropics/commerce-agents — 3,622 ★
Anthropic 官方的购物与商家 agent 参考实现：零售、电商、电信、娱乐四类场景，Python 编写。

- 亮点：官方一手，把「找商品 → 比价 → 下单 → 售后」这类交易链路拆成可复用的示例；12-12 仍有提交。
- 注意：是参考蓝图不是一键部署包，接自家商品目录与订单系统要自己补适配层。
- 链接：https://github.com/anthropics/commerce-agents
- 收录：2026-12-13
- 更新：2026-12-25

### career-ops-hq/career-ops — 90,363 ★
开源求职 agent：抓岗位、按你的简历给每条岗位打 1–5 分，再改 ATS 友好的简历与求职信。

- 亮点：先评分再投，把时间从明显不匹配的岗位上省下来；本地跑 Codex / OpenCode 等 CLI，也可当 Claude Code 插件用。
- 注意：抓招聘站依赖页面结构，站点改版后要等上游跟进。
- 链接：https://github.com/career-ops-hq/career-ops
- 收录：2026-12-13
- 更新：2026-12-25

### sickn33/agentic-awesome-skills — 54,868 ★
把 3,778+ 个可安装 `SKILL.md` 做成可检索目录（AAS Core），Codex / Claude 能先在本地目录里搜、记录选中的技能，再预览计划后才改目标仓库。

- 亮点：`registry-sync` 头部带版本与技能条数（22.3.0 / 3,778），12-13 仍在同步；Core 明确「不排序、不推荐」，只做检索与装配。
- 注意：技能量大，装前先读 SKILL.md 与脚本；npm 发布已停用，改走 GitHub Releases。
- 链接：https://github.com/sickn33/agentic-awesome-skills
- 收录：2026-12-14
- 更新：2026-12-25

### wshobson/agents — 44,073 ★
一份仓库打包 Claude Code、Codex CLI、Cursor、OpenCode 的插件 / subagent / skill / 命令，定位是「按角色装人」而不是装一堆散装提示词。

- 亮点：12-12 仍有提交；适合直接抄它的插件分层（agents 管角色、skills 管流程、commands 管入口）来整理自己的 `.claude/` 目录。
- 链接：https://github.com/wshobson/agents
- 收录：2026-12-14
- 更新：2026-12-25

### hesreallyhim/awesome-claude-code — 60,625 ★
Claude Code 生态手工精选清单：skill、subagent、状态栏、插件与开发者工具，按代码质量、安全性与原创性筛选，只留当批新入选的项目。

- 亮点：与 VoltAgent 那类「全量收录」目录相反，这份刻意做减法，每条带作者与一句话说明，适合选型时当短名单；12-15 仍有提交。
- 注意：本版列表只展示新入选资源，老项目被移到 `README_ALTERNATIVES/` 目录且不再更新，找旧条目要翻该目录。
- 链接：https://github.com/hesreallyhim/awesome-claude-code
- 收录：2026-12-15
- 更新：2026-12-25

### KnowifyLab/Understand-Anything — 97,483 ★
把代码库、知识库或一堆文档变成可交互的知识图谱：图能点、能搜、能追问，目标是「讲明白」而不是「画得好看」。

- 亮点：明确支持 Claude Code、Devin、Codex、Cursor、Copilot、Gemini CLI 等多个宿主，同一套 skill 换 agent 不用重写；README 有简体 / 繁体 / 日文等多语言版本，Trendshift 收录。
- 注意：大仓库首次建图耗时与 token 消耗都明显，最好限定目录范围再跑；图谱质量吃目录结构与注释质量，关键调用链仍要人工复核。
- 链接：https://github.com/KnowifyLab/Understand-Anything
- 收录：2026-12-17
- 更新：2026-12-25

### VoltAgent/claude-code-skills — 38,536 ★
VoltAgent 团队维护的 Agent Skills 精选集：来自官方开发团队与社区、手工挑选的 1,497+ 个技能，README 自述「hand-picked, not AI-slop generated」。

- 亮点：以来源可信度做筛选门槛，比"谁都能提交"的聚合清单干净；兼容 Claude Code、Codex、Gemini CLI、Cursor 等多种宿主，12-15 仍在更新。
- 注意：仍是索引型仓库，每条技能的实际质量与维护时间要自己看；与同组织的 awesome-agent-skills 有重叠，两份清单不必都订阅。
- 链接：https://github.com/VoltAgent/claude-code-skills
- 收录：2026-12-17
- 更新：2026-12-25

### alirezarezvani/claude-skills — 31,609 ★
410+ 个 Claude Code / agent skills 与插件合集，另含 120+ 个 subagent、自定义命令与参考文档，覆盖工程、营销、产品、合规、C-level 咨询、研究与日常效率。

- 亮点：一个仓库把 skills / agents / commands / references / scripts 分层摆好，可整套装也可按目录单挑；兼容 Codex、Gemini CLI、Cursor、OpenClaw 等 8 个以上编码 agent。
- 注意：四百多个技能带来的选择成本大于安装成本，先按类目收窄再装；个人维护的大合集，更新节奏取决于作者，重要技能建议锁 commit。
- 链接：https://github.com/alirezarezvani/claude-skills
- 收录：2026-12-17
- 更新：2026-12-25

### firecrawl/skills — 211 ★
Firecrawl 官方为编码 agent 准备的技能包：网页搜索、单页抓取、整站爬取与结构化字段抽取，`npx skills add firecrawl/skills` 直接装进 Claude Code / Codex / Cursor。

- 亮点：公司官方维护而非社区整理，把「搜 → 抓 → 转 markdown → 抽字段」串成 agent 能自己走的链路，省掉自写爬虫与清洗脚本；2026-12-18 仍有提交。
- 注意：实际抓取走 Firecrawl 服务，需自己的 API key 与额度；已有内部抓取管道或只做纯本地任务的场景价值有限。
- 链接：https://github.com/firecrawl/skills
- 收录：2026-12-20
- 更新：2026-12-25

### multica-ai/andrej-karpathy-skills — 243,015 ★
把 Andrej Karpathy 公开谈过的编码习惯压成一个 `CLAUDE.md` 行为约束文件，拷进项目就让 Claude Code 照着做。

- 亮点：单文件、零依赖、不用装插件，是最低成本的「先想清楚再动手」约束；不教模型新能力，只改它默认的工作顺序与自检习惯。
- 注意：社区整理版，观点出自 Karpathy 的公开访谈与帖子而非他本人维护的仓库；最近提交停在 2026-04，内容偏稳定也偏静态，与具体技术栈无关的泛化规则要按项目再收窄。
- 链接：https://github.com/multica-ai/andrej-karpathy-skills
- 收录：2026-12-20
- 更新：2026-12-25

### Donchitos/Claude-Code-Game-Studios — 44,212 ★
把 Claude Code 变成一间游戏工作室：49 个角色（策划 / 程序 / 美术 / QA 等）配 75 个工作流技能，按真实工作室的层级与协作关系运转。

- 亮点：不只堆技能，还给角色之间的交接规则与产物格式，适合用 Godot 一类引擎从零走完一个原型；做完整项目时上下文分工比单技能清晰。
- 注意：没有一行安装命令，要手动把技能目录拷进 `.claude/skills/`；角色多、token 消耗高，小改动会显得过重，最近提交为 2026-11-09。
- 链接：https://github.com/Donchitos/Claude-Code-Game-Studios
- 收录：2026-12-20
- 更新：2026-12-25

### microsoft/aspire-skills — 112 ★
微软官方的 Aspire 技能与插件仓：Aspire 17.0 起 `aspire agent init` 不再把 skills 拷进仓库，而是往 Claude Code / GitHub Copilot 的 `settings.json` 写 marketplace 与 `enabledPlugins` 两项，改为安装官方 `aspire@aspire-skills` 插件。

- 亮点：技能更新从「升级 CLI 再 init」变成「agent 自己拉插件更新」；OpenCode 无插件市场，官方改用官方 skills 目录 URL 兜底；`--agents` / `--scope` / `--remove-skill-copies` 把安装范围与旧副本清理一次讲清，12-20 仍有提交。
- 注意：只服务 Aspire / .NET 云原生项目，星数低是因为刚转型；接入前先确认 CLI 已是 Aspire 17.0，否则还是旧的拷文件路径。
- 链接：https://github.com/microsoft/aspire-skills
- 收录：2026-12-21
- 更新：2026-12-25

### danielwh2/ply2d — 3,098 ★
零 WebGL 的 2.5D 像素引擎（gzip 后 6.9 KiB），带模型导入器、React 组件、引擎适配层和一份给编码 agent 的 skill，让 agent 直接产出等距 / 伪 3D 像素场景。

- 亮点：体积小到能塞进任何前端项目；自带 Aseprite / glTF / MagicaVoxel 导入与 Godot、Phaser、Unity 适配说明，12-17 仍在提交。
- 注意：走「代码生成游戏资源」路线，风格锁在像素 / 等距；与 Blender 那类重资产 3D 管线不通用。
- 链接：https://github.com/danielwh2/ply2d
- 收录：2026-12-21
- 更新：2026-12-25

### microsoft/azure-skills — 1,728 ★
微软官方 Azure Skills Plugin：把「怎么在 Azure 上干活」的技能与 MCP 支撑的执行打包成一个插件，兼容 Claude Code、Copilot 等编码 agent。

- 亮点：一层是技能（决策树与护栏：`azure-prepare` / `azure-validate` / `azure-deploy` / `azure-upgrade` / `azure-enterprise-infra-planner` / `azure-kubernetes`），一层是 MCP 执行，一层是诊断、合规、配额等治理技能——「先选服务、再验部署、最后看护栏」的流程写死在技能里，不是泛泛给云建议。
- 注意：只覆盖 Azure 语义，跨云不适用；插件带 MCP 执行，首次安装要过 Azure 登录与订阅授权，权限按最小集给。
- 链接：https://github.com/microsoft/azure-skills
- 收录：2026-12-22
- 更新：2026-12-25

### VoltAgent/awesome-openclaw-skills — 54,420 ★
VoltAgent 维护的 OpenClaw 技能索引：从 ClawHub 官方技能市场的 6,000+ 条里挑出社区作品，按类目整理成可直接浏览的清单。

- 亮点：解决「6,000 条挑不动」——先人工筛一遍再分类，比直接翻市场省时间；VoltAgent 同时维护 awesome-agent-skills / claude-code-skills，几份索引口径一致，便于横向对照；12-21 仍有提交。
- 注意：索引只给名称与分类，安装方式与质量仍需回各自仓库 README 核对；OpenClaw 生态的技能与 Claude Code 的 SKILL.md 不完全通用。
- 链接：https://github.com/VoltAgent/awesome-openclaw-skills
- 收录：2026-12-22
- 更新：2026-12-25

### alchaincyf/huashu-design — 32,800 ★
中文设计 skill（华叔设计）：在 agent 里打一句话，拿回能交付的设计——产品发布动画、可点击 App 原型、可编辑 PPTX、印刷级信息图、小红书图文。

- 亮点：吃品牌资产（logo、色板、UI 截图）后按品牌气质出方案；不给资产时用「六个候选里挑三个真实方向 + 92 种带样张的风格库」兜底；标称 3–30 分钟出片，agent-agnostic 且兼容 skills.sh，12-22 仍有提交。
- 注意：出的是可交付物料，细节仍需人工过一遍（中文排版、品牌合规）；商用素材授权按你提供的资产与仓库许可确认。
- 链接：https://github.com/alchaincyf/huashu-design
- 收录：2026-12-22
- 更新：2026-12-25

### MengTo/Skills — 13,818 ★
DesignCode 作者 Meng To 开源的落地页 / 游戏 / 影片技能集：每个 SKILL.md 对应一个真实上线过的页面或场景，交给 Claude Code、Cursor 复刻同款。

- 亮点：技能从 Exuvia、Folvra、Saltmere 等已上线作品反推，README 表格写明每件作品用的模型与档位（如 GPT-6.2 Astra Extra High），可对照复现；2026-12-21 仍在提交。
- 注意：偏视觉前端与 3D 交互，后端 / 数据类任务用不上；效果吃模型档位，换到低配模型落差明显。
- 链接：https://github.com/MengTo/Skills
- 收录：2026-12-24
- 更新：2026-12-25

### Leonxlnx/cinetic — 11,969 ★
给编码 agent 的动效设计技能 Cinetic Studio（v3.0.0）：给一段发布 / 功能演示的 brief，agent 写脚本、做动画、卡点配乐并检查导出，交付影片加可改的代码。

- 亮点：`npx skills add Leonxlnx/cinetic --skill cinetic-studio` 一条命令装；同时提供 Codex与 Claude Code 插件，内置 Remotion 套件；官网那支 60 秒宣传片本身就是用它做的。
- 注意：产物是 Remotion 工程，交付环境要能跑 Node 渲染链；节奏与镜头仍需人工把关，别指望一遍成片。
- 链接：https://github.com/Leonxlnx/cinetic
- 收录：2026-12-24
- 更新：2026-12-25

### jarrodwatts/claude-hud — 29,446 ★
Claude Code 状态栏插件：把上下文占用、速率限制、正在跑的工具与子代理、todo 进度常驻显示在输入框下方，不必反复敲命令去查。

- 亮点：`/plugin marketplace add jarrodwatts/claude-hud` + `/plugin install claude-hud` + `/reload-plugins` 三条命令装完，`/hud` 会自检环境并帮你把 status line 指向 HUD；终端党有等价的 `claude plugin marketplace add` 写法；仓库带中文 README。
- 注意：要求 Node.js 22.18+，版本低了 `/hud` 会在机器上找更新的 Node 或引导安装；第三方插件默认不自动更新，要到 `/plugin` → Marketplaces 手动 Enable auto-update，否则看到的是旧数据。
- 链接：https://github.com/jarrodwatts/claude-hud
- 收录：2026-12-27

### doorlessai/stickman-video-director — 14,489 ★
把一句话脚本变成火柴人动画成片的 Agent Skill：脚本、配音、字幕、音效一次出，为「无露脸频道」批量产片设计。

- 亮点：MIT；内置 20 种画风模板（黑白经典、极简线稿、现代波普、复古电视、生存惊悚等）；流程是「一条消息 → 确认脚本与预览 → 出片」，Claude Code / Codex 等 agent 可装，省掉 After Effects 与月费 SaaS。
- 注意：README 定位是批量做无露脸短视频，中文选题要先自测配音与字幕；风格模板是固定的 20 套，换风格要等作者更新或自己改技能文件。
- 链接：https://github.com/doorlessai/stickman-video-director
- 收录：2026-12-27

### Jeffallan/claude-skills — 12,812 ★
面向全栈开发者的 Claude Code 技能包（71 个专用 skill 以插件形态分发）：一个 marketplace 装成整套「结对程序员」工作流。

- 亮点：MIT，有独立文档站 jeffallan.github.io/claude-skills；`/plugin marketplace add jeffallan/claude-skills` 后装 `fullstack-dev-skills@fullstack-dev-skills`；v0.7.0 加了 Launcher 接口——`rubric next --json` 列出每个 spec 下一步能做什么、`rubric tickets --json` 导出 GitHub / Jira / Linear / Backlog.md 的任务快照（两者只读、输出走公开 JSON schema），并把 spec 的比对基线钉在切出它的分支上。
- 注意：装齐 71 个 skill 前先按团队技术栈裁剪，避免无关 skill 抢占触发；spec / 审阅那套流程偏重，个人小改动会觉得绕。
- 链接：https://github.com/Jeffallan/claude-skills
- 收录：2026-12-27


## 单点能力 skill

### Vincentwei1021/video-shotcraft — 28,816 ★
给 Claude Code / Codex 的「代码出片」技能：用 Remotion 把产品与脚本渲染成电影感、可逐帧改的商业宣传片，README 附 124 个镜头配方卡，Apache-2.0。

- 亮点：成片就是代码，改文案、改镜头、调节奏都是改文件，不用重跑视频模型；官网有画廊实时预览、六语 README；12-24 仍有提交。
- 注意：Remotion 渲染吃 CPU、需 Node 环境；配方卡是镜头模板、不包素材，实拍人物要自己提供。
- 链接：https://github.com/Vincentwei1021/video-shotcraft
- 收录：2026-12-25

### latent-spaces/brag — 24,765 ★
把刚做完的项目用一条命令变成可分享的短片发布视频（launch video）。

- 亮点：对准「做完东西要发出去」这个高频收尾动作，省掉录屏 + 剪辑一段链路；24.8k 星，12-21 仍有提交。
- 注意：产物是短宣发片，不适合长教程；本次未实测成片质量，接入前先用小项目跑一条看效果。
- 链接：https://github.com/latent-spaces/brag
- 收录：2026-12-25

### teng-lin/notebooklm-py — 20,650 ★
Google Gemini Notebook（原 NotebookLM）的非官方 Python API + agent skill：CLI、Python 与 Claude Code / Codex / OpenClaw 都能驱动它，包括网页 UI 没暴露的能力。

- 亮点：MIT、PyPI 发行、带 CI 与测试徽章；2026-07 官方把 NotebookLM 更名 Gemini Notebook 后包名不变、旧链接自动跳转，仍驱动同一服务；Trendshift 收录。
- 注意：非官方实现，依赖 Google 账号登录态，产品一改就可能失效；账号风控与使用条款风险自担。
- 链接：https://github.com/teng-lin/notebooklm-py
- 收录：2026-12-25

### zhaoxuya520/reverse-skill — 46,733 ★
中文「逆向技能路由包」：把逆向 / 授权渗透 / 安全研究拆成一条条路由，由对应子技能执行（v1.0.1）。

- 亮点：把「先判断该用哪套手法」写成路由层，避免把逆向提示词堆进主上下文；中文文档，适合安全团队自建 skill 库时参考。
- 注意：仅限自有程序与授权测试；路由包不含完整工具链，真实样本仍要自配 IDA / Frida 环境。
- 链接：https://github.com/zhaoxuya520/reverse-skill
- 收录：2026-12-23
- 更新：2026-12-25

### mukul975/Anthropic-Cybersecurity-Skills — 38,059 ★
818 条结构化网络安全技能，按 34 个安全域分类，并映射到 MITRE ATT&CK、NIST CSF 2.0 等 6 套框架，Apache-2.0。

- 亮点：技能带框架编号，做安全 agent 时可照 ATT&CK 战术检索；这个体量与分类粒度在开源里少见。
- 注意：个人维护，仓库名带 Anthropic 但非 Anthropic 官方项目，别当官方背书；12-10 后无提交，活跃度需盯。
- 链接：https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- 收录：2026-12-23
- 更新：2026-12-25

### ibelick/skills — 3,782 ★
设计师 ibelick 的 UI / 视觉向技能集：十几个技能覆盖「提取品味 → 逐版逼近 → 组件画布」以及产品短片、设备框、DESIGN.md 与 UI 审计，`npx skills add ibelick/skills` 一把装齐。

- 亮点：把「审美」拆成可执行步骤——`extract-taste` 先把网站 / 图片 / 视频拆成色板、字体、版式画布，`refine-taste` 再一版版逼近原图；`filming-software` / `photographing-software` 直接产出产品片与真机感截图，`ui-skills-root` 按任务挑最小技能集。
- 注意：面向 UI 与视觉交付，后端工程任务用不上；技能之间有依赖（refine-taste 需先 extract-taste），单装一个会缺上下文。
- 链接：https://github.com/ibelick/skills
- 收录：2026-12-20
- 更新：2026-12-25

### sybil-solutions/skill-distill — 1,653 ★
把一次成功的 Claude Code / Codex 会话蒸馏成「开放权重模型也能照做」的 skill，而不是只留一段聊天记录。

- 亮点：输入是完整 session，输出是可复现任务的技能文件，正对「自研模型拿不到 Claude 手感」这个落差；代码量小、结构易读，适合当蒸馏模板。
- 注意：11-21 建库后当日即停更，已到 30 天活跃线；蒸馏质量取决于原会话是否干净，当参考模板而非成熟工具链。
- 链接：https://github.com/sybil-solutions/skill-distill
- 收录：2026-12-20
- 更新：2026-12-25

### zhenbai123/GPT-code-video-skills — 1,317 ★
中文「纯代码做视频」技能包：整合 662 个开源 AI 视频技能与工具索引、10 大分类手册、16 项端到端基准，并内嵌源自 rea-video 的逆向拆解与提示词反推源码。

- 亮点：一套技能同时声明兼容 GPT / Claude / Gemini / Muse / 豆包 / 千问 / MiniMax，附零依赖本地切镜抽帧脚本；「看好片 → 反推提示词 → 复刻」这条链路写成了 SOP。
- 注意：12-12 建库后当日停止提交；内容是整合而非原创，662 条索引需自己筛，别整包塞进上下文。
- 链接：https://github.com/zhenbai123/GPT-code-video-skills
- 收录：2026-12-20
- 更新：2026-12-25

### lemomo-ai/lemo-opuscar — 32,775 ★
99 种影片风格，每种配一支完全用代码渲染的短片，交给 Claude Code 出片：选风格、给故事，agent 直接产出成片。

- 亮点：风格库按「画面看起来像什么」分 15 类，线上画廊可先看效果再选；官方建议把 effort 调到 high，简中说明完整。
- 注意：面向 Claude（Fable 5.2 / Opus / Sonnet）调优，换模型复刻效果会打折；成片走代码渲染，需要本地 Node 或 Blender 类环境。
- 链接：https://github.com/lemomo-ai/lemo-opuscar
- 收录：2026-12-19
- 更新：2026-12-25

### yusufkaraaslan/Skill_Seekers — 15,546 ★
把文档站、GitHub 仓库、PDF 编译成可复用 skill：产出 SKILL.md 主文件 + 指向示例与 API 细节的引用，`pip install "skill-seekers[ui]"` 可起本地 Web UI。

- 亮点：抓取 → 结构化 → 生成一条链，适合把内部文档或第三方 SDK 变成随取随用的技能；已上 PyPI，带 CI 测试与多语言 README。
- 注意：生成质量吃源站结构，大站要限制抓取范围；扫描版 PDF 仍要先 OCR 再喂。
- 链接：https://github.com/yusufkaraaslan/Skill_Seekers
- 收录：2026-12-19
- 更新：2026-12-25

### doorlessai/explainer-video — 6,163 ★
把「100+ 爆款 3D / 动画频道的视觉风格」（Vox、Kurzgesagt、Fern、3Blue1Brown 等）做成 Claude Code / Codex / Antigravity / Cursor 的 skill：用纯 Three.js + Canvas 代码复刻画面，不调视频生成模型。

- 亮点：12-06 建仓、12-18 仍在提交；解说视频的成本从「按秒计费的生成」变成「一次性写代码渲染」，适合数据可视化、产品发布、科普类无脸频道。
- 注意：复刻的是版式与动效语言，不是原频道素材；复杂运镜仍要手调，产出是代码工程与渲染脚本，不是成片。
- 链接：https://github.com/doorlessai/explainer-video
- 收录：2026-12-18
- 更新：2026-12-25

### scrolltide/ai-studio-skill — 1,855 ★
给「滚动即叙事」型网站用的 Claude 技能：scroll film、分层视差、自绘路径三类效果，取自 Scrolltide 真实项目的源码，并在桌面与手机两端的滚动检查点做了验收。

- 亮点：不是「给我加个动画」式的泛提示，而是按滚动位置分段给出可跑的前端代码；移动端滚动卡顿这类坑已写进 skill 的检查项。
- 注意：偏营销落地页场景，后台、表单类页面收益有限；依赖现代 CSS 与前端动画库的工程环境。
- 链接：https://github.com/scrolltide/ai-studio-skill
- 收录：2026-12-18
- 更新：2026-12-25

### maobao-ai/banana3-25d-parallax — 1,392 ★
把一张平面图变成 60fps 2.5D 视差短片的 skill：用 Nano Banana 3 的原生 RGBA 分层，配合「原始像素嫁接」（SSIM 校验）、6.3 倍多进程渲染与 5 组机位预设。

- 亮点：12-09 建仓、12-18 仍在提交；先把前景 / 中景 / 背景拆层再推镜头，比「整图加个透视」更接近真实运镜，拆层后与原图逐块对齐。
- 注意：输入图质量决定上限，主体边缘复杂的图需要人工修分层；输出是视频，仍需 ffmpeg 环境。
- 链接：https://github.com/maobao-ai/banana3-25d-parallax
- 收录：2026-12-18
- 更新：2026-12-25

### JuliusBrussee/caveman — 128,597 ★
让编码 agent"少废话"的 skill + 本地代理：答案更短、工具输出更小，同时保留原始内容可回滚。

- 亮点：目标是省 token 而不是换模型——同模型下把上下文压小；仓库给出 Terminal-Bench 4 自测（对标 Codex 每解一题便宜约 21%），并附 Caveman Code 桌面版把多家 agent 装进一个窗口。
- 注意：benchmark 为作者自测、样本有限（如 90/192 解题数），只能当方向参考；压缩后再回读原文有额外成本。
- 链接：https://github.com/JuliusBrussee/caveman
- 收录：2026-12-16
- 更新：2026-12-25

### blader/humanizer — 84,163 ★
把"AI 味"从文本里删掉的 agent skill：套话开场、三段式排比、过度破折号、空泛总结都在清除范围。

- 亮点：单点能力、装完即用，适合对外文案与中英双语的终稿清洗；中文变体 humanizer-zh 已被国内社区列入"最值得装的十个 Skill"。
- 链接：https://github.com/blader/humanizer
- 收录：2026-12-15
- 更新：2026-12-25

### Imbad0202/academic-research-skills — 61,606 ★
学术研究全链路 skill 套件：检索选题 → 写作 → 评审 → 修订 → 定稿，把论文流程拆成可调用的阶段技能。

- 亮点：13 种语言 README，带 Zenodo DOI 与版本号（v3.24.x），更新频繁；`/plugin marketplace add` 一条命令装进 Claude Code。
- 注意：CC BY-NC 4.0，商用需另行授权。
- 链接：https://github.com/Imbad0202/academic-research-skills
- 收录：2026-12-15
- 更新：2026-12-25

### morluto/rea — 509,701 ★
把逆向分析装进 agent：本地读取原生二进制、Electron / JS、.NET 程序集与网站，讲清某个功能是怎么实现的。

- 亮点：`npx rea-agents setup` 自动注册 MCP 连接与调查 skill；可复用已有的 Hopper / Ghidra / IDA，分析全程在本地。
- 注意：面向逆向与安全研究，先确认被测对象的授权范围。
- 链接：https://github.com/morluto/rea
- 收录：2026-11-26
- 更新：2026-12-25

### kajisho5/ffmpeg-skill — 18,634 ★
给编码 agent 用的本地视频编辑器，42 个 FFmpeg 工具封装成机器可读契约，附 MCP server。

- 亮点：切割、字幕、转码可用一句话调用，输出可验证。
- 链接：https://github.com/kajisho5/ffmpeg-skill
- 收录：2026-11-26
- 更新：2026-12-25

### Agents365-ai/drawio-skill — 11,469 ★
自然语言、代码、Terraform / K8s / SQL / OpenAPI 转可编辑 drawio 架构图。

- 亮点：支持增量同步、漂移对比，可导出 HTML / PPTX / Mermaid，架构图能进 CI。
- 链接：https://github.com/Agents365-ai/drawio-skill
- 收录：2026-11-26
- 更新：2026-12-25

### op7418/guizang-social-card-skill — 8,639 ★
小红书图文与公众号封面成套产出。

- 亮点：28 种版式、10 套主题，单文件 HTML 直接渲成 PNG，做图不靠试提示词。
- 链接：https://github.com/op7418/guizang-social-card-skill
- 收录：2026-11-26
- 更新：2026-12-25

### heydamir/unslop — 33,444 ★
把「一眼 AI 感」的界面重做成有设计感的成品：喂进 Claude 一段 vibecoded UI，它按设计规范改写。

- 亮点：README 给的是诊断清单和改造步骤，适合当设计审稿的第二双眼睛。
- 链接：https://github.com/heydamir/unslop
- 收录：2026-11-27
- 更新：2026-12-25

### patch-gg/pixelfx — 13,952 ★
244 种像素艺术特效，每种都是一小段可读代码，另附一个 Claude Code skill 让 agent 直接调用。

- 亮点：不是滤镜参数堆砌，效果以代码为单位，可复用也可改；做像素风、复古游戏美术时省掉手搓 shader。
- 链接：https://github.com/patch-gg/pixelfx
- 收录：2026-11-27
- 更新：2026-12-25

### mromidev/claude-animated-shorts — 7,636 ★
免费 Claude skill：用 three.js 在 3D 世界里驱动 2D 角色，产出短视频动画。

- 注意：末次提交 2026-11-01，属于「能跑但迭代放缓」，用前先翻 issues 看已知问题。
- 链接：https://github.com/mromidev/claude-animated-shorts
- 收录：2026-11-27
- 更新：2026-12-25

### DietrichGebert/ponytail — 218,883 ★
让 agent 像「屋里最懒的资深工程师」那样思考：先看仓库里已经有什么，能不写的代码就不写。

- 亮点：Claude Code 实测（39 个任务、Opus 5.5，各跑 5 次）代码量 -53%、耗时 -41%、成本 -26%、token -45%；`/ponytail-review` 按改动审查、`/ponytail-audit` 全库审查。
- 注意：它的「懒」有明确边界——校验、错误处理、安全、无障碍不在删减范围内。
- 链接：https://github.com/DietrichGebert/ponytail
- 收录：2026-11-28
- 更新：2026-12-25

### Graphify-Labs/graphify — 164,357 ★
Claude Code 里的 `/graphify` 技能：把代码、PDF、Markdown、截图、白板照片甚至外文图片读成一张知识图谱。

- 亮点：真正多模态（靠 Claude 视觉抽概念与关系），查询比直接读原始文件省 token（作者称 71.5×），图持久化。
- 注意：需要 Claude Code + Python 3.10+，PyPI 包名是 `graphifyy`（双 y），CLI 仍叫 `graphify`。
- 链接：https://github.com/Graphify-Labs/graphify
- 收录：2026-11-29
- 更新：2026-12-25

### DeadInternetStudios/100x-engineer-skill — 9,325 ★
前 Cursor 工程师维护的编码 agent skill：把需求切成小块、逐块做形式化验证，再检查各块能否协同。

- 亮点：直击「agent 说做完了、打开只算勉强能跑」的最后一公里；MIT 许可，带 CI 与 OpenSSF Scorecard。
- 链接：https://github.com/DeadInternetStudios/100x-engineer-skill
- 收录：2026-12-02
- 更新：2026-12-25

### sybil-solutions/inference-optimisation-skill — 3,852 ★
本地 LLM 服务提速用的 agent skill，覆盖单并发/多并发 decode、投机解码、prefill、KV cache、启动与首 token 时延。

- 亮点：不是罗列启动参数，而是给出「先算理论上限 → 一次只改一项 → 交错对照测量 → 长上下文回归把关」的爬山流程。
- 链接：https://github.com/sybil-solutions/inference-optimisation-skill
- 收录：2026-12-02
- 更新：2026-12-25

### mvanhorn/last30days-skill — 87,212 ★
一句话让 agent 去 Reddit、X、YouTube、Hacker News、Polymarket 和网页上把某个话题近 30 天的讨论捞回来。

- 亮点：多源并行检索 + 原文回链，比单站搜索少漏关键讨论；Claude Code / Codex 等宿主均可 `npx skills add` 安装。
- 注意：依赖各站点可访问性与平台限流，摘要里的数字与结论仍要自己点开原文核。
- 链接：https://github.com/mvanhorn/last30days-skill
- 收录：2026-12-03
- 更新：2026-12-25

### scenario-labs/skills — 6,012 ★
Scenario 官方的技能集：让 agent 通过 Scenario MCP 直接产出可商用的图像、视频、音频与 3D 资产。

- 亮点：技能先替你选模型、先报价再生成，避免「跑完才发现贵」；MIT，12-02 仍有提交。
- 链接：https://github.com/scenario-labs/skills
- 收录：2026-12-04
- 更新：2026-12-25

### xikhar/papercraft — 5,205 ★
把任何主题做成「立体纸艺弹出书」风格的 agent skill：印刷卡纸、折页铰链、纸层阴影、移轴微距镜头。

- 亮点：不是提示词模板而是带可运行代码的方法包（three.js + capture.py），支持 16:9 / 9:16 / 4:5 / 4K 多规格。
- 注意：风格强绑定，适合做视觉差异化，不适合通用网页改版。
- 链接：https://github.com/xikhar/papercraft
- 收录：2026-12-05
- 更新：2026-12-25

### erkamyaman/unslop-anything — 5,174 ★
专门治「一眼 AI」的 agent skill：37 条检测规则 + 一个命令，把紫色渐变、假数据、堆 emoji 的界面改回原生观感。

- 亮点：结论来自 500 万条应用评论的实证研究（仓库内 research/），零依赖，`npx unslop-anything` 即用。
- 注意：偏 UI / 文案层面的「去 AI 味」，与已收录的 heydamir/unslop 属同类不同实现，可按团队口味二选一。
- 链接：https://github.com/erkamyaman/unslop-anything
- 收录：2026-12-05
- 更新：2026-12-25

### Leonxlnx/taste-skill — 132,824 ★
给编码 agent 装「审美」的技能：art direction、参考图取舍、界面质感判断，让 agent 不只是把功能堆出来。

- 亮点：配套桌面版 TasteCode（免费开源）；MIT；适合前端 / 视觉产出类任务。
- 链接：https://github.com/Leonxlnx/taste-skill
- 收录：2026-12-08
- 更新：2026-12-25

### xikhar/pixelcore — 3,507 ★
把像素风游戏与动画做成一个 skill：描述场景即可产出像素画面、精灵图与帧动画素材。

- 亮点：12-05 建库，5 天冲到 2,125 星；与同作者已收录的 papercraft 同属「视觉风格 skill」。
- 链接：https://github.com/xikhar/pixelcore
- 收录：2026-12-09
- 更新：2026-12-25

### mocasus/unprompted — 745 ★
给编码 agent 的「设计方向协议」：7 套过 WCAG 校验的页面原型、Tailwind v4 / shadcn 导出器、67 项证据检查与自动修复。

- 亮点：主打 anti-slop——先定设计方向再写代码，产出要过可检查的证据门槛。
- 注意：与已收录的 taste-skill、ui-ux-pro-max-skill 目标重叠，差异在「可执行检查 + MCP 工具化」。
- 链接：https://github.com/mocasus/unprompted
- 收录：2026-12-09
- 更新：2026-12-25

### sidharthrajaram/walle — 655 ★
给 Claude Code / Codex 收尾的清理工具：把 agent 跑完留下的快照、临时产物与 worktree 残留扫出来清掉。

- 亮点：全本地执行；正面回应「agent 把磁盘塞满」这类没人愿意手清的问题。
- 链接：https://github.com/sidharthrajaram/walle
- 收录：2026-12-09
- 更新：2026-12-25

### google-labs-code/design.md — 30,217 ★
Google Labs 的 DESIGN.md 格式规范：用 YAML front matter 写设计 token（颜色、字体、圆角、间距），再用散文写「为什么这么定」。

- 亮点：token 给精确值、散文给判断依据，补的正是「agent 每次都把品牌色写歪」的短板；README 附完整的 Heritage 主题示例。
- 注意：是格式规范而非成品样式库，tokens 要自己填。
- 链接：https://github.com/google-labs-code/design.md
- 收录：2026-12-12
- 更新：2026-12-25

### emilkowalski/skills — 67,663 ★
Emil Kowalski（Sonner、Vaul 作者）公开的设计工程技能集：动效、组件手感与交互细节。

- 亮点：作者是前端交互细节的一线实践者，技能围绕 animation / motion 怎么落地；Markdown 组织，Claude Code / Codex / Cursor 可装。
- 注意：个人维护，偏 Web 前端与动效，后端与数据类任务用不上。
- 链接：https://github.com/emilkowalski/skills
- 收录：2026-12-13
- 更新：2026-12-25

### nexu-io/opengame — 7,634 ★
把「做游戏」打包成 agent skill：Unity / Unreal 两条链路对接 Claude Code、Codex、DeepSeek 等 20+ 宿主，附 100+ 可 remix 的爆款小游戏。

- 亮点：出片即上架——3D 与小游戏可发布到 TapTap、微信、抖音、Telegram、itch.io，playable ads 覆盖 9 个广告网络（AppLovin、Meta、TikTok 等）；12-14 仍在提交。
- 注意：偏向商业化投放链路（playable ads、买量素材），个人做 demo 时这部分用不上。
- 链接：https://github.com/nexu-io/opengame
- 收录：2026-12-14
- 更新：2026-12-25

### clipy-recorder/clipy — 5,216 ★
AI 原生录屏器：录屏同时把口述转成 transcript，连同关键时刻与截图一起交给 Claude Code / Codex / Cursor。

- 亮点：标签同时挂 `claude-code-plugin` 与 `mcp-server`，agent 拿到的是「文字 + 定位到秒的截图」而不是一个视频文件；Rust + Tauri，本地优先。
- 注意：fork 数（约 4.6k）高于 star，热度存疑，先自用一周再决定是否进日常流。
- 链接：https://github.com/clipy-recorder/clipy
- 收录：2026-12-14
- 更新：2026-12-25

### davila7/claude-code-templates — 35,201 ★
Claude Code 组件注册表 + CLI：agents、commands、skills、hooks、MCP 与 settings 都能按模板装，配套站点 aitmpl.com 在线浏览。

- 亮点：MIT，12-15 仍有提交；解决「装一个 skill 要手抄目录结构」的问题，模板可整包拉取也支持按需挑选，适合批量配环境。
- 注意：它收录的是模板而不是质量审核过的技能，装前仍需自己看 SKILL.md；与 VoltAgent 那类目录的区别是「能装」而不只是「能看」。
- 链接：https://github.com/davila7/claude-code-templates
- 收录：2026-12-15
- 更新：2026-12-25

### AgriciDaniel/claude-seo — 36,771 ★
Claude Code 的开源 SEO 审计插件：30 个子技能 + 20 个专家 agent，覆盖技术 SEO、Core Web Vitals、E-E-A-T、Schema.org、GEO（被 AI 搜索引用）、本地与电商 SEO。

- 亮点：MIT，仓库自带 4,700+ 条测试；做成命令式流程（先 audit 再 fix）而不是一整段大提示词，结果可复跑比对。
- 注意：审计依赖目标站点可公开抓取，需要登录的页面拿不到数据；GEO 部分给的是方法论，不保证被哪个模型引用。
- 链接：https://github.com/AgriciDaniel/claude-seo
- 收录：2026-12-15
- 更新：2026-12-25

### TiElixir/blender-anything — 2,072 ★
把一个地点的手机实拍视频还原成 Blender 里真实尺寸的 3D 场景：skill 先量尺寸再建模，并明确标出哪些尺寸是猜的。

- 亮点：「先测量、把猜测标注出来」的写法少见，出了偏差能追到哪一步是估的；12-16 新建，12-18 仍在提交。
- 注意：依赖拍摄覆盖度，遮挡多的角落仍靠推断；输出是 Blender 场景，材质、优化与落地渲染要自己做。
- 链接：https://github.com/TiElixir/blender-anything
- 收录：2026-12-21
- 更新：2026-12-25

### kalil0321/reverse-api-engineer — 8,805 ★
把网站逆向成带类型的 API 客户端：agent 或人工浏览目标站点、抓 HAR 流量，模型据此生成 Python / TS / Go / Java / C# / PHP / Ruby / C / PowerShell 等语言的可用客户端。

- 亮点：省掉开 DevTools 抄 cURL、再手拼客户端的一整段活；MIT，`uv tool install reverse-api-engineer` 或 pip 可装，另有桌面版 RAE Desktop；2026-12-23 仍在提交。
- 注意：只用于自有或已授权站点；站点改版要重跑，生成代码里的鉴权与限流仍需人工审。
- 链接：https://github.com/kalil0321/reverse-api-engineer
- 收录：2026-12-24
- 更新：2026-12-25


## 候选待观察
### microsoft/FreeHand — 14,378 ★
微软官方 11-17 开源的 agent harness：把「苦教训」用在脚手架本身——只用一个 bash 工具、约 200 词提示词、让模型自己管上下文，另配上下文 / 成本 / 时间三块表。

- 亮点：官方一手的反向实验，主张预设工作流帮弱模型、却拖住前沿模型；12-18 仍在提交，可当作「少即是多」的对照实现。
- 注意：形态是终端 agent harness，不是 skill 本体，放此仅作观察；要接 Claude Code 的 skill 体系需另配。
- 链接：https://github.com/microsoft/FreeHand
- 收录：2026-12-18
- 更新：2026-12-25

### athola/claude-night-market — 361 ★
23 个 Claude Code 插件集合：TDD 强制钩子、git / PR 工作流、spec-driven 开发。

- 状态：更新活跃但体量小，暂列候选。
- 链接：https://github.com/athola/claude-night-market
- 收录：2026-11-26
- 更新：2026-12-25

### alchaincyf/nuwa-skill — 41,151 ★
中文社区的「蒸馏一个人」skill：把某个人的心智模型、决策启发式、表达 DNA 拆成可复用技能，而不是模仿口头禅。

- 亮点：中文文档完整，12-10 有提交；对做「专家分身」类 skill 的结构（模型 / 启发式 / 表达层）参考价值高。
- 注意：涉及真人画像，商用前先确认肖像与语料授权。
- 链接：https://github.com/alchaincyf/nuwa-skill
- 收录：2026-12-14
- 更新：2026-12-25

### Misakago/banana-live2d-studio — 4,004 ★
WebGL2 的 Live2D 虚拟形象工作室：本地人脸追踪、物理、角色包、创作工具，标签带 `agent-skills` 与 `nano-banana-3`。

- 亮点：12-14 仍在更新；把「角色一致性」做成一整套前端 + skill 的组合，适合当虚拟形象的二次开发底座。

- 注意：主体是前端工作室而非纯 skill，skill 侧文档还薄，先进候选待观察。
- 链接：https://github.com/Misakago/nano-live2d-studio
- 收录：2026-12-14
- 更新：2026-12-25
