# MCP 服务器与工具

> 官方 MCP server、高星实用 server，以及 MCP 调试 / 评测 / 索引工具。
> 维护：每天 06:30 / 18:30 增量追加；Star 为采集当日数值（2026-12-13）。

## 官方 server

### microsoft/playwright-mcp — 40,926 ★
微软官方浏览器自动化 MCP，让 agent 真实操作网页而不是"想象网页"。

- 适用：抓取、表单填写、页面回归验证。
- 链接：https://github.com/microsoft/playwright-mcp
- 收录：2026-11-26
- 更新：2026-12-13

### awslabs/mcp — 10,022 ★
AWS 官方 MCP servers 集合，覆盖文档、成本、基础设施等。

- 状态：持续更新（当日有提交）。
- 链接：https://github.com/awslabs/mcp
- 收录：2026-11-26
- 更新：2026-12-13

### ChromeDevTools/chrome-devtools-mcp — 63,459 ★
Chrome DevTools 团队的官方 MCP：把 Performance 面板、网络请求、控制台、堆快照暴露给编码 agent。

- 亮点：性能剖析和页面回归从"看截图猜"变成可读的 trace 与请求记录；调试真实浏览器而不是模拟环境。
- 链接：https://github.com/ChromeDevTools/chrome-devtools-mcp
- 收录：2026-11-26
- 更新：2026-12-13

### github/github-mcp-server — 35,202 ★
GitHub 官方 MCP server，仓库、Issue、PR、代码搜索全流程。

- 亮点：官方维护，工具按 toolsets 分组，可开只读模式收紧权限；本仓库的每日写入即用它完成。
- 链接：https://github.com/github/github-mcp-server
- 收录：2026-11-26
- 更新：2026-12-13

### modelcontextprotocol/python-sdk — 25,134 ★
MCP 官方 Python SDK，写 server / client 的参考实现。

- 亮点：`FastMCP` 装饰器直接定义工具，跟规范最快；自己写 server 先看这里再找第三方。
- 链接：https://github.com/modelcontextprotocol/python-sdk
- 收录：2026-11-26
- 更新：2026-12-13

### modelcontextprotocol/servers — 92,776 ★
MCP 官方参考 servers 仓库：filesystem、git、fetch、memory、time 等基础 server 的规范实现。

- 亮点：写自己的 server 前先读这里的实现——工具定义、错误处理、传输层都贴着规范走；官方维护，11-25 仍有提交。
- 链接：https://github.com/modelcontextprotocol/servers
- 收录：2026-11-27
- 更新：2026-12-13

### googleapis/mcp-toolbox — 17,205 ★
Google 官方开源的数据库 MCP server（原 genai-toolbox，已正式改名）：把 agent 直接连到企业数据库。

- 亮点：两种用法——开箱即用的通用工具（`list_tables`、`execute_sql`）可直接接 Gemini CLI、Antigravity、Claude Code、Codex，不用写脚手架；也能当自建工具框架，用结构化查询、语义检索、NL2SQL 写生产级工具，内置连接池、IAM 鉴权与 OpenTelemetry 观测，Python / JS / Go / Java SDK 齐全，十行内接进 ADK、LangChain、LlamaIndex。
- 注意：通用工具对库的权限偏大，接生产库前先收窄成自定义工具，把可查表与可执行语句框死。
- 链接：https://github.com/googleapis/mcp-toolbox
- 收录：2026-11-28
- 更新：2026-12-13

### 例外：Skills over MCP（官方大发布，2026-11-24）— 官方公告
Anthropic 在 MCP 两周年（11-24）宣布 Skills over MCP 进入公测：MCP server 可以随工具一起发布 skills，Claude 按需加载；同期 Tasks 与 Elicitation 转正式可用，File Uploads 即将推出。

- 亮点：连接器从「给一张工具清单」变成「自带操作手册」，skill 随 server 更新、用户无需单独安装；Elicitation 让删库、扣费这类操作前必须停下来确认——GitHub 的做法是要求手敲仓库全名。
- 注意：公测对 Pro / Max / Ultra 默认开启，Team 需管理员打开；第三方目录连接器的 skill 会被扫描，自建 server 不扫描，官方建议只加可信 server。
- 链接：https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
- 收录：2026-11-27
- 更新：2026-12-08
- 放宽理由：官方一手公告（claude.com，2026-11-24），属 MCP 协议层面的大版本能力上线，按 v7 规则「官方大发布」放宽 1 条，当日合计 12 条。

### PrefectHQ/fastmcp — 28,947 ★
Prefect 官方维护的 MCP 应用框架：装饰器定义工具，schema、参数校验与文档自动生成，server / client / 交互式 App 三件套齐全，另有官方 TypeScript 版。

- 亮点：FastMCP 1.0 已被并入 MCP 官方 Python SDK，独立版仍每天百万级下载，作者称约 70% 的 MCP server 用到过它；给个 URL 就完成传输协商、鉴权与协议生命周期。
- 注意：SSO、工具级 RBAC、审计这些企业治理在商业化的 FastMCP Gateway 里，不在开源仓库。
- 链接：https://github.com/PrefectHQ/fastmcp
- 收录：2026-11-29
- 更新：2026-12-13

