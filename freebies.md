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
- 要点：10 万请求/天为账号内所有 Worker 脚本合计，UTC 0 点重置；每次调用 10ms CPU 硬上限；最多 100 个 Worker 脚本；静态资源请求免费且不限量；含 Workers KV 1GB 存储 + 10 万读/天 + 1,000 写/删除/列/天
- 是否需卡：否（付费计划才需绑支付方式）
- 限制或坑：10ms CPU 是硬上限（官方称平均请求约 2.2ms，鉴权/SSR/大报文解析容易打满）；超额返回 Error 1027，可设 fail open/fail closed；KV 写操作每日仅 1,000 次，做计数器要留意
- 有效期：长期 · 最近核验：2026-12-31（双源：Workers limits 页 + Workers 定价页，两处同为 100,000 请求/天、10ms CPU）
- 官方链接：https://developers.cloudflare.com/workers/platform/limits/ ；双源：https://developers.cloudflare.com/workers/platform/pricing/
- 收录：2026-12-28（最近核验：2026-12-31）

**Vercel（Hobby）— 100 万 CDN 请求/月 + 100GB 传输/月 + 100 万函数调用/月**
→ 前端与 Serverless 函数托管免费层，部署即可用、自带域名与预览环境。
- 要点：Hobby 为个人计划，含 1M CDN 请求、100GB Fast Data Transfer/月；Functions 100 万调用/月，Fluid Active CPU 4 小时、Provisioned Memory 360 GB-hrs；ISR 100 万读 + 20 万写；Blob 1GB + 1 万简单操作；项目上限 200、每日 100 次部署
- 是否需卡：否（免费计划无需绑卡；官方定价页未写强制绑卡）
- 限制或坑：Hobby 团队无法连接 Git 组织（Organization）仓库；构建单次上限 45 分钟、并发部署 1 个；Hobby 超配额只能等重置，不能按量加购
- 有效期：长期 · 最近核验：2026-12-31（定价页今日复核：CDN 1M 请求/月、Fast Data Transfer 100GB/月；docs/limits 页同日复核未单列这两个数字）
- 官方链接：https://vercel.com/pricing ；双源：https://vercel.com/docs/limits
- 收录：2026-12-28（最近核验：2026-12-31）

**GitHub Pages — 100GB 带宽/月（软限制）+ 站点 1GB**
→ 公共仓库直接开静态站，适合文档、落地页与作品集。
- 要点：公开仓库 + GitHub Free 即可用；发布站点上限 1GB，源仓库建议上限 1GB；每月 100GB 带宽为软限制；每小时 10 次构建软限制（改用 Actions 工作流发布不受此限）；单次部署超 10 分钟会超时
- 是否需卡：否
- 限制或坑：仅静态内容（无服务端）；明确禁止当免费电商/SaaS 托管；超软限制可能被限流（429）或停站；私有仓库发布需 GitHub Pro 及以上
- 有效期：长期 · 最近核验：2026-12-31（limits 页今日复核：100GB/月软限制、站点 1GB、10 次构建/小时）
- 官方链接：https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits ；双源：https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- 收录：2026-12-28（最近核验：2026-12-31）

**AWS Free Tier（Free plan）— 注册 $100 额度 + 最多再 $100，共 $200，覆盖 6 个月**
→ 新客户试用通道，附 30+ 项每月一直免费的用量额度。
- 要点：注册即得 $100；完成引导活动最多再得 $100；额度 6 个月后过期（或先用完，以先到者为准）；期间超额先扣赠送额度；另可无限期使用 30+ 项服务的 always-free 用量
- 是否需卡：未核实（官方 FAQ 本次核到的段落未明示；注册流程通常要求支付方式）
- 限制或坑：仅限从未开过 AWS 账号的新客户；6 个月不可延长；属限时试用，不是长期免费层
- 有效期：限时 · 自注册起 6 个月
- 官方链接：https://aws.amazon.com/free/ ；双源：https://aws.amazon.com/free/faqs/
- 收录：2026-12-28（最近核验：2026-12-29）

## 数据库与存储

