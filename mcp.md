# MCP 服务器与工具

> 官方 MCP server、高星实用 server，以及 MCP 调试 / 评测 / 索引工具。
> 维护：每天 06:30 / 18:30 增量追加；Star 为最近一次采集值（2026-12-23 或之后），本轮刷新项标注「更新：2026-12-26」。

## 官方 server

### google/mcp — 4,803 ★
Google 官方 MCP 入口仓：一份清单收齐 Google 托管的远程 MCP（BigQuery、Cloud SQL、Bigtable、Spanner、Firestore、GKE、Cloud Run、Cloud Storage、Maps、Security Operations 等），外加开源 server 与部署到 Google Cloud 的指引。

- 亮点：远程 server 由 Google 托管、按端点开关，不必自己搭；开源侧覆盖 Workspace、Firebase、gcloud CLI、Analytics、Genmedia（Imagen / Veo）与 MCP Toolbox for Databases；Apache-2.0，12-19 仍有提交。
- 注意：远程 server 多绑 GCP 项目与 IAM，需先开通对应 API 并授权；仓库只是入口与文档，具体工具清单以各产品文档与 supported-products 页为准。
- 链接：https://github.com/google/mcp
- 收录：2026-12-25

### modelcontextprotocol/rust-sdk — 4,277 ★
MCP 官方 Rust SDK（与社区协作维护）：用 Rust 写 MCP server 与 client，仓库含协议类型、Transport 实现与示例。

- 亮点：官方仓库、12-24 仍有提交；把 JSON-RPC、初始化握手与能力协商这些易错细节收进类型系统，适合要塞进现有 Rust 服务或做单二进制 server 的场景。
- 注意：官方 SDK 保证协议一致性，不保证示例与周边生态齐全（TypeScript / Python 那边文档更多）；具体版本特性与破坏性变更看 releases。
- 链接：https://github.com/modelcontextprotocol/rust-sdk
- 收录：2026-12-25

### modelcontextprotocol/ext-skills — 896 ★
MCP 官方 Skills 扩展（`io.modelcontextprotocol/skills`）的规范仓：SEP-2640 已 Final，写在 2026-07-28 版基础协议之上，含扩展规范原文、决策日志与客户端支持矩阵。

- 亮点：想让自己 server 像 Shopify / Atlassian 那样「工具带打法一起发」，这里是一手依据；扩展处于 Beta 生命周期，改动以带日期的决策条目记录，可追溯。
- 注意：只有规范与工作组文档，不含可直接跑的 server 实现；客户端是否支持要查 client-matrix，别假设全平台可用。
- 链接：https://github.com/modelcontextprotocol/ext-skills
- 收录：2026-12-16
- 更新：2026-12-25

### awslabs/iam-policy-autopilot — 512 ★
AWS 官方开源的 IAM 策略静态分析工具，CLI 与 MCP server 双形态，让编码 agent 直接产出可迭代的最小权限策略基线。

- 亮点：官方维护，读代码推断所需 IAM action 再生成可改的基线策略；对"agent 图省事给 `*:*`"这类事故是硬约束。
- 注意：只覆盖 AWS IAM 语义，跨云不适用；生成结果仍需人工收敛到实际调用面。
- 链接：https://github.com/awslabs/iam-policy-autopilot
- 收录：2026-12-16
- 更新：2026-12-25

### modelcontextprotocol/mcpb — 2,204 ★
MCP 官方的 Desktop Extensions 格式与 CLI（`.mcpb` 包）：把本地 MCP server 打成一键双击安装的桌面扩展。

- 亮点：省掉"改 JSON 配置 + 填绝对路径"的安装环节，适合把自建 server 分发给不写代码的同事。
- 注意：仓库最近提交停在 2026-05，属早期草案；安装分发能力已被 registry / ext-apps 部分覆盖，接入前先核对是否仍匹配当前规范。
- 链接：https://github.com/modelcontextprotocol/mcpb
- 收录：2026-12-15
- 更新：2026-12-25

### microsoft/playwright-mcp — 41,451 ★
微软官方浏览器自动化 MCP，让 agent 真实操作网页而不是"想象网页"。

- 适用：抓取、表单填写、页面回归验证。
- 链接：https://github.com/microsoft/playwright-mcp
- 收录：2026-11-26
- 更新：2026-12-25

### awslabs/mcp — 10,063 ★
AWS 官方 MCP servers 集合，覆盖文档、成本、基础设施等。

- 状态：持续更新（当日有提交）。
- 链接：https://github.com/awslabs/mcp
- 收录：2026-11-26
- 更新：2026-12-25

### ChromeDevTools/chrome-devtools-mcp — 64,683 ★
Chrome DevTools 团队的官方 MCP：把 Performance 面板、网络请求、控制台、堆快照暴露给编码 agent。

- 亮点：性能剖析和页面回归从"看截图猜"变成可读的 trace 与请求记录；调试真实浏览器而不是模拟环境。
- 链接：https://github.com/ChromeDevTools/chrome-devtools-mcp
- 收录：2026-11-26
- 更新：2026-12-25

### github/github-mcp-server — 35,535 ★
GitHub 官方 MCP server：仓库、Issue、PR、代码搜索全流程。

- 亮点：官方维护，工具按 toolsets 分组，可开只读模式收紧权限；本仓库的每日写入即用它完成。
- 链接：https://github.com/github/github-mcp-server
- 收录：2026-11-26
- 更新：2026-12-25

### modelcontextprotocol/python-sdk — 25,233 ★
MCP 官方 Python SDK，写 server / client 的参考实现。

- 亮点：`FastMCP` 装饰器直接定义工具，跟规范最快；自己写 server 先看这里再找第三方。
- 链接：https://github.com/modelcontextprotocol/python-sdk
- 收录：2026-11-26
- 更新：2026-12-25

### modelcontextprotocol/servers — 93,168 ★
MCP 官方参考 servers 仓库：filesystem、git、fetch、memory、time 等基础 server 的规范实现。

- 亮点：写自己的 server 前先读这里的实现——工具定义、错误处理、传输层都贴着规范走；官方维护。
- 链接：https://github.com/modelcontextprotocol/servers
- 收录：2026-11-27
- 更新：2026-12-25

### googleapis/mcp-toolbox — 17,361 ★
Google 官方开源的数据库 MCP server（原 genai-toolbox，已正式改名）：把 agent 直接连到企业数据库。

- 亮点：两种用法——开箱即用的通用工具（`list_tables`、`execute_sql`）可直接接 Gemini CLI、Antigravity、Claude Code、Codex；也能当自建工具框架，内置连接池、IAM 鉴权与 OpenTelemetry 观测。
- 注意：通用工具对库的权限偏大，接生产库前先收窄成自定义工具。
- 链接：https://github.com/googleapis/mcp-toolbox
- 收录：2026-11-28
- 更新：2026-12-25

### 例外：Skills over MCP（官方大发布，2026-11-24）— 官方公告
Anthropic 在 MCP 两周年（11-24）宣布 Skills over MCP 进入公测：MCP server 可以随工具一起发布 skills，Claude 按需加载；同期 Tasks 与 Elicitation 转正式可用。

- 亮点：连接器从「给一张工具清单」变成「自带操作手册」，skill 随 server 更新、用户无需单独安装；Elicitation 让删库、扣费这类操作前必须停下来确认。
- 注意：公测对 Pro / Max / Ultra 默认开启，Team 需管理员打开；自建 server 不扫描。
- 链接：https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
- 收录：2026-11-27
- 更新：2026-12-22
- 放宽理由：官方一手公告（claude.com，2026-11-24），属 MCP 协议层面的大版本能力上线，按 v7 规则「官方大发布」放宽 1 条，当日合计 12 条。

### PrefectHQ/fastmcp — 29,099 ★
Prefect 官方维护的 MCP 应用框架：装饰器定义工具，schema、参数校验与文档自动生成，server / client / 交互式 App 三件套齐全。

- 亮点：FastMCP 1.0 已被并入 MCP 官方 Python SDK，独立版仍每天百万级下载；给个 URL 就完成传输协商、鉴权与协议生命周期。
- 注意：SSO、工具级 RBAC、审计这些企业治理在商业化的 FastMCP Gateway 里，不在开源仓库。
- 链接：https://github.com/PrefectHQ/fastmcp
- 收录：2026-11-29
- 更新：2026-12-25

### apify/apify-mcp-server — 22,421 ★
Apify 官方 MCP server：一次接入就能让 agent 调用 Apify Store 上数千个现成 Actor，做抓取、数据提取、SERP 监控与浏览器自动化。

- 亮点：agent 可以先查某个 Actor 的输入字段与价格再决定跑哪个；支持 OAuth 托管与本地 stdio 两种接法。
- 注意：Actor 按平台用量计费，批量跑之前先看额度；API token 当密码保管。
- 链接：https://github.com/apify/apify-mcp-server
- 收录：2026-11-29
- 更新：2026-12-25