### apify/apify-mcp-server — 20,425 ★
Apify 官方 MCP server：一次接入就能让 agent 调用 Apify Store 上数千个现成 Actor，做抓取、数据提取、SERP 监控与浏览器自动化，托管端点是 mcp.apify.com。

- 亮点：agent 可以先查某个 Actor 的输入字段与价格再决定跑哪个，不必为每个站点单独装 server；支持 OAuth 托管与本地 stdio 两种接法；官方另有 Claude Code 插件，把 MCP 与 agent skills 一步装好。
- 注意：Actor 按平台用量计费，批量跑之前先看额度；API token 当密码保管，别进仓库。
- 链接：https://github.com/apify/apify-mcp-server
- 收录：2026-11-29
- 更新：2026-12-13

### cloudflare/mcp — 1,250 ★
Cloudflare 官方 MCP server：用一个极省 token 的入口覆盖整个 Cloudflare API，2500 个端点压到约 1 千 token。

- 亮点：走 Code Mode 思路——只暴露 3 个工具，让模型写代码去调 API，而不是把 2594 个工具的 schema（约 117 万 token）塞进上下文；托管端点是 `https://mcp.cloudflare.com/mcp`，OAuth 授权后按权限选范围，也支持 API Token 接 CI/CD；11-28 仍有提交。
- 注意：本质是「写代码调 API」，动作范围等于你授权的那枚 token，建议单建只含所需 scope 的 Token；Code Mode 可调用网络与写操作，跑批量变更前先用只读 scope 试。

- 链接：https://github.com/cloudflare/mcp
- 收录：2026-11-30
- 更新：2026-12-13

### vercel/next-devtools-mcp — 835 ★
Vercel 官方的 Next.js DevTools MCP：把正在跑的 Next.js 16+ dev server 的构建错误、路由与日志直接接给编码 agent。

- 亮点：定位是「薄连接器」——自动发现本地 dev server，代理其自带的 `/_next/mcp` 端点，agent 拿到的是实时运行时错误而不是截图猜测；另带两个网关，指到版本对齐的文档与 vercel-labs 的 agent-browser CLI；11-28 仍有提交。
- 注意：必须 Next.js 16+ 且 dev server 在跑才有效，Node 需 20.19+；文档与升级工作流已从 server 里移出去，改由 agent skills 分发。

- 链接：https://github.com/vercel/next-devtools-mcp
- 收录：2026-11-30
- 更新：2026-12-13

### modelcontextprotocol/registry — 7,560 ★
MCP 官方注册表服务，相当于 MCP server 的「应用商店」：客户端从这里拉取可发现、可信任的 server 列表。

- 亮点：Registry API 已 freeze 到 v0.1，集成方可按稳定接口实现；发布走 `mcp-publisher` CLI 与 server.json（提 PR 到仓库不会上架）；发布时与每日扫描都接 OSV.dev 恶意包检查。
- 注意：仍处 preview 往 GA 过渡，期间可能有数据重置。
- 链接：https://github.com/modelcontextprotocol/registry
- 收录：2026-12-01
- 更新：2026-12-13

### modelcontextprotocol/ext-apps — 3,231 ★
MCP Apps 官方规范与 SDK：让 MCP server 返回可在对话里内联渲染的交互 UI（图表、表单、看板、播放器），不再只能回一段文本。

- 亮点：一套 UI 在 Claude、ChatGPT 等兼容宿主通用；npm 包 `@modelcontextprotocol/ext-apps`，规范文本在 `specification/2026-01-26/apps.mdx`，Apache-2.0；把「工具返回文本」升级为「工具返回可点的界面」。
- 注意：需要宿主实现 MCP Apps，未实现的客户端只会看到降级文本。
- 链接：https://github.com/modelcontextprotocol/ext-apps
- 收录：2026-12-01
- 更新：2026-12-13

### firecrawl/firecrawl-mcp-server — 8,049 ★
Firecrawl 官方 MCP server：把 search、scrape、crawl、map、extract 这些网页取数动作直接交给 agent，返回干净的 Markdown 或结构化字段。

- 亮点：官方维护、跟着 Firecrawl API 同步升级，不用自己拼爬虫与解析；支持批量抓取、站点地图与结构化抽取，做竞品/文档站收录比自建省事；12-02 仍有提交。
- 注意：按 Firecrawl 额度计费，批量 crawl 前先看配额；抓取前确认目标站条款与 robots 限制。
- 链接：https://github.com/firecrawl/firecrawl-mcp-server
- 收录：2026-12-03
- 更新：2026-12-13

### apache/gravitino — 3,473 ★
Apache Gravitino 官方博客公布的 MCP Gateway 0.1.0（首个版本）：给一堆 MCP server 加一个统一入口，人登录一次，身份就被带到后面每个 server。