**Supabase（Free）— 2 个活跃项目 · 500MB 数据库/项目 · 5GB 出网 + 5GB 缓存出网 · 1GB 文件存储**
→ Postgres + Auth + 对象存储 + 实时订阅的免费套餐，可直接当后端用。
- 要点：共享 CPU、500MB 内存；50,000 MAU；Edge Functions 50 万次调用/月；Realtime 200 并发连接 + 200 万条消息/月；日志留存 1 天
- 是否需卡：未核实（定价页未明示免费计划需绑卡）
- 限制或坑：免费项目 1 周无活动会被暂停（暂停项目不占 2 个项目额度，可无限暂停）；暂停后需手动恢复；免费计划无自动备份、无 PITR；单文件上传上限 50MB
- 有效期：长期 · 最近核验：2026-12-31（定价页与 billing 文档同日复核：2 个活跃项目、500MB 库、5GB+5GB 缓存出网、1GB 存储、50,000 MAU）
- 官方链接：https://supabase.com/pricing ；双源：https://supabase.com/docs/guides/platform/billing-on-supabase
- 收录：2026-12-28（最近核验：2026-12-31）

**Turso（Free）— 100 个数据库 · 5GB 存储 · 5 亿行读/月 · 1,000 万行写/月 · 3GB 同步**
→ 边缘 SQLite（libSQL）托管，单库按文件算，适合多租户小库与读多写少的应用。
- 要点：Free 含 100 个数据库、5GB 总存储、5 亿行读 + 1,000 万行写/月、3GB Embedded Sync/月；Point-in-Time Restore 保留 1 天；闲置库不额外计费；官方称库无冷启动、始终可响应
- 是否需卡：否（定价页明示 no credit card required）
- 限制或坑：Free 无超额计费通道，超限后具体行为（限速还是拒绝）官方未明示，属未核实；2026-10-02 官方宣布 Turso 被 Supabase 收购，服务与计费暂按现状运行，长期走向待观察；写入集中在单主库，跨洲写延迟高
- 有效期：长期 · 最近核验：2026-12-30
- 官方链接：https://turso.tech/pricing ；双源：https://turso.tech/blog/turso-cloud-debuts-the-new-developer-plan
- 收录：2026-12-30

**Cloudflare D1（Workers Free）— 10 个库 · 单库 500MB · 账号共 5GB · 读 500 万行/天 · 写 10 万行/天**
→ 建在 Workers 上的 SQLite 兼容 SQL 数据库，免费层够跑小型 API 后端与原型，不用另开数据库账号。
- 要点：每账号 10 个数据库；单库上限 500MB、账号总存储 5GB；Free 每日 500 万行读 + 10 万行写（00:00 UTC 重置）；Time Travel 回滚保留 7 天
- 是否需卡：否（随 Workers Free，无需绑卡）
- 限制或坑：日限额打满后查询直接报错、要等次日重置；单库 500MB 不可扩，只能拆库；单条查询结果超 50MB 会失败（2026-11-04 起）；单库单线程，吞吐取决于查询耗时
- 有效期：长期 · 最近核验：2026-12-30（数字与 2026-12-29 双源一致）
- 官方链接：https://developers.cloudflare.com/d1/platform/limits/ ；双源：https://developers.cloudflare.com/d1/platform/pricing/
- 收录：2026-12-29（最近核验：2026-12-30）

**MongoDB Atlas Free（M0）— 512MB 存储 + 100 次操作/秒 + 32MB 排序内存**
→ 全托管 MongoDB 的永久免费集群，学习与小型项目够用，省掉自己搭副本集。
- 要点：Free cluster（原 M0）512MB 存储、共享 RAM/vCPU、32MB sort 内存、约 100 ops/s；副本集固定 3 节点；每项目限 1 个 Free cluster；进出各 10GB/滚动 7 天、最多 500 连接、100 个库 + 500 个集合
- 是否需卡：未核实（官方定价页未明示；注册流程未见强制绑卡说明）
- 限制或坑：存储与内存不可扩容，超了只能清理或升级；只能部署在部分云厂商/区域；不能升级 MongoDB 大版本、不支持分片；30 天零连接会被自动暂停；备份仅私有预览
- 有效期：长期 · 最近核验：2026-12-31（定价页 FAQ 今日复核：free-forever M0，512MB 存储、32MB 排序内存、约 100 ops/s）
- 官方链接：https://www.mongodb.com/pricing ；双源：https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/
- 收录：2026-12-29（最近核验：2026-12-31）