### cloudflare/mcp — 1,308 ★
Cloudflare 官方 MCP server：用一个极省 token 的入口覆盖整个 Cloudflare API，2500 个端点压到约 1 千 token。

- 亮点：走 Code Mode 思路——只暴露 3 个工具，让模型写代码去调 API；托管端点是 `https://mcp.cloudflare.com/mcp`。
- 注意：本质是「写代码调 API」，动作范围等于你授权的那枚 token，建议单建只含所需 scope 的 Token。

- 链接：https://github.com/cloudflare/mcp
- 收录：2026-11-30
- 更新：2026-12-25

### vercel/next-devtools-mcp — 839 ★
Vercel 官方的 Next.js DevTools MCP：把正在跑的 Next.js 16+ dev server 的构建错误、路由与日志直接接给编码 agent。

- 亮点：定位是「薄连接器」——自动发现本地 dev server，代理其自带的 `/_next/mcp` 端点；另带两个网关，指到版本对齐的文档与 vercel-labs 的 agent-browser CLI。
- 注意：必须 Next.js 16+ 且 dev server 在跑才有效，Node 需 20.19+。

- 链接：https://github.com/vercel/next-devtools-mcp
- 收录：2026-11-30
- 更新：2026-12-25

### modelcontextprotocol/registry — 7,600 ★
MCP 官方注册表服务，相当于 MCP server 的「应用商店」：客户端从这里拉取可发现、可信任的 server 列表。

- 亮点：Registry API 已 freeze 到 v0.1；发布走 `mcp-publisher` CLI 与 server.json，发布时与每日扫描都接 OSV.dev 恶意包检查。
- 注意：仍处 preview 往 GA 过渡，期间可能有数据重置。
- 链接：https://github.com/modelcontextprotocol/registry
- 收录：2026-12-01
- 更新：2026-12-25

### modelcontextprotocol/ext-apps — 3,292 ★
MCP Apps 官方规范与 SDK：让 MCP server 返回可在对话里内联渲染的交互 UI（图表、表单、看板、播放器）。

- 亮点：一套 UI 在 Claude、ChatGPT 等兼容宿主通用；npm 包 `@modelcontextprotocol/ext-apps`，Apache-2.0。
- 注意：需要宿主实现 MCP Apps，未实现的客户端只会看到降级文本。
- 链接：https://github.com/modelcontextprotocol/ext-apps
- 收录：2026-12-01
- 更新：2026-12-25

### firecrawl/firecrawl-mcp-server — 8,136 ★
Firecrawl 官方 MCP server：把 search、scrape、crawl、map、extract 这些网页取数动作直接交给 agent，返回干净的 Markdown 或结构化字段。

- 亮点：官方维护、跟着 Firecrawl API 同步升级；支持批量抓取、站点地图与结构化抽取。
- 注意：按 Firecrawl 额度计费，批量 crawl 前先看配额；抓取前确认目标站条款与 robots 限制。
- 链接：https://github.com/firecrawl/firecrawl-mcp-server
- 收录：2026-12-03
- 更新：2026-12-25

### apache/gravitino — 3,522 ★
Apache Gravitino 官方博客公布的 MCP Gateway 0.1.0（首个版本）：给一堆 MCP server 加一个统一入口，人登录一次，身份就被带到后面每个 server。

- 亮点：一次 OAuth 登录，按 server 分别下发调用方自己的 token、RFC 8693 token exchange 或 Entra ID on-behalf-of；管理员在一处决定谁能用哪个 server。
- 注意：仍是 beta，配置与 API 后续可能改；服务账号用的 workload identity 也要单独管。
- 链接：https://github.com/apache/gravitino
- 收录：2026-12-03
- 更新：2026-12-25

### exa-labs/exa-mcp-server — 5,372 ★
Exa 官方 MCP server：把语义搜索与网页抓取交给 agent，拿到的是可选正文、可直接引用的结果。

- 亮点：官方维护、跟 Exa API 同步升级；检索按语义而非关键词，MIT。
- 链接：https://github.com/exa-labs/exa-mcp-server
- 收录：2026-12-04
- 更新：2026-12-25

### 1Panel-dev/mcp-1panel — 174 ★
1Panel 官方的 MCP server：让 agent 直接管服务器面板，查仪表盘、系统信息、站点、证书、应用与数据库，也能建站、装 OpenResty / MySQL。

- 亮点：运维动作从「点面板」变成对话式调用；Go 单二进制，stdio 与 SSE 两种传输。
- 注意：GPL-3.0；带写操作（建站、装应用），先接到测试面板验证再上生产。
- 链接：https://github.com/1Panel-dev/mcp-1panel
- 收录：2026-12-04
- 更新：2026-12-25

### google/mcp-security — 557 ★
Google 官方安全运营与威胁情报 MCP server 集合：SecOps、SOAR、GTI、Security Command Center 各自独立启用。

- 亮点：除自托管 server 外还有 Google 托管的远程 MCP（SecOps），企业侧不必自己运维。
- 链接：https://github.com/google/mcp-security
- 收录：2026-12-06
- 更新：2026-12-25

### timescale/pg-aiguide — 1,899 ★

Timescale 官方的 PostgreSQL 知识服务：同一份内容可当 Agent Skill、公共 MCP server 或 Claude Code 插件使用。
- 亮点：按版本语义检索 PostgreSQL 官方手册，并附带一套 Postgres 最佳实践 skills；`npx skills` 可装进 40+ 客户端。
- 链接：https://github.com/timescale/pg-aiguide
- 收录：2026-12-07
- 更新：2026-12-25

### microsoft/mcp — 3,952 ★
微软官方 MCP Server 的工程母仓：核心库、测试框架、发布流水线与工具链集中在这里，各 server 的 README / 源码 / CHANGELOG 按表格分列。

- 注意：它不是「一个 server 装所有能力」的聚合包，而是微软各 MCP server 的统一工程仓。
- 链接：https://github.com/microsoft/mcp
- 收录：2026-12-08
- 更新：2026-12-25

### modelcontextprotocol/modelcontextprotocol — 10,004 ★
MCP 规范本体：协议 spec、schema（当前 `schema/2026-07-28`）与官方文档站源码。

- 亮点：判断某个「MCP 新特性」是草案还是正式，回到这里的 spec 与 SEP 最可靠；改规范只能走 working group + SEP。
- 链接：https://github.com/modelcontextprotocol/modelcontextprotocol
- 收录：2026-12-08
- 更新：2026-12-25

### modelcontextprotocol/typescript-sdk — 13,973 ★
MCP 官方 TypeScript SDK（server + client 双端），与已收录的 python-sdk 并列，是 Node / Bun / Deno 侧写 MCP server 的基线实现。

- 亮点：stdio 与 Streamable HTTP 两种传输、Zod 校验的 tool schema、可直连 Inspector 调试。
- 链接：https://github.com/modelcontextprotocol/typescript-sdk
- 收录：2026-12-10
- 更新：2026-12-25

### openai/mcpfs — 4,231 ★
OpenAI 官方开源的 MCP 文件系统工具（Rust，Apache-2.0），给 agent 提供受控的读取、写入、列目录与搜索。

- 亮点：官方一手的文件系统 server 实现，单二进制、依赖少，适合当「本地文件访问」的基线；12-01 建库即放出。
- 注意：文件系统类 server 权限面最大，接之前先限定可访问根目录。
- 链接：https://github.com/openai/mcpfs
- 收录：2026-12-11
- 更新：2026-12-25

### openai/mcp-extensions — 1,252 ★
OpenAI 官方的 MCP 扩展规范：在 MCP 之上补 ChatGPT 侧的入口能力——侧边栏入口、自定义文件查看器、composer @ 提及、带缩略图选择的表单。

- 亮点：官方同时给出 spec 与可试玩的 Bits & Bolts 示例，把「MCP app 怎么像一个原生功能」讲清楚了。
- 注意：ChatGPT 专属扩展，不是 MCP 标准本身，换宿主后这些入口不生效。
- 链接：https://github.com/openai/mcp-extensions
- 收录：2026-12-12
- 更新：2026-12-25

### openai/tunnel-client — 716 ★
OpenAI 官方的 Secure MCP Tunnel 客户端：把跑在私有网络或 localhost 的 MCP server 安全接到云端，不必把服务暴露到公网。

- 亮点：正中企业接 MCP 最常见的卡点——内网工具不上公网也要被 agent 调用；隧道入口握在自己手里。
- 注意：只负责连通，鉴权、最小权限与审计仍要在 server 侧自己做。
- 链接：https://github.com/openai/tunnel-client
- 收录：2026-12-12
- 更新：2026-12-25

### google/three-live — 646 ★
Google 官方开源的沙箱化 Three.js 运行时，面向 AI、移动端与 CAD 场景，提供 MCP 工具与参数化建模套件。

- 亮点：把 3D 场景变成 agent 能调的工具集，而不是让模型凭空写 three.js 代码；沙箱内执行。
- 注意：新库、文档偏薄，先按示例跑通再评估能否进生产。
- 链接：https://github.com/google/three-live
- 收录：2026-12-12
- 更新：2026-12-25