- 亮点：一次 OAuth 登录（Okta / Keycloak / Entra ID 等），按 server 分别下发调用方自己的 token、RFC 8693 token exchange 或 Entra ID on-behalf-of，server 侧原有权限照旧生效；管理员在一处决定谁能用哪个 server，每次调用进审计日志；存储的 token 用 AES-256-GCM 加密，密钥可放 GCP Secret Manager / AWS / Azure Key Vault；工具级过滤可限制成员看得见、调得动哪些工具。
- 注意：仍是 beta，配置与 API 后续可能改；它只是把身份与审计补齐，不替你收紧 server 本身的权限，服务账号用的 workload identity 也要单独管。
- 链接：https://github.com/apache/gravitino
- 收录：2026-12-03
- 更新：2026-12-13

### exa-labs/exa-mcp-server — 5,324 ★
Exa 官方 MCP server：把语义搜索与网页抓取交给 agent，拿到的是可选正文、可直接引用的结果。

- 亮点：官方维护、跟 Exa API 同步升级；检索按语义而非关键词，「先搜再读」的资料调研比通用搜索更贴题；MIT，12-02 仍有提交。
- 链接：https://github.com/exa-labs/exa-mcp-server
- 收录：2026-12-04
- 更新：2026-12-13

### 1Panel-dev/mcp-1panel — 172 ★
1Panel 官方的 MCP server：让 agent 直接管服务器面板，查仪表盘、系统信息、站点、证书、应用与数据库，也能建站、装 OpenResty / MySQL。

- 亮点：运维动作从「点面板」变成对话式调用；Go 单二进制，stdio 与 SSE 两种传输，另有 Docker 镜像；11-26 仍有提交。
- 注意：GPL-3.0；带写操作（建站、装应用），先接到测试面板验证再上生产。
- 链接：https://github.com/1Panel-dev/mcp-1panel
- 收录：2026-12-04
- 更新：2026-12-13

### google/mcp-security — 554 ★
Google 官方安全运营与威胁情报 MCP server 集合：SecOps、SOAR、GTI、Security Command Center 各自独立启用。

- 亮点：除自托管 server 外还有 Google 托管的 Remote MCP（SecOps），企业侧不必自己运维；文档站 https://google.github.io/mcp-security/ 。
- 链接：https://github.com/google/mcp-security
- 收录：2026-12-06
- 更新：2026-12-13

### timescale/pg-aiguide — 1,893 ★
Timescale 官方的 PostgreSQL 知识服务：同一份内容可当 Agent Skill、公共 MCP server 或 Claude Code 插件使用。
- 亮点：按版本语义检索 PostgreSQL 官方手册，并附带一套「被 AI 优化过的 Postgres 最佳实践 skills」（约束、索引、现代特性）；另有 TimescaleDB 等扩展生态文档；`npx skills` 可装进 40+ 客户端。
- 链接：https://github.com/timescale/pg-aiguide
- 收录：2026-12-07
- 更新：2026-12-13

### microsoft/mcp — 3,934 ★
微软官方 MCP Server 的工程母仓：核心库、测试框架、发布流水线与工具链集中在这里，各 server 的 README / 源码 / CHANGELOG / 排障文档按表格分列。

- 注意：它不是「一个 server 装所有能力」的聚合包，而是微软各 MCP server 的统一工程仓，按表格点进具体 server 再用。
- 链接：https://github.com/microsoft/mcp
- 收录：2026-12-08
- 更新：2026-12-13

### modelcontextprotocol/modelcontextprotocol — 9,894 ★
MCP 规范本体：协议 spec、schema（当前 `schema/2026-07-28`，先写 TypeScript 再导出 JSON Schema）与官方文档站源码。

- 亮点：判断某个「MCP 新特性」是草案还是正式，回到这里的 spec 与 SEP 最可靠；改规范只能走 working group + SEP，PR 限组织成员，外部只能提 issue。
- 链接：https://github.com/modelcontextprotocol/modelcontextprotocol
- 收录：2026-12-08
- 更新：2026-12-13

### modelcontextprotocol/typescript-sdk — 13,901 ★
MCP 官方 TypeScript SDK（server + client 双端），与已收录的 python-sdk 并列，是 Node / Bun / Deno 侧写 MCP server 的基线实现。

- 亮点：stdio 与 Streamable HTTP 两种传输、Zod 校验的 tool schema、可直连 Inspector 调试；官方维护，规范更新（如 skills 扩展）先落到这里。
- 链接：https://github.com/modelcontextprotocol/typescript-sdk
- 收录：2026-12-10
- 更新：2026-12-13

### openai/mcpfs — 3,826 ★
OpenAI 官方开源的 MCP 文件系统工具（Rust，Apache-2.0），给 agent 提供受控的读取、写入、列目录与搜索。

- 亮点：官方一手的文件系统 server 实现，单二进制、依赖少，适合当「本地文件访问」的基线；12-01 建库即放出。
- 注意：文件系统类 server 权限面最大，接之前先限定可访问根目录。
- 链接：https://github.com/openai/mcpfs
- 收录：2026-12-11
- 更新：2026-12-13