**Cloudflare R2（Free）— 10GB 存储 + 100 万 Class A / 1000 万 Class B 请求每月，出网免费**
→ S3 兼容对象存储，出网不收费，适合当图床、备份与静态资源源站。
- 要点：免费额度仅适用于 Standard 存储类；出网到互联网对所有存储类不收费；Class A（写/列）100 万、Class B（读）1000 万每月
- 是否需卡：未核实（R2 需在账户内启用，页面未明示是否强制绑卡）
- 限制或坑：Infrequent Access 存储类不享受免费额度（且取回收费）；免费额度按月计、不累计；付费部分价格将变：Standard 存储自 2027-01-01 起由 $0.015 上调至 $0.0185/GB-month（官方 changelog，免费 10GB 额度不变）
- 有效期：长期 · 最近核验：2026-12-31（双源：R2 定价页 + 开发者平台计划页，同为 10 GB/月、1M Class A、10M Class B）
- 官方链接：https://developers.cloudflare.com/r2/pricing/ ；双源：https://www.cloudflare.com/plans/developer-platform/
- 收录：2026-12-28（最近核验：2026-12-31）

## 监控与邮件

**Healthchecks.io（Hobbyist）— 20 个定时任务检查 · 每个检查留 100 条日志**
→ cron / 定时脚本的「死人开关」：任务没按时 ping 就发邮件告警，不用自建监控。
- 要点：Hobbyist 计划 $0/月，含 20 个 check、每个 check 保留 100 条日志；支持邮件告警与 Webhook/第三方集成；服务端 BSD 许可、可自托管
- 是否需卡：否（$0 计划注册即用，页面未要求绑卡）
- 限制或坑：20 个 check 是账号级上限，官方 FAQ 明示禁止多开账号绕过（会被要求降量直至删号）；SMS / 电话告警未列入 Hobbyist（Business 起含 50 条 SMS + 20 条电话额度）
- 有效期：长期 · 最近核验：2026-12-31
- 官方链接：https://healthchecks.io/pricing/ ；双源：https://healthchecks.io/docs/faq/
- 收录：2026-12-31

**Resend（Free）— 3,000 封/月 + 100 封/天，含 3 个域名、3 个收件箱、1 万次自动化**
→ 事务邮件 API + SMTP，免费层可直接跑验证码、通知、订单类邮件。
- 要点：3,000 封/月、100 封/天（UTC 日历日）；3 个已验证域名、3 个 inbox、10,000 次 Automation Runs、5 个 AI credits、30 天数据留存；RESTful API + SMTP 中继 + 官方 SDK + 定时发送 + Webhook 均含在 Free
- 是否需卡：否（官方 FAQ 称提供 free-forever 计划，注册流程未见绑卡要求）
- 限制或坑：每日 100 刚好等于月度均值，忙一天就撞顶；发信与收信都计数，一封多收件人（To/CC/BCC）按人头各算 1 封；超额返回 429（daily_quota_exceeded / monthly_quota_exceeded），官方不排队不重试；未验证域名只能用 onboarding@resend.dev 且仅发给自己；Free 无 SSO
- 有效期：长期（官方称 free-forever）· 最近核验：2026-12-31（定价页与 quota 文档同日复核：3,000 封/月 + 100 封/天）
- 官方链接：https://resend.com/pricing ；双源：https://resend.com/docs/knowledge-base/account-quotas-and-limits
- 收录：2026-12-30（最近核验：2026-12-31）

## AI 与 API

**OpenRouter（Free）— 25+ 个免费模型 · 20 请求/分钟 · 50 请求/天（累计充值满 10 美元后 1,000/天）**
→ 一个 API Key 打通多家模型的聚合网关，`:free` 模型可直接跑原型、轻量 Agent 与模型对比。
- 要点：免费模型 ID 以 `:free` 结尾；限额按「累计充值金额」分档——不足 10 美元为 20 req/min + 50 req/天，达 10 美元起为 20 req/min + 1,000 req/天（官方称临界点实际自 9 美元起算）；Free 计划平台手续费 N/A；定价页标 25+ 个免费模型
- 是否需卡：否（注册即可用免费模型，只有充值才需支付方式）
- 限制或坑：余额为 0 时连免费模型也可能报 402，需保持正余额；免费模型多为社区/小模型，可用性随上游波动；日限额按 UTC 0 点重置；BYOK（自带 key）请求不受这套免费限额约束
- 有效期：长期 · 最近核验：2026-12-31
- 官方链接：https://openrouter.ai/docs/api-reference/limits ；双源：https://openrouter.ai/pricing
- 收录：2026-12-31