### microsoft/DebugMCP — 599 ★
微软官方的 VS Code 调试器 MCP：给 agent 真正的断点、单步与变量检视，而不是让它读日志猜。

- 亮点：官方组织维护；断点 / 步进 / 表达式求值是 IDE 调试器的原生能力，排 bug 时能让 agent 停在出错那一行看状态。
- 注意：需本地装 VS Code 扩展，面向 Copilot / Cursor 等宿主；调试会话会真的执行代码，别对着生产环境开。
- 链接：https://github.com/microsoft/DebugMCP
- 收录：2026-12-13
- 更新：2026-12-25

### awslabs/cli-agent-orchestrator — 2,034 ★
AWS 官方多 CLI 编排器（CAO）：一个 supervisor 把任务拆给 Claude Code / Kiro CLI / Codex 等专业 agent，可并行也可串行，PyPI 直装。

- 亮点：官方维护、12-15 仍有提交；给 coding CLI 补上了会话、任务队列与调度工具这一层，不用自己写 while 循环拉活。
- 注意：默认 provider 是 Kiro CLI，用 Claude Code 需按文档显式指定 provider；agent 之间共享文件，并行改同一目录会打架。
- 链接：https://github.com/awslabs/cli-agent-orchestrator
- 收录：2026-12-15
- 更新：2026-12-25

### microsoft/mcp-gateway — 947 ★
微软官方 MCP 网关：MCP server 的反向代理 + 管理面，在 Kubernetes 里做无状态请求路由、鉴权与生命周期管理。

- 亮点：请求级路由到就绪实例，adapters / tools 资源模型 + 遥测与可观测性，适合把几十个 MCP server 收成一个入口再发给 agent。
- 注意：破坏性变更——只接受 MCP `2026-07-28` 及以上的客户端与适配器，不提供旧版初始化、传输会话或协议降级，升级前先看迁移指南。
- 链接：https://github.com/microsoft/mcp-gateway
- 收录：2026-12-15
- 更新：2026-12-25

### modelcontextprotocol/access — 55 ★
MCP 官方的访问管理仓库（Infrastructure as Code）：GitHub、Google Workspace、Discord、Cloudflare 的权限，身份与角色写在 TOML 里、其余访问规则写在 TypeScript 里，PR 评审后由 Pulumi 在合并到 `main` 时生效。

- 亮点：把「谁能动这个项目」放进版本库，权限变更可 review、可回滚、有审计痕迹；想给自家 MCP 项目做权限治理，这是官方自己的一套现成范式。
- 注意：它是官方内部治理仓，不是拿来即装的 server；要借鉴得具备 Pulumi 与对应平台的管理员权限。
- 链接：https://github.com/modelcontextprotocol/access
- 收录：2026-12-17
- 更新：2026-12-25

### modelcontextprotocol/go-sdk — 5,507 ★
MCP 官方 Go SDK：提供构造与调用 MCP server / client 的包，含工具注册、传输层实现与官方示例。

- 亮点：与规范同步维护，12-14 仍有提交；Go 服务要加 MCP 入口不必自己手写 JSON-RPC 与 schema 校验。
- 注意：README 注明部分文件由 weave 自动生成、不要手改；SDK 版本跟协议版本绑定，升级前先看变更说明再动线上 server。
- 链接：https://github.com/modelcontextprotocol/go-sdk
- 收录：2026-12-17
- 更新：2026-12-25

### modelcontextprotocol/swift-sdk — 1,677 ★
MCP 官方 Swift SDK，2026-12-17 发布 1.0：在 Apple 平台与 Linux 上写 MCP server / client 的官方实现，由社区与 Apple 协作维护。

- 亮点：1.0 稳定 API 并跟进最新协议规范，官方列为 Tier 1 支持（新特性当天跟进、2 个工作日内 triage、7 天内修关键 bug）；官方一致性测试 client 与 server 均 100% 通过，可直接嵌进 iOS / macOS 应用。
- 注意：需要 Swift 6.2.3+，Apple 平台最低 macOS 15 / iOS 18；只做 Apple 生态接入时才有意义，纯 Python / TS 栈不必换实现。
- 链接：https://github.com/modelcontextprotocol/swift-sdk
- 收录：2026-12-20
- 更新：2026-12-25

### aws/neptune-memory — 163 ★
AWS 开源的图记忆 MCP server：把 agent 的决策、规则与经验写进 Amazon Neptune Analytics 图，跨会话、跨人、跨项目复用。

- 亮点：2026-12-10 官方发布；每轮对话自动采集并注入当前项目规则，决策连同理由与证据一起存，agent 按语义检索再顺着链接找关联知识，官方内部测试称比读 markdown 少用最高 80 倍上下文 token；适配 Claude Code、Codex、Cursor、Kiro 等任意 MCP 宿主。
- 注意：跑在自己的 AWS 账号并按资源计费（最小 provisioned 图约 $0.48/小时），Graph Session 空闲 15 分钟自动停、下次查询约 20 秒恢复；星数 62 属新项目，上生产前先单项目小规模验证。
- 链接：https://github.com/aws/neptune-memory
- 收录：2026-12-20
- 更新：2026-12-25

### getsentry/MobileBuildMCP — 6,685 ★
Sentry 官方的 MCP server + CLI：让 agent 直接构建、运行、调试 iOS 与 macOS 工程，把 xcodebuild 与模拟器操作包成工具。

- 亮点：官方维护、MIT 许可，提供 macOS 预编译二进制；除 MCP 外还配了 MCP Skill 与 CLI Skill 两份技能给 agent 做前置说明，Cursor / Claude Code / Codex 有现成配置片段，`npx -y mobilebuildmcp@latest mcp` 即可跑。
- 注意：只服务 Apple 平台工程，Linux 与后端项目用不上；本机仍需完整 Xcode 工具链，签名与证书问题它不替你做。
- 链接：https://github.com/getsentry/MobileBuildMCP
- 收录：2026-12-20
- 更新：2026-12-25

### IBM/mcp-context-forge — 5,068 ★
IBM 官方开源的 ContextForge：把 MCP、A2A、REST / gRPC 统一收进单一端点的注册表与网关，做集中治理、发现与可观测，另带 40+ 插件。

- 亮点：MCP server 一多就散——它把工具网关（MCP、REST、gRPC 转 MCP、TOON 压缩）、Agent 网关（A2A、OpenAI 兼容与 Anthropic 路由）、API 网关（限流、鉴权、重试）并成一层；12-22 仍有提交。
- 注意：是基础设施不是即插即用的 server，要自己部署（Docker / PyPI）；治理策略与鉴权得按自家规范配。
- 链接：https://github.com/IBM/mcp-context-forge
- 收录：2026-12-22
- 更新：2026-12-25

### awslabs/threat-modeling-mcp-server — 134 ★
AWS 官方威胁建模 MCP：把 STRIDE 流程拆成阶段状态机，含业务背景、架构、威胁主体、信任边界、资产流分析与代码安全校验，最后出报告。

- 亮点：不额外调外部 API，直接借宿主 agent 的 LLM（Amazon Q、Kiro、Cline），没有二次模型成本；提示词按阶段推进，比「一次让它想全」少漏项。
- 注意：星数不高（134），属官方窄场景工具；输出是建模结论与假设清单，仍需安全同学复核，别当成自动审计。
- 链接：https://github.com/awslabs/threat-modeling-mcp-server
- 收录：2026-12-22
- 更新：2026-12-25

### makenotion/notion-mcp-server — 4,762 ★
Notion 官方 MCP Server：让 agent 通过 Notion API 检索、读取与写入页面和数据库，把团队知识库接进编码 agent。

- 亮点：Notion 团队官方维护、MIT，12-18 仍在提交；走 Notion integration 授权，能力边界由被共享的页面决定，比自建抓取脚本更容易控权限。
- 注意：只能访问显式共享给该 integration 的页面与数据库，没共享的一律看不见；写入类工具默认可用，接生产知识库前先收窄 token 权限、先在测试库跑一遍。
- 链接：https://github.com/makenotion/notion-mcp-server
- 收录：2026-12-27

### cloudflare/mcp-server-cloudflare — 4,558 ★
Cloudflare 官方按产品拆分的远程 MCP server 集合：文档检索、容器沙箱、浏览器渲染、DEX 监测、CASB、博客检索、Demo 各一个端点。

- 亮点：官方维护；已全面切到无状态 Streamable HTTP，每个 server 在 `/mcp` 暴露，旧 `/sse` 一律返回 410 并提示新地址；多数 server 有官方托管端点（如 `docs.mcp.cloudflare.com/mcp`、`browser.mcp.cloudflare.com/mcp`），不必自建自托管。
- 注意：仓库自己说明「跨 Cloudflare API 的广谱访问」应改用 cloudflare/mcp（API MCP Server），本仓库的产品级 server 只覆盖单点能力；AI Gateway、Audit Logs、AutoRAG 三个 server 已列入弃用清单，别新接。
- 链接：https://github.com/cloudflare/mcp-server-cloudflare
- 收录：2026-12-27