### openai/mcp-extensions — 1,212 ★
OpenAI 官方的 MCP 扩展规范：在 MCP 之上补 ChatGPT 侧的入口能力——侧边栏入口、自定义文件查看器、composer @ 提及、带缩略图选择的表单。

- 亮点：官方同时给出 spec 与可试玩的 Bits & Bolts 示例，把「MCP app 怎么像一个原生功能」讲清楚了；做 ChatGPT 插件 / Connector 的团队可以照抄它的交互面。
- 注意：ChatGPT 专属扩展，不是 MCP 标准本身，换宿主后这些入口不生效。
- 链接：https://github.com/openai/mcp-extensions
- 收录：2026-12-12
- 更新：2026-12-13

### openai/tunnel-client — 685 ★
OpenAI 官方的 Secure MCP Tunnel 客户端：把跑在私有网络或 localhost 的 MCP server 安全接到云端，不必把服务暴露到公网。

- 亮点：正中企业接 MCP 最常见的卡点——内网工具不上公网也要被 agent 调用；客户端由客户自己运行，隧道入口握在自己手里。
- 注意：只负责连通，鉴权、最小权限与审计仍要在 server 侧自己做。
- 链接：https://github.com/openai/tunnel-client
- 收录：2026-12-12
- 更新：2026-12-13

### google/three-live — 583 ★
Google 官方开源的沙箱化 Three.js 运行时，面向 AI、移动端与 CAD 场景，提供 MCP 工具与参数化建模套件。

- 亮点：把 3D 场景变成 agent 能调的工具集，而不是让模型凭空写 three.js 代码；沙箱内执行，适合做可视化与几何原型的可控出口。
- 注意：新库、文档偏薄，先按示例跑通再评估能否进生产。
- 链接：https://github.com/google/three-live
- 收录：2026-12-12
- 更新：2026-12-13

### microsoft/DebugMCP — 596 ★
微软官方的 VS Code 调试器 MCP：给 agent 真正的断点、单步与变量检视，而不是让它读日志猜。

- 亮点：官方组织维护、12-10 仍有提交；断点 / 步进 / 表达式求值是 IDE 调试器的原生能力，排 bug 时能让 agent 停在出错那一行看状态。
- 注意：需本地装 VS Code 扩展，面向 Copilot / Cursor 等宿主；调试会话会真的执行代码，别对着生产环境开。
- 链接：https://github.com/microsoft/DebugMCP
- 收录：2026-12-13

## 垂直领域

### mrexodia/ida-pro-mcp — 13,735 ★
把 IDA Pro 接进大模型，逆向分析、二进制审计问答式完成。

- 适用：安全研究、逆向工程。
- 链接：https://github.com/mrexodia/ida-pro-mcp
- 收录：2026-11-26
- 更新：2026-12-13

### tadata-org/fastapi_mcp — 12,037 ★
把 FastAPI 端点一键暴露为 MCP tools，自带鉴权。

- 注意：末次提交 2025-11，已一年未更新，选型需评估兼容性。
- 链接：https://github.com/tadata-org/fastapi_mcp
- 收录：2026-11-26
- 更新：2026-12-13

### upstash/context7 — 66,274 ★
给 AI agent 提供最新版本文档的 MCP：按库名取对应版本的文档片段，避免模型照训练记忆写过期 API。

- 亮点：文档型 MCP 里星数最高的一档，11-26 仍有提交；接进 Claude Code / Cursor 后，「这个 API 早改了你不知道」的状况明显减少。
- 链接：https://github.com/upstash/context7
- 收录：2026-11-27
- 更新：2026-12-13

### oraios/serena — 32,149 ★
把 IDE 的语义检索能力做成 MCP toolkit：按符号查找引用、精确替换，而不是整文件读写。

- 亮点：基于 LSP 「先定位符号再改」，改大仓库比 grep 加全文重写省 token，也更少改错上下文；多语言 server 覆盖主流语言。
- 链接：https://github.com/oraios/serena
- 收录：2026-11-27
- 更新：2026-12-13

### redhat-et/ripwire — 2,592 ★
红帽新兴技术团队（redhat-et）开源的 C++23 代码上下文工具，CLI + MCP server：先给 agent 一张调用图，再让它读仓库。

- 亮点：确定性的调用图回答「改这里会碰到哪里、该跑哪些测试」；动笔时给出爆炸半径、13 类质量指标只报变差项、漏改的联动与字段读写；零运行时依赖、Apache-2.0，11-27 仍在提交；作者附的现场报告称在约 20 个 agent 并发的大型 C++/Metal 仓库里研究阶段省掉约一半 token、单次查询 10–25×。
- 注意：星数只有 2.5k，胜在官方团队维护 + 活跃度高；C++ 项目，装前确认构建环境。
- 链接：https://github.com/redhat-et/ripwire
- 收录：2026-11-28
- 更新：2026-12-13

### D4Vinci/Scrapling — 109,138 ★
Python 抓取框架 + MCP server + Agent Skill 三件套：静态页、JS 渲染、反爬、并发爬虫、导出收在一个库里。