## 域名与网络

**Let's Encrypt — 免费 DV TLS 证书，不限张数（按域名限速）**
→ 自动化签发 90 天证书，是自建站/自建服务省掉证书年费的标准做法。
- 要点：证书免费、90 天有效（可选 6 天短期证书），支持多域名（SAN）与通配符（须 DNS-01）；单证书最多 100 个标识符；官方建议 90 天证书每 60 天续期
- 是否需卡：否（非营利机构 ISRG 运营，无账号费）
- 限制或坑：限速为 token bucket：每个注册域 50 张/7 天、同一标识符集合 5 张/7 天、每账号 300 新订单/3 小时、每标识符每小时 5 次验证失败；撤销证书不会重置限额；调试务必用 staging 环境，否则易把生产额度打满；只发证书，不管域名与托管
- 有效期：长期 · 最近核验：2026-12-31（限速页今日复核：每注册域 50 张/7 天、同一标识符集合 5 张/7 天）
- 官方链接：https://letsencrypt.org/docs/rate-limits/ ；双源：https://letsencrypt.org/docs/faq/
- 收录：2026-12-30（最近核验：2026-12-31）

## 国内可用

暂无已核实条目。本次未取得国内厂商官方定价页的一手核对（阿里云/腾讯云免费额度多为限时试用且页面需登录），不用转述数字凑数。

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

**Cloudflare R2 · Standard 存储单价上调（变更：2027-01-01，付费部分）**
- 变更内容：R2 Standard 存储由 $0.015 上调至 $0.0185/GB-month，2027-01-01 生效；现有按量付费订阅 2027-03-15 起适用新价。免费 10GB 额度与 Class A/B 请求额度不变。
- 影响：超过 10GB 的部分成本上升约 23%，大容量图床/备份需重算。
- 官方链接：https://developers.cloudflare.com/changelog/post/2026-12-08-r2-pricing-update/
- 核验：2026-12-30（官方 changelog 与 Workers 定价页两处一致）

## 候选（未达双源，未进当日 10 条）

- **Neon（Free）**：100 个项目、每项目 100 CU-hours、1GB 存储/项目（账号 20GB）、每项目 5GB 出网、10 分支/项目，永久免费且免卡（https://neon.com/pricing）；docs 的 plans 页本次两次超时，数字单源。
- **Upstash Redis（Free）**：单库 250MB、50 万命令/月、10GB 带宽/月，免卡（https://upstash.com/pricing/redis）；文档定价页超时，单源。
- **Sentry Developer**：5,000 errors/月、50 replays、5GB logs、1 用户、10 个看板（https://sentry.io/pricing/）；docs 定价页只说「Free 有相近预设」，未给同一数字，额度数字单源。
- **Cloudflare Workers AI**：Workers Free 每天 10,000 Neurons，超出按 $0.011/千 Neurons（且需 Workers Paid）（https://developers.cloudflare.com/workers-ai/platform/pricing/）；limits 页与开发者平台计划页均未列同一数字，仍单源（2026-12-31 核对）。
- **Redis Cloud Free**：30MB 单库共享部署（https://redis.io/cloud/pricing/）；第二官方页 404，单源。
- **Backblaze B2**：首 10GB 存储永久免费、出网 3× 存储免费、API 调用免费（https://www.backblaze.com/cloud-storage/pricing）；第二官方页 403/404，仅单源。
- **Cohere 试用 key**：每月 1,000 次 API 调用、Chat 20 req/min（https://docs.cohere.com/docs/rate-limits）；cohere.com/pricing 两次请求均超时，单源。
- **UptimeRobot Free**：50 个监控、5 分钟检测间隔、无需信用卡（https://uptimerobot.com/pricing/）；帮助中心与 FAQ 页为 JS 渲染，未取到同数字的第二官方页，单源。
- **Hugging Face / Google Gemini API / Mistral**：官方定价或限额页本次超时或不可达，未核实。