### matlab/matlab-mcp-server — 2,015 ★
MathWorks 官方 MATLAB MCP Server：让 AI 应用启动 / 退出 MATLAB、写并运行 MATLAB 代码、检查代码风格与正确性。

- 亮点：官方出品；Claude Code、GitHub Copilot CLI、OpenAI Codex 三种 agent 推荐用官方 Agentic Toolkit Installer 一键配置，其它客户端按 Manual Setup 手动接；README 提供简中版本。
- 注意：本机必须装有 MATLAB 才可用，非 MATLAB 用户装了是空转；遥测默认开启，介意的话按 README 的 Telemetry 段关掉。
- 链接：https://github.com/matlab/matlab-mcp-server
- 收录：2026-12-27

## 垂直领域

### hridaya423/kelvin — 1,111 ★
Rust 写的开源 PCB 设计工具：直接打开、保存 KiCad 10 工程，六个视图同窗，并给 AI agent 提供 MCP 服务，让 agent 读原理图、改布线、跑检查。

- 亮点：GPL-3.0；0.2.5 beta 提供 macOS（已公证）与 Windows 安装包，可从 14 种其他工具导入，官网给出与 KiCad 的速度基准对比；12-25 仍在提交。
- 注意：仍是 beta，KiCad 文件兼容性以官网 compatibility 页为准；让 agent 改板前先在副本上跑，别直接改手上那份工程。
- 链接：https://github.com/hridaya423/kelvin
- 收录：2026-12-26

### HyunSeob/droidpod — 982 ★
把一个闲置 Android 手机变成远程 MCP server：一个 APK、不需要电脑、不需要 root，agent 能打开原生 App、读屏幕、回通知，走 Streamable HTTP + OAuth 2.0。

- 亮点：MIT、Android 9+；README 给的是「我错过的通知有什么」「点通知里的下载按钮」「替我给家人回一句」这类真实用法；与已收录的 agent-iphone 等 iOS 方案互补。
- 注意：依赖无障碍权限，等于把手机操作权交给 agent；暴露到公网要配 Tailscale 这类内网通道；不同 App 的通知样式会影响可操作性。
- 链接：https://github.com/HyunSeob/droidpod
- 收录：2026-12-26

### wonderwhy-er/DesktopCommanderMCP — 10,692 ★
桌面级「终端 + 文件」MCP server：在 MCP Filesystem Server 之上补搜索与替换式编辑，能跑长任务命令、管进程，并带文件预览与 Markdown 编辑 UI。

- 亮点：不吃 API token，直接用宿主客户端的订阅额度；npm 周下载量与 Smithery / Archestra 目录评分可查，12-24 仍有提交，MIT。
- 注意：等于把终端与文件系统交给模型，务必限定允许目录与命令白名单，别在存有生产凭据的机器上直接开；open issue 400+，踩坑先搜 issue。
- 链接：https://github.com/wonderwhy-er/DesktopCommanderMCP
- 收录：2026-12-25

### 21st-dev/magic-mcp — 7,240 ★
21st.dev 的「设计品味」MCP：让 agent 先找真实 UI 组件与源码、给出候选方案，再回头检查自己写出来的界面。

- 亮点：把「让 agent 有品味」做成可调用工具，前端与原型场景直接受益；老包 `@21st-dev/magic` 仍以兼容代理形式转发到新的 21st MCP，旧配置不用改。
- 注意：官方已把能力收进 21st CLI（21st.dev/mcp），新装建议走新入口；组件库与站点强绑定，离线不可用。
- 链接：https://github.com/21st-dev/magic-mcp
- 收录：2026-12-25

### mirabase/mirabase — 1,292 ★
开源上下文系统（Apache-2.0）：Context Compiler 把版本化文件、可检索知识与长期记忆压成一份带引用、按 token 预算的任务上下文包，引擎在 `/mcp` 直接提供 Streamable HTTP MCP server。

- 亮点：`tools/list` 按 key 能力裁剪，协议版本接受 2025-11-25 到 2024-11-05；官方基准称 LoCoMo 1,540 题上输入 token 少 82%、保留 96% 全上下文准确率；可自托管，也有云版与 REST / TS / Python / Go SDK。
- 注意：基准是官方自测的非对抗样本；Streamable HTTP 上线要自己管鉴权，别把端点裸挂公网。
- 链接：https://github.com/mirabase/mirabase
- 收录：2026-12-24

### hejingzhouai/geminidock — 973 ★
把 macOS 原生 Gemini.app（任务模式）封装成纯后台、零弹窗的 CLI 与 stdio MCP 子代理，供 Antigravity / Codex / Claude Code 调用。

- 亮点：用原生 Swift `AXUIElement` 驱动、不做反代；stdio MCP 并发非阻塞，还能挂 Colab GPU 扩展算力；v1.4.0 带 macOS CI。
- 注意：只跑 macOS 15+，没有 Gemini.app 订阅就没得用；图形界面自动化天生受系统权限与 App 版本变化影响。
- 链接：https://github.com/hejingzhouai/geminidock
- 收录：2026-12-24

### qybaihe/skyphone — 971 ★
用一句话把电脑和 Android 手机连成「语音就能操作」的通道：单文件 Rust CLI 把手机屏幕流给 ChatGPT Skydive 等 agent，同时提供 Agent Skill 与 MCP。

- 亮点：Android 13+ 可直接跑独立 App，不需要电脑、USB 或 ADB；v0.3.1、README 八语，2026-12-23 仍有提交。
- 注意：屏幕流加语音等于把手机操作权交给模型，先拿备用机试；跨端体验取决于宿主是否支持 MCP / Skill。
- 链接：https://github.com/qybaihe/skyphone
- 收录：2026-12-24

### zenbu-labs/terminal-browser — 5,491 ★
在终端里跑一个真浏览器：页面直接在终端渲染，附 Claude Code 插件与 agent-browser 兼容的 CLI，让 agent 和你共用同一个标签页里的网站。

- 亮点：`terminal-browser action` 是给 agent 用的操作入口，agent 与自己看同一页面，省掉「截图 → 回传 → 再描述」的往返；支持 `--split` 分屏、`--ssh` 让请求走远端出口、`--transparent` 透出终端底色；Homebrew / curl 安装。
- 注意：Windows 只能走 WSL；终端需支持 kitty graphics 协议，常见终端多数不满足；复杂前端在字符界面下可用性有限，适合查文档、看表单而非重度交互。
- 链接：https://github.com/zenbu-labs/terminal-browser
- 收录：2026-12-25

### Manavarya09/design-extract（designlang） — 5,401 ★
一条命令把任意网站的设计系统抽成 tokens：`npx designlang stripe.com` 输出 DTCG 规范的设计令牌（语义 / 原始 / 复合三层），可直接喂给 Tailwind、Figma 与 AI 编辑器，另带 MCP。

- 亮点：把「照着某个站点的风格做」变成可版本化的令牌文件，比让模型看图猜样式稳；npm 包、官网与 Trendshift 榜都在，12-09 仍有提交。
- 注意：只能抓公开可见样式，登录后才出现的主题、动态换肤拿不全；抓站前自行确认目标站点条款与授权。
- 链接：https://github.com/Manavarya09/design-extract
- 收录：2026-12-25

### Bndrwe/bob — 3,447 ★
1.16 MB 单文件的 3D 建模 / 打光 / 渲染引擎，专为 agent 设计：写短脚本、读回检查结果、自己改错，自带 MCP server。

- 亮点：每个部件返回可读的几何校验（是否闭合、孔洞、体积），agent 能自查；作者基准平均比 Blender 快 192 倍；产物可在 Blender 打开继续手改。
- 注意：12-18 才建库，边界案例少；基准为作者自测，复杂场景别照搬数字。
- 链接：https://github.com/Bndrwe/bob
- 收录：2026-12-23
- 更新：2026-12-25

### QwinkleTee/fastsh — 2,827 ★
Windows 上的常驻命令执行器 + MCP server：把每次工具调用从「新开 PowerShell」改成发给常驻进程，并支持批量执行与网页蒸馏。

- 亮点：README 给了 22 项基准对照（Antigravity 61.5s→28.7s、Claude Code 32.7s→19.6s）；`run_batch` 一次跑 10–15 条命令，减少 LLM 往返。
- 注意：仅 Windows，Linux / macOS 无收益；内置命令集与系统 shell 有差异，脚本兼容性要先试。
- 链接：https://github.com/QwinkleTee/fastsh
- 收录：2026-12-23
- 更新：2026-12-25

### andrewngcanton-gif/MCP-SuperAssistant-G — 1,059 ★
把 Gemini 网页版 / Google AI Studio 订阅接成本地 coding agent 的 MCP 桥：Chrome 扩展 + 本地服务，让网页端模型读写项目、跑命令、自动循环调工具。