- 亮点：自适应元素追踪（页面改版后仍能按结构定位同类元素）、后台 API 捕获、会话复用、代理轮换、断点续爬与 AutoThrottle；agent 侧可直接用 MCP 浏览取数，也能把整站收成干净 Markdown（JSON/JSONL/CSV/XML 导出）。
- 注意：抓取前确认目标站点条款与 robots 限制。
- 链接：https://github.com/D4Vinci/Scrapling
- 收录：2026-11-28
- 更新：2026-12-13

### DeusData/codebase-memory-mcp — 49,914 ★
本地代码智能 MCP：把代码、文档、配置、基础设施连成一张持久知识图谱，17 个 MCP 工具、164 种语言与格式。

- 亮点：纯 C 后端，索引与查询不需要托管服务和 API key；Hybrid LSP 做类型解析，能追跨服务调用、把部署回溯到源码、评估一次改动会波及哪里；安装器覆盖 46 种客户端集成，附 CBM Lens（3D 代码图谱与架构图，beta）；有 arXiv 论文、SLSA 3 与 OpenSSF 评分背书。
- 注意：首次索引大仓库需要时间与内存，CBM Lens 的浏览器 AI 需手动启用下载模型。
- 链接：https://github.com/DeusData/codebase-memory-mcp
- 收录：2026-11-28
- 更新：2026-12-13

### czlonkowski/n8n-mcp — 23,373 ★
让 Claude / ChatGPT / Cursor 直接操作 n8n 的 MCP server：读失败执行、就地改工作流、上线前校验与试跑、管凭据、建新流程。

- 亮点：内置 3,815 个节点与 2,352 套模板的知识库，配出来的是真节点和真字段；`n8n_update_partial_workflow` 只提交改动片段，不整份重发；`n8n_autofix_workflow` 自动修常见错误；可同时对接生产 / 预发 / 客户多个实例。
- 注意：n8n 自带的实例级 MCP server 是另一套东西，官方文档里拿 `n8n-mcp` 当连接名时指的是自带的那个，别接错；凭据的增删依赖 n8n 版本的 API 能力。
- 链接：https://github.com/czlonkowski/n8n-mcp
- 收录：2026-11-29
- 更新：2026-12-13

### prometheus/prometheus-mcp（原 prometheus-mcp-server）— 156 ★
Prometheus 官方组织出的 MCP server：让 LLM 直接跑 PromQL、查指标与告警规则、检索官方文档。

- 亮点：监控排障从「贴截图问模型」变成「自己跑查询再解释」——支持执行 PromQL、列指标与元数据、看告警与规则、查文档，官方仓库跟着 Prometheus 版本走；适合把「为什么这条延迟高」这类问题交给 agent 自查。
- 注意：星数只有 150，属小而官方；已改名为 prometheus-mcp，末次提交 2026-11-30，接生产 Prometheus 前先用只读账号试，避免 agent 误删规则。

- 链接：https://github.com/prometheus/prometheus-mcp
- 收录：2026-11-30
- 更新：2026-12-13

### headroomlabs-ai/headroom — 81,952 ★
给 agent 压缩上下文的工具，三种用法：Python/TS 库、本地代理、MCP server，把工具输出、日志、JSON、RAG 片段压到更少 token 再喂给模型。

- 亮点：官方给出的实测是编码 agent 约省 20% token、JSON 场景省 60–95%，关键行（如 FATAL 日志）按字节保留；压缩全在本地完成不出网；MCP 侧暴露 headroom_compress / headroom_retrieve / headroom_stats，原文可用 retrieve 回取。
- 注意：压缩必然有损，长任务需保留 retrieve 兜底；非官方项目，建议先在旁路或只对日志类内容启用。
- 链接：https://github.com/headroomlabs-ai/headroom
- 收录：2026-12-01
- 更新：2026-12-13

### shanselman/sandbox-mcp — 507 ★
给 agent 一台全新、用完即毁的 Windows 11 真机（不是容器伪装的 Windows）：开机、部署、点按控件、抓崩溃、留证据、销毁。

- 亮点：`sbx` CLI 可独立使用，MCP adapter 为可选层；官方实测端到端 GUI 采样约 40–50 秒；适合复现「在我机器上是好的」类问题与冒烟测试；v1.2.0 便携版自带 Node，无需 npm。
- 注意：会启动真实虚拟机并涉及管理员级操作，首次安装按其 agent-setup 文档逐步确认。
- 链接：https://github.com/shanselman/sandbox-mcp
- 收录：2026-12-02
- 更新：2026-12-13

### hridaya423/phonedriver — 483 ★
让 agent 操作真机或模拟器的 Android / iPhone：读屏、点按、回报变化，付款类动作前先向人确认。

- 亮点：自述在九类手机任务上 token 总量比 mobile-mcp 少 6.9 倍；MCP（Claude Code / Codex / Cursor）与 CLI 两种用法；AGPL-3.0，2026-11-08 建库、12-01 仍在提交。
- 链接：https://github.com/hridaya423/phonedriver
- 收录：2026-12-02
- 更新：2026-12-13

