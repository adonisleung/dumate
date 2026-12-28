# 羊毛 · 免费额度速查

**口径**：额度为收录当日官方页面快照，开通/下单前请复核官网定价页。三类隐形上限（休眠或缩零、闲置回收、按操作计费）已在各条「限制或坑」标出。「是否需卡」只按官方页面明示判断，未明示写「未核实」。

**核验标记**：`双源`＝两个独立官方页面能对上额度数字与长期免费属性；`单源`＝仅核到一个官方页，降级为候选，不进当日 10 条。

---

## 云与部署

**Oracle Cloud Always Free — 2 台 AMD micro 虚拟机 + Arm A1 2 OCPU/12GB + 200GB 块存储 + 10TB 出网/月**
→ 四家公有云里唯一不设到期日的常驻免费算力，适合长期跑小服务与自建数据库。
- 要点：VM.Standard.E2.1.Micro 最多 2 台（1/8 OCPU、1GB 内存）；Ampere A1 每月 1,500 OCPU 小时 + 9,000 GB 小时，Always Free 账号等价 2 OCPU/12GB，可切成 1 台 2 OCPU 或 2 台 1 OCPU；引导卷最低 47GB，块存储与引导卷合计 200GB；出网 10TB/月；需在「主区域」创建
- 是否需卡：是（注册需信用卡/借记卡验证，官方 FAQ 明示）
- 限制或坑：7 天内 CPU/网络/内存均低于阈值会被判闲置回收；主区域容量不足会报 out of host capacity；每人仅 1 个免费账号
- 有效期：长期 · 最近核验：2026-12-29（Arm 额度已由 4 OCPU/24GB 下调，见「已失效或收紧」）
- 官方链接：https://www.oracle.com/cloud/free/ ；双源：https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- 收录：2026-12-28（最近核验：2026-12-29）

**Azure 免费账户 — $200 额度（30 天）+ 65+ 项永久免费服务 + 20+ 项 12 个月免费**
→ 注册即给的美元额度加一批真·always-free 服务，适合先把静态站、函数、数据库跑起来再决定要不要留。
- 要点：$200 额度限 30 天内用完；12 个月免费额度面向新客户（20+ 项热门服务）；65+ 项 always-free 服务对任何 Azure 账户长期有效；需在 30 天内转 pay-as-you-go 才能继续拿 12 个月免费额度
- 是否需卡：是（注册需手机号 + 非预付信用卡/借记卡做身份验证，验证期可能冻结约 $1 预授权，验证后撤销；学生账户 $100 无需卡）
- 限制或坑：属限时账户（$200/30 天），不是长期免费层；不转 pay-as-you-go，12 个月免费服务拿不到；账号内免费额度用尽后服务会被停用
- 有效期：限时 · 注册起 30 天（$200 额度）；12 个月免费服务需转付费计划后延续
- 官方链接：https://azure.microsoft.com/en-us/free/ ；双源：https://azure.microsoft.com/en-us/pricing/free-services/
- 收录：2026-12-29

**Cloudflare Workers（Workers Free）— 10 万请求/天 + 每次 10ms CPU + KV 1GB**
→ 边缘函数免费层，够跑小 API、Webhook 转发、定时任务与轻量反向代理。
- 要点：100 个 Worker/账号、每 Worker 64 个环境变量、体积 64MiB；含 Workers KV 1GB、10 万次读/天、1,000 次写/天；请求按 UTC 0 点重置
- 是否需卡：否（付费计划才需绑支付方式）
- 限制或坑：10ms CPU 是硬上限（官方称平均请求约 2.2ms，鉴权/SSR/大报文解析容易打满）；超额返回 Error 1027，可设 fail open/fail closed
- 有效期：长期 · 最近核验：2026-12-29
- 官方链接：https://developers.cloudflare.com/workers/platform/limits/ ；双源：https://www.cloudflare.com/plans/developer-platform/
- 收录：2026-12-28（最近核验：2026-12-29）

**Vercel（Hobby）— 100 万 CDN 请求/月 + 100GB 传输/月**
→ 前端与 Serverless 函数托管免费层，部署即可用、自带域名与预览环境。
- 要点：Hobby 为个人计划，含 1M CDN 请求、100GB Fast Data Transfer/月；免费自定义域名；构建与部署有每小时/每日频次上限
- 是否需卡：否（免费计划无需绑卡；官方定价页未写强制绑卡）
- 限制或坑：Hobby 团队无法连接 Git 组织（Organization）仓库；商用限制定价页未明示（未核实）；Hobby 超配额只能等重置，不能按量加购
- 有效期：长期 · 最近核验：2026-12-29（本次复核确认 100GB 传输；1M 请求数沿用 2026-12-28 双源核验）
- 官方链接：https://vercel.com/pricing ；双源：https://vercel.com/docs/limits
- 收录：2026-12-28（最近核验：2026-12-29）