- 亮点：不另付 API 账单，把已有消费者订阅变成 agent 后端；提供中文 README 与安装说明，12-16 仍有提交。
- 注意：个人项目，靠浏览器扩展注入 Gemini 页面，前端一改就可能失效；账号条款、限流与稳定性自担，别接生产仓库。
- 链接：https://github.com/andrewngcanton-gif/MCP-SuperAssistant-G
- 收录：2026-12-20
- 更新：2026-12-25

### gogoymh/auto-ontology-mcp — 666 ★
把「本体 / 语义层 + 个人知识库」做成 MCP server：Claude、Codex、ChatGPT 等客户端都能读写一张持续生长的概念图，不需要额外的 LLM API key。

- 亮点：知识按实体与关系沉淀，适合长期项目记忆而非一次性检索；12-17 有提交，Apache-2.0，README 带安装与查询示例。
- 注意：要先建本体再查，冷启动成本高；图谱质量取决于建模习惯，别指望它自动长出干净语义层。
- 链接：https://github.com/gogoymh/auto-ontology-mcp
- 收录：2026-12-20
- 更新：2026-12-25

### ssesweb/local-mcp — 558 ★
零中心服务器的本地 MCP 运行时：把 ChatGPT / Gemini 网页接到 30 个本机系统工具，并驱动 67+ 个本地 AI 会话，跨 PC、Mac、手机与无头 Linux。

- 亮点：不给云端留中转，本机即网关；12-18 有提交，官网 localmcp.net 提供安装包与版本徽章。
- 注意：个人维护、接触面很宽，权限要自己收紧；跨设备隧道等于把本机工具暴露给网页模型，先隔离敏感目录。
- 链接：https://github.com/ssesweb/local-mcp
- 收录：2026-12-20
- 更新：2026-12-25

### CoplayDev/unity-mcp — 16,936 ★
Unity 编辑器 MCP：把 Claude、Codex、VS Code 与本地模型接进 Unity，让模型管理资产、控制场景、改脚本、跑测试。

- 亮点：贴着真实 GameDev 流程做（建场景、装配、PlayMode 测试），配套 Autopilot 可自动试玩；有简体中文 README 与 Wiki。
- 注意：由 Aura 赞助维护的社区项目，非 Unity 官方；模型改场景前先提交 git，避免覆盖手工调整。
- 链接：https://github.com/CoplayDev/unity-mcp
- 收录：2026-12-19
- 更新：2026-12-25

### mobile-next/mobile-mcp — 11,560 ★
iOS / Android 移动端自动化 MCP：模拟器、仿真器与真机都能驱，靠结构化无障碍快照或截图坐标点击，不必分别学两套原生测试接口。

- 亮点：一套接口通吃双端，兼容 Claude Code、Codex、Gemini、GitHub Copilot；也可直连云端真机，省掉本地环境。
- 注意：坐标点击对分辨率与系统版本敏感，关键流程优先用无障碍快照定位；驱动真实账号仍有被风控的风险。
- 链接：https://github.com/mobile-next/mobile-mcp
- 收录：2026-12-19
- 更新：2026-12-25

### lumtekvn/lumreels — 991 ★
把文案做成竖屏短视频的 MCP server（另有 CLI 与 REST）：160+ 种风格，逐场景由 AI 写 HTML / SVG / WebGL 代码再渲染成 9:16 MP4，配乐与英 / 越语配音内置。

- 亮点：同一份能力给 agent 三个入口；「用代码画画面」绕开视频模型的时长相依与一致性约束，适合无脸频道与产品演示。
- 注意：越南团队项目，中文配音未覆盖；风格取决于代码模板，写实镜头仍要外部素材。
- 链接：https://github.com/lumtekvn/lumreels
- 收录：2026-12-18
- 更新：2026-12-25

### xsser/agx — 809 ★
把 Gemini Web Agent（含 Deep Think）桥接成 Antigravity 子代理的 MCP 工具，同时提供 Gemini 加密的 HTTPS MCP 入口、Vertex AI SDK 与终端 TUI。

- 亮点：12-12 新建、12-18 仍在提交；解决的是「手上有 Antigravity / Gemini 额度，怎么让别的 agent 也用上」的配额复用问题，远程接入不必开公网端口。
- 注意：社区项目，依赖第三方 Web 端会话，平台改版即可能失效；额度与使用条款风险自负。
- 链接：https://github.com/xsser/agx
- 收录：2026-12-18
- 更新：2026-12-25

### StanislavV01/pdfctx — 1,163 ★
给 agent 用的文档检索 MCP：PDF / Word / PowerPoint / HTML 统一建索引，索引阶段不调用 LLM，本地 SQLite 存储，单次检索约 50 ms。

- 亮点：README 自报在 FinanceBench 上达到与 PageIndex 同为 97% 的准确率，却省掉建索引的模型成本；适合「几百份合同 / 财报放本地随时查」的场景。
- 注意：准确率为作者自测口径，未独立复核；扫描件仍需先做 OCR。
- 链接：https://github.com/StanislavV01/pdfctx
- 收录：2026-12-18
- 更新：2026-12-25

### pascalorg/editor — 26,798 ★
开源 3D 建筑编辑器（AECO 行业，MIT）：浏览器里建模、本地用 CLI 跑，并通过 MCP 让 agent 读、改、校验、保存同一个场景；可把 3D 扫描当参考层做 scan-to-BIM。

- 亮点：agent 动的是几何模型而不是出图，改完能落盘成可编辑的建筑构件；React Three Fiber + WebGPU，本地优先。
- 注意：领域专用，建筑/室内以外的活收益有限；大场景吃显存，浏览器端要有 WebGPU。
- 链接：https://github.com/pascalorg/editor
- 收录：2026-12-16
- 更新：2026-12-25

### modelscope/FunASR — 21,392 ★
阿里 ModelScope 的工业级语音识别工具包：ASR、VAD、标点、说话人分离，含 OpenAI 兼容服务与 FunASR MCP server。

- 亮点：离线 / 流式 / 边缘都能部署，中文识别与工程完整度都在第一梯队；agent 侧可挂 MCP 直接拿转写结果，不必绕云端 API。
- 注意：模型体积与显存要先算，长音频需自行切分；MCP 只是外壳，检索与后处理仍要自己写。
- 链接：https://github.com/modelscope/FunASR
- 收录：2026-12-16
- 更新：2026-12-25

### yikart/AiToEarn — 30,984 ★
面向"一人公司"的 AI 内容营销智能体：把内容一次分发到抖音、小红书、快手、B 站、视频号与海外平台，内置 MCP server。

- 亮点：发布、互动、变现链路打通，国内平台覆盖是同量级里最全的；MCP 化后可被 Claude Code / Codex 直接调用。
- 注意：需要各平台账号授权，发布属不可逆外发动作，务必保留人工确认环节；平台风控与条款变动会影响可用性。
- 链接：https://github.com/yikart/AiToEarn
- 收录：2026-12-16
- 更新：2026-12-25

### Flux159/mcp-server-kubernetes — 1,622 ★
把 kubectl 封成 MCP：列 pod、看日志、describe、exec 都能让 agent 直接调。

- 亮点：k8s 排障里最实用的一层"手"，比让 agent 现拼 shell 命令稳，也不多吃上下文。
- 注意：需自备 kubeconfig，权限即风险面，建议只挂只读 context，别给默认管理员。
- 链接：https://github.com/Flux159/mcp-server-kubernetes
- 收录：2026-12-15
- 更新：2026-12-25

### mrexodia/ida-pro-mcp — 13,856 ★
把 IDA Pro 接进大模型，逆向分析、二进制审计问答式完成。

- 适用：安全研究、逆向工程。
- 链接：https://github.com/mrexodia/ida-pro-mcp
- 收录：2026-11-26
- 更新：2026-12-25

### tadata-org/fastapi_mcp — 12,040 ★
把 FastAPI 端点一键暴露为 MCP tools，自带鉴权。

- 注意：末次提交 2025-11，已一年多未更新，选型需评估兼容性。
- 链接：https://github.com/tadata-org/fastapi_mcp
- 收录：2026-11-26
- 更新：2026-12-25

### upstash/context7 — 66,897 ★
给 AI agent 提供最新版本文档的 MCP：按库名取对应版本的文档片段，避免模型照训练记忆写过期 API。

- 亮点：文档型 MCP 里星数最高的一档；接进 Claude Code / Cursor 后，「这个 API 早改了你不知道」的状况明显减少。
- 链接：https://github.com/upstash/context7
- 收录：2026-11-27
- 更新：2026-12-25

### oraios/serena — 32,505 ★
把 IDE 的语义检索能力做成 MCP toolkit：按符号查找引用、精确替换，而不是整文件读写。

- 亮点：基于 LSP「先定位符号再改」，改大仓库比 grep 加全文重写省 token，也更少改错上下文。
- 链接：https://github.com/oraios/serena
- 收录：2026-11-27
- 更新：2026-12-25