### koala73/worldmonitor — 92,913 ★
实时全球情报仪表盘，同时对外提供托管 MCP server（`https://worldmonitor.app/mcp`）与 REST API，把新闻、地缘冲突、航运卡点、市场行情、国家风险等公开数据直接喂给 agent。

- 亮点：MCP 走 Streamable HTTP，`tools/list` 公开无需密钥，`tools/call` 用 `X-WorldMonitor-Key` 头或 OAuth 鉴权；先用 `npx worldmonitor tools` 即可在终端点出全部工具再决定接入。同一份数据有多入口：Tauri 桌面端、`npx worldmonitor` 终端仪表盘（地图、新闻、市场、冲突、军机、气候、预测市场、直播电视，免 API key）、`api.worldmonitor.app` 的 OpenAPI 规范，以及 Python / Node / Ruby / Go / Rust 官方 SDK。还按 MCP 草案 skills 扩展（`skills/list`、`skill://` 资源读取）发布自家 Agent Skills，「MCP + Skills 双栈」的少见样本。
- 注意：AGPL-3.0；MCP 是托管服务不是本地进程，`tools/call` 需申请 API key（worldmonitor.app/pro），引用数据前核对其口径与时效。
- 链接：https://github.com/koala73/worldmonitor
- 收录：2026-12-02
- 更新：2026-12-13

### zhouxiaoka/autoclip — 23,853 ★
本地优先的开源 AI 剪辑工具，同时带 MCP server：给一条长视频（播客、访谈、课程），自动切成短视频并生成字幕、封面与发布文案，适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

- 亮点：开源版 OpusClip 替代，剪辑与转写都在本地跑、不订阅；MCP server 让 agent 直接驱动「一键出片」流程；12-02 当日 +793 星，中文文档与桌面端齐全。
- 注意：抽帧与 Whisper 转写吃机器资源，长视频先用小样试跑；自动生成的字幕与文案仍要人工核事实与合规。
- 链接：https://github.com/zhouxiaoka/autoclip
- 收录：2026-12-03
- 更新：2026-12-13

### haris-musa/excel-mcp-server — 4,418 ★
Excel MCP server：让 Claude / Cursor / Codex 直接读写 .xlsx，做带图表、透视表、切片器与公式的工作簿。

- 亮点：不是「生成 CSV 再转换」，而是在 Excel 对象模型上建表、设格式、插图表，适合把报表流水线整段交给 agent；MIT，12-03 仍有提交。
- 链接：https://github.com/haris-musa/excel-mcp-server
- 收录：2026-12-04
- 更新：2026-12-13

### DayuanJiang/next-ai-draw-io — 37,511 ★
一句话让 AI 在真实 draw.io 画布上画架构图 / 流程图 / 时序图，并提供 MCP server 供 Claude Code、Cursor、VS Code 调用。

- 亮点：内置 AWS / Azure / GCP / K8s 图标库；每次 AI 改动都有可对比、可回滚的版本卡；截图、PDF、Markdown 也能反向重绘成图。
- 注意：MCP 只是三种形态之一（另有 Web 与桌面端），需自填模型 API Key。
- 链接：https://github.com/DayuanJiang/next-ai-draw-io
- 收录：2026-12-05
- 更新：2026-12-13

### t8y2/dbx — 33,078 ★
25 MB 的跨平台数据库客户端，支持 100+ 数据库，自带 AI 助手与 MCP Server。

- 亮点：MySQL / PostgreSQL / SQLite / Redis / MongoDB 一把梭，桌面、Docker、CLI 三形态；用 MCP 让 agent 直接查库、看表结构，省掉手写连接串。
- 注意：国产项目，中文文档与社群（QQ / 微信 / 飞书群）齐全；接生产库建议用只读账号。
- 链接：https://github.com/t8y2/dbx
- 收录：2026-12-05
- 更新：2026-12-13

### activepieces/activepieces — 26,033 ★
开源版 Zapier，同时提供约 400 个 MCP server，把自动化流程直接暴露给 AI agent 调用。

- 亮点：一条流程既能当自动化跑，也能当 agent 的工具；可自托管，MIT 协议。
- 注意：体量大、偏团队集成场景，个人单机用户偏重。
- 链接：https://github.com/activepieces/activepieces
- 收录：2026-12-05
- 更新：2026-12-13

### sansan0/TrendRadar — 64,329 ★
中文舆情 / 热榜监控工具，自带 MCP server（v4.2.0），让 agent 直接查多平台热点、RSS 与 AI 简报。

- 亮点：Docker 一键起，微信 / 飞书 / 钉钉 / Telegram / Bark 等渠道推送；MCP 侧做实时检索、情感与趋势分析，数据本地自持。
- 链接：https://github.com/sansan0/TrendRadar
- 收录：2026-12-06
- 更新：2026-12-13

### ahujasid/mcp-for-blender — 38,574 ★
Blender 的 MCP 接入（原 blender-mcp），让任意 LLM 用提示词做 3D 建模、场景搭建与编辑。