**GitHub Pages — 100GB 带宽/月（软限制）+ 站点 1GB**
→ 公共仓库直接开静态站，适合文档、落地页与作品集。
- 要点：公开仓库 + GitHub Free 即可用；发布站点上限 1GB，源仓库建议上限 1GB；每月 100GB 带宽为软限制；官方另设每小时 10 次构建软限制（改用 Actions 工作流发布不受此限）
- 是否需卡：否
- 限制或坑：仅静态内容（无服务端）；明确禁止当免费电商/SaaS 托管；超软限制可能被限流或停站；私有仓库发布需 GitHub Pro 及以上
- 有效期：长期 · 最近核验：2026-12-29
- 官方链接：https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits ；双源：https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- 收录：2026-12-28（最近核验：2026-12-29）

**AWS Free Tier（Free plan）— 注册 $100 额度 + 最多再 $100，共 $200，覆盖 6 个月**
→ 新客户试用通道，附 30+ 项每月一直免费的用量额度。
- 要点：注册即得 $100；完成引导活动最多再得 $100；额度 6 个月后过期（或先用完，以先到者为准）；期间超额先扣赠送额度；另可无限期使用 30+ 项服务的 always-free 用量
- 是否需卡：未核实（官方 FAQ 本次核到的段落未明示；注册流程通常要求支付方式）
- 限制或坑：仅限从未开过 AWS 账号的新客户；6 个月不可延长；属限时试用，不是长期免费层
- 有效期：限时 · 自注册起 6 个月
- 官方链接：https://aws.amazon.com/free/ ；双源：https://aws.amazon.com/free/faqs/
- 收录：2026-12-28（最近核验：2026-12-29）

## 数据库与存储

**Supabase（Free）— 2 个项目 · 500MB 数据库/项目 · 5GB 出网 · 1GB 文件存储**
→ Postgres + Auth + 对象存储 + 实时订阅的免费套餐，可直接当后端用。
- 要点：共享 CPU、500MB 内存；5GB 出网 + 5GB 缓存出网/月；免费项目 1 周无活动会被暂停，暂停项目不占用 2 个项目额度
- 是否需卡：未核实（定价页未明示免费计划需绑卡）
- 限制或坑：暂停后需手动恢复；免费计划无 PITR 备份（页面标注 Free 不可用）
- 有效期：长期 · 最近核验：2026-12-29
- 官方链接：https://supabase.com/pricing ；双源：https://supabase.com/docs/guides/platform/billing-on-supabase
- 收录：2026-12-28（最近核验：2026-12-29）

**Cloudflare D1（Workers Free）— 10 个库 · 单库 500MB · 账号共 5GB · 读 500 万行/天 · 写 10 万行/天**
→ 建在 Workers 上的 SQLite 兼容 SQL 数据库，免费层够跑小型 API 后端与原型，不用另开数据库账号。
- 要点：每账号 10 个数据库；单库上限 500MB、账号总存储 5GB；Free 每日 500 万行读 + 10 万行写（00:00 UTC 重置）；Time Travel 回滚保留 7 天；单次 Worker 调用最多 1,000 次查询；官方 FAQ 明示 Workers Free 永久保留 D1 免费层
- 是否需卡：否（随 Workers Free，无需绑卡）
- 限制或坑：日限额打满后查询直接报错、要等次日重置；单库 500MB 不可扩，只能拆库；单条查询结果超 50MB 会失败（2026-11-04 起）；单库单线程，吞吐取决于查询耗时
- 有效期：长期 · 最近核验：2026-12-29
- 官方链接：https://developers.cloudflare.com/d1/platform/limits/ ；双源：https://developers.cloudflare.com/d1/platform/pricing/
- 收录：2026-12-29

**MongoDB Atlas Free（M0）— 512MB 存储 + 100 次操作/秒 + 32MB 排序内存**
→ 全托管 MongoDB 的永久免费集群，学习与小型项目够用，省掉自己搭副本集。
- 要点：Free cluster（原 M0）512MB 存储、共享 RAM/vCPU、32MB sort 内存、约 100 ops/s；副本集固定 3 节点；每项目限 1 个 Free cluster
- 是否需卡：未核实（官方定价页未明示；注册流程未见强制绑卡说明）
- 限制或坑：存储不可扩容，超了只能清理或升级；只能部署在部分云厂商/区域（AWS、GCP、Azure 子集）；不能升级 MongoDB 大版本；分片集群不支持
- 有效期：长期 · 最近核验：2026-12-29
- 官方链接：https://www.mongodb.com/pricing ；双源：https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/
- 收录：2026-12-29