### redhat-et/ripwire — 2,639 ★
红帽新兴技术团队（redhat-et）开源的 C++23 代码上下文工具，CLI + MCP server：先给 agent 一张调用图，再让它读仓库。

- 亮点：确定性的调用图回答「改这里会碰到哪里、该跑哪些测试」；零运行时依赖、Apache-2.0。
- 注意：星数只有 2.5k，胜在官方团队维护 + 活跃度高；C++ 项目，装前确认构建环境。
- 链接：https://github.com/redhat-et/ripwire
- 收录：2026-11-28
- 更新：2026-12-25

### D4Vinci/Scrapling — 110,378 ★
Python 抓取框架 + MCP server + Agent Skill 三件套：静态页、JS 渲染、反爬、并发爬虫、导出收在一个库里。

- 亮点：自适应元素追踪、后台 API 捕获、会话复用、代理轮换、断点续爬与 AutoThrottle。
- 注意：抓取前确认目标站点条款与 robots 限制。
- 链接：https://github.com/D4Vinci/Scrapling
- 收录：2026-11-28
- 更新：2026-12-25

### DeusData/codebase-memory-mcp — 50,306 ★
本地代码智能 MCP：把代码、文档、配置、基础设施连成一张持久知识图谱，17 个 MCP 工具、164 种语言与格式。

- 亮点：纯 C 后端，索引与查询不需要托管服务和 API key；有 arXiv 论文、SLSA 3 与 OpenSSF 评分背书。
- 注意：首次索引大仓库需要时间与内存。
- 链接：https://github.com/DeusData/codebase-memory-mcp
- 收录：2026-11-28
- 更新：2026-12-25

### czlonkowski/n8n-mcp — 23,450 ★
让 Claude / ChatGPT / Cursor 直接操作 n8n 的 MCP server：读失败执行、就地改工作流、上线前校验与试跑、管凭据、建新流程。

- 亮点：内置 3,815 个节点与 2,352 套模板的知识库；`n8n_update_partial_workflow` 只提交改动片段，不整份重发。
- 注意：n8n 自带的实例级 MCP server 是另一套东西，别接错。
- 链接：https://github.com/czlonkowski/n8n-mcp
- 收录：2026-11-29
- 更新：2026-12-25

### prometheus/prometheus-mcp（原 prometheus-mcp-server）— 164 ★
Prometheus 官方组织出的 MCP server：让 LLM 直接跑 PromQL、查指标与告警规则、检索官方文档。

- 亮点：监控排障从「贴截图问模型」变成「自己跑查询再解释」——支持执行 PromQL、列指标与元数据、看告警与规则。
- 注意：星数只有 150，属小而官方；已改名为 prometheus-mcp，接生产 Prometheus 前先用只读账号试。

- 链接：https://github.com/prometheus/prometheus-mcp
- 收录：2026-11-30
- 更新：2026-12-25

### headroomlabs-ai/headroom — 82,538 ★
给 agent 压缩上下文的工具，三种用法：Python/TS 库、本地代理、MCP server，把工具输出、日志、JSON、压缩片段压到更少 token 再喂给模型。

- 亮点：官方给出的实测是编码 agent 约省 20% token、JSON 场景省 60–95%，关键行按字节保留；压缩全在本地完成不出网。
- 注意：压缩必然有损，长任务需保留 retrieve 兜底；非官方项目。
- 链接：https://github.com/headroomlabs-ai/headroom
- 收录：2026-12-01
- 更新：2026-12-25

### shanselman/sandbox-mcp — 518 ★
给 agent 一台全新、用完即毁的 Windows 11 真机（不是容器伪装的 Windows）：开机、部署、点按控件、抓崩溃、留证据、销毁。

- 亮点：`sbx` CLI 可独立使用，MCP adapter 为可选层；适合复现「在我机器上是好的」类问题与冒烟测试。
- 注意：会启动真实虚拟机并涉及管理员级操作，首次安装按其 agent-setup 文档逐步确认。
- 链接：https://github.com/shanselman/sandbox-mcp
- 收录：2026-12-02
- 更新：2026-12-25

### hridaya423/phonedriver — 502 ★
让 agent 操作真机或模拟器的 Android / iPhone：读屏、点按、回报变化，付款类动作前先向人确认。

- 亮点：自述在九类手机任务上 token 总量比 mobile-mcp 少 6.9 倍；MCP（Claude Code / Codex / Cursor）与 CLI 两种用法。
- 链接：https://github.com/hridaya423/phonedriver
- 收录：2026-12-02
- 更新：2026-12-25

### koala73/worldmonitor — 96,151 ★
实时全球情报仪表盘，同时对外提供托管 MCP server（`https://worldmonitor.app/mcp`）与 REST API，把新闻、地缘冲突、航运卡点、市场行情、国家风险等公开数据直接喂给 agent。

- 亮点：MCP 走 Streamable HTTP，`tools/list` 公开无需密钥；同一份数据有多入口：Tauri 桌面端、`npx worldmonitor` 终端仪表盘、OpenAPI 规范，以及 Python / Node / Ruby / Go / Rust 官方 SDK；还按 MCP 草案 skills 扩展发布自家 Agent Skills。
- 注意：AGPL-3.0；MCP 是托管服务不是本地进程，`tools/call` 需申请 API key。
- 链接：https://github.com/koala73/worldmonitor
- 收录：2026-12-02
- 更新：2026-12-25

### zhouxiaoka/autoclip — 24,994 ★
本地优先的开源 AI 剪辑工具，同时带 MCP server：给一条长视频，自动切成短视频并生成字幕、封面与发布文案，适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

- 亮点：开源版 OpusClip 替代，剪辑与转写都在本地跑、不订阅；MCP server 让 agent 直接驱动「一键出片」流程。
- 注意：抽帧与 Whisper 转写吃机器资源，长视频先用小样试跑。
- 链接：https://github.com/zhouxiaoka/autoclip
- 收录：2026-12-03
- 更新：2026-12-25

### haris-musa/excel-mcp-server — 4,434 ★
Excel MCP server：让 Claude / Cursor / Codex 直接读写 .xlsx，做带图表、透视表、切片器与公式的工作簿。

- 亮点：不是「生成 CSV 再转换」，而是在 Excel 对象模型上建表、设格式、插图表；MIT。
- 链接：https://github.com/haris-musa/excel-mcp-server
- 收录：2026-12-04
- 更新：2026-12-25

### DayuanJiang/next-ai-draw-io — 37,686 ★
一句话让 AI 在真实 draw.io 画布上画架构图 / 流程图 / 时序图，并提供 MCP server 供 Claude Code、Cursor、VS Code 调用。

- 亮点：内置 AWS / Azure / GCP / K8s 图标库；每次 AI 改动都有可对比、可回滚的版本卡。
- 注意：MCP 只是三种形态之一（另有 Web 与桌面端），需自填模型 API Key。
- 链接：https://github.com/DayuanJiang/next-ai-draw-io
- 收录：2026-12-05
- 更新：2026-12-25

### t8y2/dbx — 34,409 ★
25 MB 的跨平台数据库客户端，支持 100+ 数据库，自带 AI 助手与 MCP Server。

- 亮点：MySQL / PostgreSQL / SQLite / Redis / MongoDB 一把梭，桌面、Docker、CLI 三形态。
- 注意：国产项目；接生产库建议用只读账号。
- 链接：https://github.com/t8y2/dbx
- 收录：2026-12-05
- 更新：2026-12-25

### activepieces/activepieces — 26,267 ★
开源版 Zapier，同时提供约 400 个 MCP server，把自动化流程直接暴露给 AI agent 调用。

- 亮点：一条流程既能当自动化跑，也能当 agent 的工具；可自托管，MIT。
- 注意：体量大、偏团队集成场景，个人单机用户偏重。
- 链接：https://github.com/activepieces/activepieces
- 收录：2026-12-05
- 更新：2026-12-25

### sansan0/TrendRadar — 64,757 ★
中文舆情 / 热榜监控工具，自带 MCP server（v4.2.0），让 agent 直接查多平台热点、RSS 与 AI 简报。

- 亮点：Docker 一键起，微信 / 飞书 / 钉钉 / Telegram / Bark 等渠道推送；数据本地自持。
- 链接：https://github.com/sansan0/TrendRadar
- 收录：2026-12-06
- 更新：2026-12-25

### ahujasid/mcp-for-blender — 40,963 ★
Blender 的 MCP 接入（原 blender-mcp），让任意 LLM 用提示词做 3D 建模、场景搭建与编辑。

- 注意：社区维护、非 Blender 官方；PyPI 包已改名 mcp-for-blender，只认本仓库发布的包。
- 链接：https://github.com/ahujasid/mcp-for-blender
- 收录：2026-12-06
- 更新：2026-12-25

### GLips/Figma-Context-MCP — 16,478 ★
把 Figma 设计数据直接喂给 Cursor 等编码 agent 的 MCP server（Framelink MCP for Figma）。
- 亮点：拿到 Figma 布局数据后一次成型还原设计，明显好于贴截图的做法；MIT。
- 链接：https://github.com/GLips/Figma-Context-MCP
- 收录：2026-12-07
- 更新：2026-12-25