- 注意：社区维护、非 Blender 官方；PyPI 包已改名 mcp-for-blender，老配置无需改动，只认本仓库发布的包。
- 链接：https://github.com/ahujasid/mcp-for-blender
- 收录：2026-12-06
- 更新：2026-12-13

### GLips/Figma-Context-MCP — 16,434 ★
把 Figma 设计数据直接喂给 Cursor 等编码 agent 的 MCP server（Framelink MCP for Figma）。
- 亮点：拿到 Figma 布局数据后一次成型还原设计，明显好于贴截图的做法；MIT，npm 包 `figma-developer-mcp`。
- 链接：https://github.com/GLips/Figma-Context-MCP
- 收录：2026-12-07
- 更新：2026-12-13

### CursorTouch/Windows-MCP — 12,803 ★
让 agent 直接操作 Windows 桌面的 MCP server（Computer Use for Windows）。
- 亮点：补齐「本地 Windows 环境自动化」这块空白，装软件、改系统设置、点 GUI 这类只能手动完成的事可以交给 agent 跑。
- 链接：https://github.com/CursorTouch/Windows-MCP
- 收录：2026-12-07
- 更新：2026-12-13

### xerj-org/xerj — 26,831 ★
Rust 单二进制实现的 AI 搜索引擎 + MCP server，给 agent 和 bot 直接调搜索。

- 亮点：Apache-2.0；自带 Query-1 检索模式；官方称在 reference coding 场景下输出 token 少 2.7 倍（发布方口径，未独立复核）。
- 链接：https://github.com/xerj-org/xerj
- 收录：2026-12-08
- 更新：2026-12-13

### EL4CTEO/rust-blender-mcp — 1,358 ★
Blender 的 Rust 版 MCP server：建模、材质、渲染操作封装成工具，作者自测工具调用比 Python 实现快 20–30 倍。

- 亮点：单 crate 分发、装好即用；与已收录 ahujasid/mcp-for-blender 是同一需求的两条实现路线，后者的主要抱怨点正是调用慢。
- 链接：https://github.com/EL4CTEO/rust-blender-mcp
- 收录：2026-12-09
- 更新：2026-12-13

### meka-im/google-trends-for-agent — 543 ★
给 agent 用的 Google Trends 数据源：MIT 开源，CLI 与 MCP 两种入口，用数十个 Google Ads 锚点把相对热度换算成可比的日搜索量。

- 亮点：pytrends 停更后的替代路线，输出「能横向比较的量」而不是 0–100 指数。
- 注意：搜索量为校准估算值，不等同官方绝对量。
- 链接：https://github.com/meka-im/google-trends-for-agent
- 收录：2026-12-09
- 更新：2026-12-13

### budtmo/docker-android — 16,286 ★
Docker 里跑 Android 模拟器（noVNC 网页操作 + 录屏 + ADB），并内置 MCP server 与 AI-agent 入口，让 agent 真的去点手机 App。

- 亮点：移动端 UI 自动化终于有了可复现环境——同一镜像在 CI 里起模拟器，agent 用 MCP 工具点按、输字、截图取证，不用接真机或云测。
- 注意：镜像体积大、首次拉取慢；要流畅需宿主开 KVM 加速，无 KVM 时只适合做轻量验证。
- 链接：https://github.com/budtmo/docker-android
- 收录：2026-12-10
- 更新：2026-12-13

### casdoor/casdoor — 15,077 ★
面向 agent 的身份与访问管理（IAM）：开源 OAuth/OIDC/CAS 服务，外加 LLM MCP 网关与 agent 鉴权，把「agent 用谁的权限调哪个工具」收进一处。

- 亮点：多 agent 共享同一批 MCP 工具时不必各自塞密钥，可按用户、按工具粒度授权并留调用审计；已有 Go + 前端控制台，可直接自托管。
- 注意：是完整 IAM 平台而非轻量网关，小项目接入成本偏高，先评估是否已有统一身份体系。
- 链接：https://github.com/casdoor/casdoor
- 收录：2026-12-10
- 更新：2026-12-13

### Tencent/WeKnora — 39,373 ★
腾讯开源的 LLM 知识平台：把文档变成可查的 RAG、能自主推理的 agent 与自维护 Wiki，并内置 MCP Server，可把知识库发布给 Cursor、Claude 等工具。

- 亮点：Go 编写；MCP 端点为每个 workspace 独立 `/mcp/<endpoint_id>`（Streamable HTTP），各自带 token、知识库范围、限流与工具分组；12-10 仍有提交。
- 注意：面向企业知识库场景，部署与权限模型偏重，个人小项目是过度设计。
- 链接：https://github.com/Tencent/WeKnora
- 收录：2026-12-11
- 更新：2026-12-13

### Evil0ctal/Douyin_TikTok_Download_API — 21,874 ★
自托管的抖音 / TikTok 数据采集与无水印下载 API，同一套服务层同时提供 REST、MCP server 与 CLI。