**Cloudflare R2（Free）— 10GB 存储 + 100 万 Class A / 1000 万 Class B 请求每月，出网免费**
→ S3 兼容对象存储，出网不收费，适合当图床、备份与静态资源源站。
- 要点：免费额度仅适用于 Standard 存储类；超出后存储 $0.015/GB 起；出网到互联网对所有存储类不收费
- 是否需卡：未核实（R2 需在账户内启用，页面未明示是否强制绑卡）
- 限制或坑：Infrequent Access 存储类不享受免费额度（且取回收费）；免费额度按月计、不累计
- 有效期：长期 · 最近核验：2026-12-29
- 官方链接：https://developers.cloudflare.com/r2/pricing/ ；双源：https://www.cloudflare.com/plans/developer-platform/
- 收录：2026-12-28（最近核验：2026-12-29）

## 监控与邮件

暂无已核实条目。Sentry 定价页写明免费 Developer 计划含 5,000 errors/月、1 个用户，但第二官方页（docs.sentry.io）只写「免费计划有相近预设」未给出同一数字，转候选；Resend 官方定价页只明确「Free 每日 100 封」，月度额度未写清，转候选。

## AI 与 API

暂无已核实条目。Cloudflare Workers AI 官方定价页写明 Workers Free 每天 10,000 Neurons，但目前只核到一个官方页（另一官方页本次 404），转候选；Cohere 试用 key 每月 1,000 次调用仅 docs 单源，转候选。ai.google.dev、huggingface.co、mistral.ai、neon.com、turso.tech、upstash.com 本次请求超时或不可达，未取得一手额度数据，不做收录。

## 域名与网络

暂无已核实条目。

## 国内可用

暂无已核实条目。本次未取得国内厂商官方定价页的一手核对，不用转述数字凑数。

## 已失效或收紧

**Oracle Cloud Always Free · Arm 计算额度减半（变更：2026 年内）**
- 变更内容：Ampere A1 免费额度由 4 OCPU / 24GB 下调为 2 OCPU / 12GB（官方文档现行表述为每月 1,500 OCPU 小时 + 9,000 GB 小时）。AMD 2 台 micro、200GB 块存储、10TB 出网/月不变。
- 影响：单机跑内存型服务（自建 Postgres、向量库、缓存）需重新评估规格；老账号若已占满 4 OCPU，缩容前先核对当前计费。
- 官方链接：https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- 核验：2026-12-29（复核，额度未再变化）

**GitHub Actions · 计费单位由「分钟」改为「金额」（变更，额度等值）**
- 变更内容：官方计费文档按「含赠 compute 额度（美元）」表述，GitHub Free 为 $12/月（文档举例 $300 覆盖 50,000 分钟 Linux，即 $0.006/分钟，折算 $12 ≈ 2,000 Linux 分钟）；定价页仍写「2,000 CI/CD 分钟/月」，两处对不上，以计费文档为准。
- 影响：私有仓库按折算金额扣减；公共仓库标准 runner 仍完全免费，不计入额度。
- 官方链接：https://docs.github.com/en/billing/concepts/product-billing/github-actions
- 核验：2026-12-28（本次未复核）

**Netlify · 免费计划改用 credits 计费（变更，Free 额度数字未核实）**
- 变更内容：官方定价页现以 credits 池统一计 deploys/函数计算/带宽/请求/AI 调用（例：生产部署 15 credits/次、带宽 20 credits/GB、请求 2 credits/万次），Free 计划仍标「$0 / forever」，但页面未写出 Free 每月包含多少 credits；Pro 为 3,000 credits/月。
- 影响：原先按「100GB 带宽 + 300 构建分钟」估算用量的习惯失效，需在控制台看当月 credit 消耗。
- 官方链接：https://www.netlify.com/pricing/
- 核验：2026-12-29（Free 具体 credits 数额未核实，故不进当日 10 条）

## 候选（未达双源，未进当日 10 条）

- **Sentry Developer**：5,000 errors/月、1 个用户、14 天 Business 试用（https://sentry.io/pricing）；docs 页未给出同一数字，单源。
- **Cloudflare Workers AI**：Workers Free 每天 10,000 Neurons，超出 $0.011/千 Neurons（https://developers.cloudflare.com/workers-ai/platform/pricing/）；第二官方页本次 404，单源。
- **Cohere 试用 key**：每月 1,000 次 API 调用，免费但受限（https://docs.cohere.com/docs/rate-limits）；pricing 页超时，单源。
- **Redis Cloud Free**：30MB 单库共享部署（https://redis.io/cloud/pricing/）；第二官方页本次 404，单源。
- **Backblaze B2**：首 10GB 存储永久免费、出网 3× 存储免费、API 调用免费（https://www.backblaze.com/cloud-storage/pricing)；第二官方页 403/404，仅单源。
- **Resend**：Free 每日 100 封已核实，月度额度未在官方页写清（https://resend.com/pricing）；未核实。
- **Neon / Hugging Face / Google Gemini API / Mistral / Turso / Upstash**：官方定价或限额页本次超时或不可达，未核实。