### CursorTouch/Windows-MCP — 13,206 ★
让 agent 直接操作 Windows 桌面的 MCP server（Computer Use for Windows）。
- 亮点：补齐「本地 Windows 环境自动化」这块空白，装软件、改系统设置、点 GUI 这类只能手动完成的事可以交给 agent 跑。
- 链接：https://github.com/CursorTouch/Windows-MCP
- 收录：2026-12-07
- 更新：2026-12-25

### xerj-org/xerj — 27,994 ★
Rust 单二进制实现的 AI 搜索引擎 + MCP server，给 agent 和 bot 直接调搜索。

- 亮点：Apache-2.0；自带 Query-1 检索模式；官方称在 reference coding 场景下输出 token 少 2.7 倍（发布方口径，未独立复核）。
- 链接：https://github.com/xerj-org/xerj
- 收录：2026-12-08
- 更新：2026-12-25

### EL4CTEO/rust-blender-mcp — 1,722 ★
Blender 的 Rust 版 MCP server：建模、材质、渲染操作封装成工具，作者自测工具调用比 Python 实现快 20–30 倍。

- 亮点：单 crate 分发、装好即用；与已收录 ahujasid/mcp-for-blender 是同一需求的两条实现路子。
- 链接：https://github.com/EL4CTEO/rust-blender-mcp
- 收录：2026-12-09
- 更新：2026-12-25

### meka-im/google-trends-for-agent — 853 ★
给 agent 用的 Google Trends 数据源：MIT 开源，CLI 与 MCP 两种入口，用数十个 Google Ads 锚点把相对热度换算成可比的日搜索量。

- 亮点：pytrends 停更后的替代路线，输出「能横向比较的量」而不是 0–100 指数。
- 注意：搜索量为校准估算值，不等同官方绝对量。
- 链接：https://github.com/meka-im/google-trends-for-agent
- 收录：2026-12-09
- 更新：2026-12-25

### budtmo/docker-android — 16,343 ★
Docker 里跑 Android 模拟器（noVNC 网页操作 + 录屏 + ADB），并内置 MCP server 与 AI-agent 入口，让 agent 真的去点手机 App。

- 亮点：同一镜像在 CI 里起模拟器，agent 用 MCP 工具点按、输字、截图取证。
- 注意：镜像体积大、首次拉取慢；要流畅需宿主开 KVM 加速。
- 链接：https://github.com/budtmo/docker-android
- 收录：2026-12-10
- 更新：2026-12-25

### casdoor/casdoor — 15,161 ★
面向 agent 的身份与访问管理（IAM）：开源 OAuth/OIDC/CAS 服务，外加 LLM MCP 网关与 agent 鉴权，把「agent 用谁的权限调哪个工具」收进一处。

- 亮点：多 agent 共享同一批 MCP 工具时不必各自塞密钥，可按用户、按工具粒度授权并留调用审计。
- 注意：是完整 IAM 平台而非轻量网关，小项目接入成本偏高。
- 链接：https://github.com/casdoor/casdoor
- 收录：2026-12-10
- 更新：2026-12-25

### Tencent/WeKnora — 39,989 ★
腾讯开源的 LLM 知识平台：把文档变成可查的 RAG、能自主推理的 agent 与自维护 Wiki，并内置 MCP Server，可把知识库发布给 Cursor、Claude 等工具。

- 亮点：Go 编写；MCP 端点为每个 workspace 独立 `/mcp/<endpoint_id>`（Streamable HTTP），各自带 token、知识库范围与限流。
- 注意：面向企业知识库场景，部署与权限模型偏重。
- 链接：https://github.com/Tencent/WeKnora
- 收录：2026-12-11
- 更新：2026-12-25

### Evil0ctal/Douyin_TikTok_Download_API — 22,119 ★
自托管的抖音 / TikTok 数据采集与无水印下载 API，同一套服务层同时提供 REST、MCP server 与 CLI。

- 亮点：Python + Apache-2.0，`docker compose up` 起服务，内置身份池与 PostgreSQL 存储。
- 注意：平台风控与合规风险由使用者承担，商用前先确认授权范围。
- 链接：https://github.com/Evil0ctal/Douyin_TikTok_Download_API
- 收录：2026-12-11
- 更新：2026-12-25

### BeehiveInnovations/pal-mcp-server — 11,936 ★
把 Claude Code / Gemini CLI / Codex CLI 接上第二个模型（Gemini、OpenAI、OpenRouter、Grok、Ollama 等），做「另一个模型怎么看」的复核。

- 适用：一个模型写、另一个模型挑错；也可把长上下文丢给别家模型处理。
- 链接：https://github.com/BeehiveInnovations/pal-mcp-server
- 收录：2026-12-12
- 更新：2026-12-25

### qybaihe/bla — 9,226 ★
Blue Defense（BLA）开源 MCP server + CLI，在 agent 执行链路里给 JS/TS 项目加一层防护。

- 适用：给编码 agent 的安全兜底；新仓库，近一周仍在提交。
- 链接：https://github.com/qybaihe/bla
- 收录：2026-12-12
- 更新：2026-12-25

### DIYgod/pinky — 3,630 ★
让任意 MCP agent（macOS / Windows / Linux 侧）操作你的 iPhone 或 Android 手机，关键步骤留给人确认。

- 适用：手机上的重复点击、App 内取数式操作；作者 DIYgod 维护，当日有提交。
- 链接：https://github.com/DIYgod/pinky
- 收录：2026-12-12
- 更新：2026-12-25

### Panniantong/Agent-Reach — 123,413 ★
给 agent 装「看全网」的能力：一个 CLI 读写 Twitter / Reddit / YouTube / GitHub / Bilibili / 小红书，作者称零 API 费用。

- 亮点：12 万星量级，把多平台抓取收进同一入口，省掉一个平台接一个 MCP 的维护成本。
- 注意：走各站点公开页面，改版与风控会直接影响可用性。
- 链接：https://github.com/Panniantong/Agent-Reach
- 收录：2026-12-13
- 更新：2026-12-25

### microsoft/azure-devops-mcp — 2,123 ★
微软官方的 Azure DevOps MCP：让 agent 直接读写工作项、仓库、流水线与 PR，不必在浏览器和终端之间来回切。

- 亮点：官方维护；对已用 Azure DevOps 的团队，是把「查工作项 / 触发流水线」接进 agent 会话的最短路径。
- 注意：需 Azure DevOps 组织授权与 PAT，权限按最小范围给。
- 链接：https://github.com/microsoft/azure-devops-mcp
- 收录：2026-12-13
- 更新：2026-12-25

### wrong-nebula/sculta — 37,472 ★
1.2 MB 的纯 Rust 3D 建模引擎，为 AI agent 而写：B-rep 建模 + CLI + MCP server，定位是 headless Blender 的独立替代。

- 亮点：不用起 Blender 进程、不用 Python 桥，agent 直接做 CAD 级几何操作；12-02 建仓，两周到 2.5 万星，12-14 仍在提交。
- 注意：B-rep / STEP / 3MF 是工程建模口径，影视级材质与渲染仍得回 Blender。
- 链接：https://github.com/wrong-nebula/sculta
- 收录：2026-12-14
- 更新：2026-12-25

### EL4CTEO/fast-anything — 8,235 ★
给「这条命令好慢」做性能追踪的 MCP server / CLI / 插件：在私有副本里试改动，用 diff 与内存代价证明省了多少时间。

- 亮点：不靠猜——先 profile 再改，最后给「省了多少 + 代价多少」的账单；同一作者的 rust-blender-mcp 也走「用 Rust 重写热点」的路子。
- 注意：只治那 5% 的热点，架构级问题它不管。
- 链接：https://github.com/EL4CTEO/fast-anything
- 收录：2026-12-14
- 更新：2026-12-25

### sol1560/Captae — 2,624 ★
本地媒体下载器 + 媒体库，带浏览器扩展，并对外提供 AI 助手用的 MCP server。

- 亮点：Rust + Tauri，Windows / macOS / Linux 同源；下载入库后 agent 能按库检索，适合「素材先落地再加工」的流水线。
- 注意：抓取能力依赖站点与 yt-dlp 规则，合规边界自己把握。
- 链接：https://github.com/sol1560/Captae
- 收录：2026-12-14
- 更新：2026-12-25

### ffroliva/gflow-cli — 2,522 ★
Google Flow 的 MCP server + CLI：在 Claude Code、Claude Desktop、Cursor、Codex、VS Code 或终端里直接调 Veo 3.1 / Omni 视频与 Nano Banana 图像，做文生视频、图生视频。

- 亮点：MIT、已上 PyPI，`gflow` 既能当 CLI 也能当 MCP server；计费走自己 Google 账号的 Flow 额度，不额外代付；文档含简体中文。
- 注意：社区项目，明确声明与 Google 无关，Flow 页面结构一变就可能失效；额度与地区限制以你的 Flow 账号为准。
- 链接：https://github.com/ffroliva/gflow-cli
- 收录：2026-12-17
- 更新：2026-12-25