- 亮点：Python + Apache-2.0，`docker compose up` 起服务，内置身份池与 PostgreSQL 存储；抓回的素材可在本机离线转文字，agent 通过 MCP 就能驱动全流程。
- 注意：平台风控与合规风险由使用者承担，商用前先确认授权范围。
- 链接：https://github.com/Evil0ctal/Douyin_TikTok_Download_API
- 收录：2026-12-11
- 更新：2026-12-13

### BeehiveInnovations/pal-mcp-server — 11,902 ★
把 Claude Code / Gemini CLI / Codex CLI 接上第二个模型（Gemini、OpenAI、OpenRouter、Grok、Ollama 等），做「另一个模型怎么看」的复核。

- 适用：一个模型写、另一个模型挑错；也可把长上下文丢给别家模型处理。
- 链接：https://github.com/BeehiveInnovations/pal-mcp-server
- 收录：2026-12-12
- 更新：2026-12-13

### qybaihe/bla — 8,707 ★
Blue Defense（BLA）开源 MCP server + CLI，在 agent 执行链路里给 JS/TS 项目加一层防护。

- 适用：给编码 agent 的安全兜底；新仓库，近一周仍在提交。
- 链接：https://github.com/qybaihe/bla
- 收录：2026-12-12
- 更新：2026-12-13

### DIYgod/pinky — 3,384 ★
让任意 MCP agent（macOS / Windows / Linux 侧）操作你的 iPhone 或 Android 手机，关键步骤留给人确认。

- 适用：手机上的重复点击、App 内取数式操作；作者 DIYgod 维护，当日有提交。
- 链接：https://github.com/DIYgod/pinky
- 收录：2026-12-12
- 更新：2026-12-13

### Panniantong/Agent-Reach — 119,858 ★
给 agent 装「看全网」的能力：一个 CLI 读写 Twitter / Reddit / YouTube / GitHub / Bilibili / 小红书，作者称零 API 费用。

- 亮点：12 万星量级，把多平台抓取收进同一入口，省掉一个平台接一个 MCP 的维护成本；Python 实现，Claude Code / Cursor 可直接调用。
- 注意：走各站点公开页面，改版与风控会直接影响可用性；抓取前先确认目标站条款与账号权限。
- 链接：https://github.com/Panniantong/Agent-Reach
- 收录：2026-12-13

### microsoft/azure-devops-mcp — 2,114 ★
微软官方的 Azure DevOps MCP：让 agent 直接读写工作项、仓库、流水线与 PR，不必在浏览器和终端之间来回切。

- 亮点：官方维护、12-12 仍有提交；对已用 Azure DevOps 的团队，是把「查工作项 / 触发流水线」接进 agent 会话的最短路径。
- 注意：需 Azure DevOps 组织授权与 PAT，权限按最小范围给；非 Azure DevOps 用户无价值。
- 链接：https://github.com/microsoft/azure-devops-mcp
- 收录：2026-12-13

## 调试、评测与索引

### MCPJam/inspector — 2,377 ★
MCP 服务器、MCP app、ChatGPT app 的对话 / 调试 / 评测平台。

- 亮点：安装前可核对工具定义与调用链，避免装上"不知道会做什么"的 server。
- 链接：https://github.com/MCPJam/inspector
- 收录：2026-11-26
- 更新：2026-12-13

### tolkonepiu/best-of-mcp-servers — 241 ★
400 个 MCP servers 按质量分排名，分 34 类，每周更新。

- 亮点：适合当选型索引，而不是逐个翻仓库。
- 链接：https://github.com/tolkonepiu/best-of-mcp-servers
- 收录：2026-11-26
- 更新：2026-12-13

### modelcontextprotocol/inspector — 11,473 ★
MCP 官方的 server 调试工具，一个 npm 包给出 Web / CLI / TUI / mcpdo 四种用法。

- 亮点：`npx @modelcontextprotocol/inspector` 起 Web UI，`--cli` 可脚本化进 CI 与 agent 反馈回路，`--tui` 在终端里交互；当前为 v2 线（开发在 `v2/main`，`main` 放最近发布版），v1 只留安全修复。
- 注意：Inspector 会代管 OAuth token 与 stdio 的 `env:`，默认存系统钥匙串；无钥匙串的环境（没装 libsecret 的 Linux、SSH、容器）会明文写到 `~/.mcp-inspector/secrets.json`，要自己给 key 加密或改成仅内存。
- 链接：https://github.com/modelcontextprotocol/inspector
- 收录：2026-11-28
- 更新：2026-12-13

### punkpeye/awesome-mcp-servers — 99,078 ★
社区维护的 MCP servers 总索引，按领域分章收录，另有简体中文、繁中、日、韩、泰、葡等语言版本。

- 亮点：找 server 的第一入口，条目按用途分区并直连官方仓库；MCP 类索引里星数最高的一档，11-26 仍在更新。
- 注意：收录门槛是「有人提交」，不等于质量背书；真正接入前用 Inspector 核对工具定义与权限范围。
- 链接：https://github.com/punkpeye/awesome-mcp-servers
- 收录：2026-11-28
- 更新：2026-12-13