### zylon-ai/private-gpt — 57,694 ★
本地模型的私有化 AI 应用 API 层：RAG、skills、工具、MCP 与 text-to-sql 一体，任何 OpenAI 兼容推理服务都能接。

- 亮点：老牌项目仍在活跃维护（12-18 有提交），自带 MCP 接口，适合把「内网知识库 + 工具调用」一次搭好，不用自己拼 RAG 与 server。
- 注意：它本身是平台不是单个 server，接 MCP 客户端前要先起 API 服务；模型与向量库选型仍需自己评估。
- 链接：https://github.com/zylon-ai/private-gpt
- 收录：2026-12-21
- 更新：2026-12-25

### liketrek/TREK — 16,549 ★
自托管旅行规划器（实时协作、预算、行程日志、离线 PWA），内置可直接给 agent 用的 MCP server、全球地点搜索与路径规划。

- 亮点：把「查地点 / 排路线 / 管预算」以 MCP 暴露出来，做行程类 agent 时不用自己接地图与 POI；Docker 自托管，12-18 有提交。
- 注意：MCP 只是它的一层能力，主体形态是 Web 应用；POI 来自 OpenStreetMap，国内地点覆盖与时效要实测。
- 链接：https://github.com/liketrek/TREK
- 收录：2026-12-21
- 更新：2026-12-25

### tonhowtf/omniget — 15,074 ★
本地下载器 + MCP server：让 Claude Code、Codex、Cursor 直接用你已登录的账号、内置浏览器与本地文件去取视频与课程，并带下载管理。

- 亮点：对准 agent「没有登录态」这个常见卡点——把已登录浏览器交给 agent 用；Rust + Tauri，三平台，12-21 仍在提交。
- 注意：涉及版权内容与账号凭证，只应用于自己有权访问的资源；agent 拿到登录态后权限边界要自己收紧。
- 链接：https://github.com/tonhowtf/omniget
- 收录：2026-12-21
- 更新：2026-12-25

### homeassistant-ai/ha-mcp — 8,553 ★
Home Assistant 的社区 MCP server：86 个工具覆盖实体、自动化、脚本、仪表盘与 YAML 配置，让 Claude、ChatGPT 直接读懂并改家里的自动化。

- 亮点：工具面铺得全，FastMCP 实现 + 端到端测试，release 持续更新（12-22 有提交）；对「agent 管真实设备」是很完整的参照实现。
- 注意：社区维护、非 Home Assistant 官方组织；v7.3.0 起 `ha_config_set_yaml` 移入 beta，改配置先看版本；它握着你家的 HA 长令牌，别暴露到公网。
- 链接：https://github.com/homeassistant-ai/ha-mcp
- 收录：2026-12-22
- 更新：2026-12-25

## 调试、评测与索引

### abdelrahmanwesamgad/agentaudit — 252 ★
打开一个仓库前的只读体检：扫里面会自动运行的任务、hook、MCP server 与 agent 权限，告诉你它们会做什么，全程不执行、不联网、不打印密钥。

- 亮点：Rust、零第三方依赖；作者统计 287 个「打开文件夹即运行任务」的公开仓库中有 51 个设置了隐藏终端启动（2026-12-22 数据），据此做的检测规则；`--json` 与退出码方便接进 CI。
- 注意：只做静态判断，报的是「可能会做什么」，不等于漏洞结论；规则之外的手法仍可能漏。
- 链接：https://github.com/abdelrahmanwesamgad/agentaudit
- 收录：2026-12-26

### INK-Q/agy-fast — 6,296 ★
给 Google Antigravity 的 MCP 加速插件：压延迟、省 token 配额、减少工具调用轮次，内置 5 个 MCP 工具。

- 亮点：单个 npm 包、运行时零依赖；README 自测工具调用轮次 -34%；MIT，12-21 仍在发版。
- 注意：只对 Antigravity 生效，Claude Code / Cursor 用不上；省配额数字来自作者基准，需自测。
- 链接：https://github.com/INK-Q/agy-fast
- 收录：2026-12-23
- 更新：2026-12-25

### mcp-use/mcp-use — 11,096 ★
TypeScript 的 MCP 框架：build / test / ship MCP servers、ChatGPT app 与 Claude connectors，内置 Inspector 与 MCP Apps（Views）支持。

- 亮点：开发、调试、发布收进一条工具链——强制类型 + 内置 Inspector，改完立刻在浏览器里试工具；文档站与示例齐备，也支持一键部署。
- 注意：偏 TS 栈，Python 侧仍要回 FastMCP；版本迭代快，生产环境先锁小版本。
- 链接：https://github.com/mcp-use/mcp-use
- 收录：2026-12-19
- 更新：2026-12-25

### modelcontextprotocol/conformance — 163 ★
MCP 官方一致性测试框架：`npx @modelcontextprotocol/conformance` 对 client 与 server 逐项跑规范套件（initialize、auth、工具调用等场景），SDK 维护者另有集成指南。

- 亮点：把「你的 server 到底合不合规」变成可复现的断言；12-15 仍在跟最新 spec 版本走。
- 注意：断言跟着 spec 版本变，老协议实现会成片报红，先对齐 revision 再跑；许可为自定义条款（NOASSERTION），商用前看一眼。
- 链接：https://github.com/modelcontextprotocol/conformance
- 收录：2026-12-16
- 更新：2026-12-25

### microsoft/mcp-interviewer — 159 ★
在 agent 踩坑之前先"面试"一遍 MCP server：按清单探测工具定义、错误处理与边界行为并出报告。

- 亮点：微软官方出品，把 MCP server 的隐性缺陷在接入前暴露，适合上架 / 上线前的体检。
- 链接：https://github.com/microsoft/mcp-interviewer
- 收录：2026-12-15
- 更新：2026-12-25

### MCPJam/inspector — 2,397 ★
MCP 服务器、MCP app、ChatGPT app 的对话 / 调试 / 评测平台。

- 亮点：安装前可核对工具定义与调用链，避免装上"不知道会做什么"的 server。
- 链接：https://github.com/MCPJam/inspector
- 收录：2026-11-26
- 更新：2026-12-25

### tolkonepiu/best-of-mcp-servers — 430 ★
400 个 MCP servers 按质量分排名，分 34 类，每周更新。

- 亮点：适合当选型索引，而不是逐个翻仓库。
- 链接：https://github.com/tolkonepiu/best-of-mcp-servers
- 收录：2026-11-26
- 更新：2026-12-25

### modelcontextprotocol/inspector — 11,559 ★
MCP 官方的 server 调试工具，一个 npm 包给出 Web / CLI / TUI / mcpdo 四种用法。

- 亮点：`npx @modelcontextprotocol/inspector` 起 Web UI，`--cli` 可脚本化进 CI 与 agent 反馈回路；当前为 v2 线。
- 注意：Inspector 会代管 OAuth token 与 stdio 的 `env:`，默认存系统钥匙串；无钥匙串的环境会明文写到 `~/.mcp-inspector/secrets.json`。
- 链接：https://github.com/modelcontextprotocol/inspector
- 收录：2026-11-28
- 更新：2026-12-25

### punkpeye/awesome-mcp-servers — 99,553 ★
社区维护的 MCP servers 总索引，按领域分章收录，另有简体中文、繁中、日、韩、泰、葡等语言版本。

- 亮点：找 server 的第一入口，条目按用途分区并直连仓库；MCP 类索引里星数最高的一档。
- 注意：收录门槛是「有人提交」，不等于质量背书；真正接入前用 Inspector 核对工具定义与权限范围。
- 链接：https://github.com/punkpeye/awesome-mcp-servers
- 收录：2026-11-28
- 更新：2026-12-25

### microsoft/mcp-for-beginners — 17,933 ★
微软官方 MCP 入门课程仓库，按语言（C# / Java / JS / Python / Rust / TypeScript）给出 server 与 client 的最小实现与安全章节。

- 亮点：12-12 有提交；想给团队做 MCP 上手培训时可直接当教材，比零散博客系统。
- 链接：https://github.com/microsoft/mcp-for-beginners
- 收录：2026-12-14
- 更新：2026-12-25

### mksglu/context-mode — 44,235 ★
MCP 原型上下文守卫 / 插件：原始输出落本地沙箱与 SQLite FTS5，agent 只按需检索片段。

- 亮点：README 自报 40K 星、120 万 npm 下载；2026-11-01 基准里 99.4% 的输出字节没进上下文（10 KB 以上输出取中位数），零遥测、数据留本机，支持 11 种 coding agent。
- 注意：插件本体是 ELv2 许可而非 MIT；跨会话召回与记忆属于付费的 Gateway 服务，免费插件只解决「工具输出别灌进上下文」。
- 链接：https://github.com/mksglu/context-mode
- 收录：2026-12-15
- 更新：2026-12-25
