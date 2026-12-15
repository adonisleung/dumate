# 国内社区与工具

> 小红书、腾讯 SkillHub、即刻 / V2EX / 掘金上讨论较多的 AI 工具、skill 玩法与平台形态。
> 说明：小红书站内需登录且反爬，本文件条目为公开文章或聚合页转述，均附原文链接；Star / 热度为采集当日数值。

## Skill 榜单与平台

### 腾讯 WorkBuddy：近 50 家头部 AI 创作工具上线「Buddy应用」（2026-12-15 官方宣布）
Flova、开拍、LibTV、美图设计室、Nova AI、OiiOii、TapNow、WorkRally、阅文短视频助手等近 50 家创作工具以 Buddy 应用形式接入，覆盖漫剧、短视频、有声播客、音乐等近 20 个内容品类。

- 数据：LibTV 累计调用超 700 万次、Flova 超 280 万次、美图设计室累计超百万次、OiiOii 单日生成漫剧内容超 3000 条。
- 观察：竞争点从"谁家模型强"转向"谁的技能与工作流被装进同一个工作台"，Skill 与 Connector 成了分发入口。
- 来源：https://www.pingwest.com/a/320742
- 收录：2026-12-16
- 更新：2026-12-16

### 网易号《同一任务，技能 92 个 token，MCP 服务器最高 3305 个》（2026-12-15）
同一套 8 个工具、同一任务，在 2026-12-12 的 Claude Code 上对比：SKILL.md 方案在任何调用前只占 92 token，MCP 服务器则在 318–3305 token 之间。

- 观察：能力等价时 Skill 的上下文税远低于常驻 MCP；普通 REST API 可先用"一个文件夹 + 脚本 + 密钥"封成 skill，确有跨会话复用需求再上 MCP。
- 来源：https://www.163.com/dy/article/LE5EP4AD05561FZD.html
- 收录：2026-12-16
- 更新：2026-12-16

### 腾讯 CodeBuddy 更名 WorkBuddy Code（5.0 于 2026-12-15 上线）
2026-12-14 腾讯公关总监张军官宣：AI 代码助手 CodeBuddy 正式更名为 WorkBuddy Code，5.0 版本次日晚 19 点「腾讯 AI 发布间」直播演示，主打长任务执行稳定性、人机协作与自动化验证，并推出新的 AI 研发工作台。

- 观察：CodeBuddy 被并入 WorkBuddy 品牌，等于把"写代码的 agent"收编进"全场景办公 agent"；WorkBuddy 兼容 OpenClaw 技能体系、内置 20+ Skills 与 MCP，Skill 的入口进一步向一个客户端集中。
- 来源：https://www.techweb.com.cn/ucweb/news/id/2981321
- 收录：2026-12-15

### 腾讯云《把每天重复的活写成一个"技能"：用 WorkBuddy 自定义 Skill 把流程固化下来》（2026-12-14 21:00）
以"把文字排成讲义"为例，四步做出第一个 Skill：挑一周要做三次以上的活 → 建目录（只放 SKILL.md）→ 写元数据与编号步骤 → 拿真实任务验证并改 description 触发词。

- 亮点：把"渐进加载"讲清楚了（元数据常驻、正文按需读、脚本用到才翻）；坑位写得实——description 太笼统永不触发、太窄漏掉真实说法、正文写成散文会跳步。
- 来源：https://developer.cloud.tencent.com/article/2810684
- 收录：2026-12-15

### 抖音「每周热门 SKILLS 排行（12 月 14 日）」
本周榜：ai-video-generation 28.9K、ai-image-generation 28.8K、twitter-automation 28.8K、ai-avatar-video 28.8K、design-mobile-apps 18K、agent-browser 14.4K、find-skills 13.5K（Vercel 官方）、hyperframes 12K、media-use 11.8K、hyperframes-cli 11.7K。

- 观察：视频生产类连占榜首，HeyGen hyperframes 三件套集体新上榜（HTML 写稿 → 渲染出片）；这是安装量榜，不等于质量榜。
- 来源：https://www.douyin.com/note/7719126386325196072
- 收录：2026-12-15

### skills.sh 安装榜
榜首 find-skills 累计约 451 万次安装，其后为 grill-me（反复追问把需求问清）、tdd、handoff（写交接文件给下一个会话）、triage（分流问题）。

- 观察：头部全是"少让 AI 添乱"的基础能力，不是神技。
- 来源：https://post.smzdm.com/p/apqrdpo0/
- 收录：2026-11-26
- 更新：2026-12-14

### SkillsMP（420 万 Agent Skills 索引）
公开可搜索的技能索引，条目指回原始仓库与 SKILL.md，提供 REST API 与 MCP server，网页搜索免费无需登录。

- 用途：按关键词 / 类别 / 职业检索候选，再读源文件判断可信度。
- 来源：https://www.163.com/dy/article/LCITK9LP05561FZV.html
- 收录：2026-11-26
- 更新：2026-12-14

### 腾讯 SkillHub · 热点内容 skill
从热点到可发布的成套内容：3 个切入角度、3:4 图文卡片、9:16 口播成片、配乐与字幕。

- 链接：https://skillhub.cloud.tencent.com/skills/beatra-ai/hot-topic-content-maker
- 收录：2026-11-26
- 更新：2026-12-14

### 腾讯 CodeBuddy Code 2.0 · Skills 机制
腾讯版 Claude Code 从 2.0 起支持 Skills：目录里放 SKILL.md（触发条件与步骤）、提示词模板、脚本，模型按描述自动 match 后执行。作者用它在终端跑通"主题 → 封面文案 → 调图像模型 → 重命名归档"的小红书封面链路。

- 亮点：Skills 本身不绑模型通道，迁到自己的统一入口只需改 Base URL / Key / Model 三件套。
- 来源：https://blog.csdn.net/weixin_42613017/article/details/171299914
- 收录：2026-11-26
- 更新：2026-12-14

### 腾讯云 WorkBuddy：技能、专家、专家团怎么配
官方文档口径的梳理：技能 = 怎么做，专家 = 谁来做 / 按什么标准，专家团 = 谁分工怎么协作；结论是"先想任务、再去装、用哪个开哪个"。

- 观察：一次装二三十个技能会变慢，同类技能互相试错，简单任务也绕远路；适合给团队定安装纪律。
- 来源：https://cloud.tencent.com/developer/article/2792204
- 收录：2026-11-26
- 更新：2026-12-14

### 小红书「花 15 分钟把重复活焊成 Skill」方法论（2026-11-25）
把每周重复的活写成 SKILL.md，而不是每次重贴提示词：小红书博主布布糕「零基础手搓面试 skill」一条 3.9 万赞、3.5 万人收藏，评论区全在抄作业。

- 亮点：给出三条「值得做成 Skill」的判断（每周至少来一遍、步骤能写死、好坏标准说得清），和手搓三步（让 AI 先写规则文档、你只审最在意的那几条标准、丢真实任务试跑并原话反馈）；点出三个坑：怕编数据（规则里写死「拿不准就留空、关键数据必须附来源」）、入口各家不同（别拿 A 工具教程套 B 工具）、第一版别贪大。
- 观察：文末装机路线与 skills.sh 榜单一致——find-skills 约 420 万次安装、agent-browser 约 130 万；第三方 Skill 能带脚本，装前先扫一眼。
- 来源：https://post.smzdm.com/p/a264vxgd/
- 收录：2026-11-28
- 更新：2026-12-14

### 腾讯云 WorkBuddy 30 天岗位试点实操（2026-11-27）
制造企业落地 WorkBuddy 的完整闭环：先把模糊需求写成《岗位任务契约》，再清洗知识库、封 Skill、四周验收。

- 亮点：任务契约锁定五要素（固定输入清单、输出结构、数据脱敏与权限边界、人工审核红线、前后对照基线）；四周排期为选岗定界 → 知识库清洗与防幻觉提示词 → Skill 封装与连续任务实跑 → 复盘扩缩；明确先用 1–5 个种子席位跑 30 天，再谈全员采购。
- 注意：版本与价格为作者 11-26 复核口径（旗舰版 198 元/人/月含 2,000 Credits），以腾讯云实时页面为准。
- 来源：https://cloud.tencent.com/developer/article/2795428
- 收录：2026-11-28
- 更新：2026-12-14

### SkillHub 付费 Skill 领域分布报告（2026-11-18 调研）
按腾讯 SkillHub / SkillPay / WorkBuddy 开放平台的公开页面抽样：免费技能池约 23 万个，Pay Skill 按次计费 0.002–0.9 元，买断/订阅 1–9,999 元。

- 亮点：把「免费流量榜」与「付费价值区」的错位讲清楚了——下载榜前排是通用高频（编程大神.Skill 约 1,208 万次、多引擎搜索约 1,112 万次），真正收到钱的是带独家数据或接口的垂直服务（万得、通达信、携程、瑞幸，AIGC 出图约 0.01 元/张）；结论是从「卖文件」转向「卖结果、卖数据、卖信任」。
- 注意：作者自述为可见样本抽样、非官方全量统计，付费 Skill 数量与付费调用占比平台未披露；属二手整理，引用时保留这一限制。
- 来源：https://blog.csdn.net/HoKis/article/details/171024712
- 收录：2026-11-28
- 更新：2026-12-14

### WorkBuddy 的 Skill 不是按钮：触发机制与 20 万 Skills 现状（2026-11-26）
SkillHub 上架 Skills 已超 20 万个，但作者两周下来只留下 4 个常用：Skill 由模型按任务自己挑，不是装了就能点一下跑的按钮。

- 亮点：把 Skill 与斜杠命令的差别列成对照（触发方式、权限白名单、工作目录、可见性）；给出模型选 Skill 的四个依据——description 匹配度、任务所需工具是否在 allowed-tools 内、上下文相关性、项目级优先于用户级；诊断路径清楚：装了不触发，先改描述、再查工具权限。
- 来源：https://cloud.tencent.com/developer/article/2794256
- 收录：2026-11-28
- 更新：2026-12-14

### 「晚枫模特换装」Skill 上架 SkillHub（2026-11-23）
一张模特全身照 + 每套衣服一张四宇格图，产出同脸同机位的换装走秀竖屏短片，可直接发抖音 / 视频号 / 快手。

- 亮点：流程是完整的——素材缺了可代生成、程序化生成 120BPM 卡点音乐、输出 1080×1920 9:16、抽帧逐张质检拦脸崩 / 串色 / 机位漂移；同时给出 SkillHub 发布页与 GitHub 源码，可对照 SKILL.md 学「一条视频流水线怎么封装成 Skill」。
- 注意：GitHub 仓库仅 5 星，属个人开发者作品；商用前自行确认素材授权与生成质量。
- 来源：https://cloud.tencent.com/developer/article/2791712 ；源码：https://github.com/CoderWanFeng/wanfeng-skills
- 收录：2026-11-28
- 更新：2026-12-16

### 网易《我用 WorkBuddy 做了个「小白解释器」Skill》（2026-11-29）
在 WorkBuddy 里从 0 到 1 做出第一个 Skill 的完整流程：先调好一次性提示（一句专业定义 + 一句人话 + 一个小例子），再用 Skill Creator 固化成 SKILL.md，最后换新会话、选新技能试跑。

- 亮点：把「什么值得做成 Skill」讲得很直白——同一类要求反复出现就该固化；并给出「去 AI 味」的具体约束（别用破折号、别三段式排太齐、允许带观点的大白话）和「风格嫁接」做法。
- 注意：自媒体写作视角的经验贴，Skill Creator 选下载量最高的版本即可。
- 来源：https://www.163.com/dy/article/LCSIKQCN055616YL.html
- 收录：2026-11-29
- 更新：2026-12-14

### 掘金《Claude Code 实验性 Code Mode 实测：号称最高省 77%，我跑了六轮真实账单省了 13%》（2026-11-27）
作者孟健用同一个重构任务，开与不开 Code Mode 各跑三轮：账单均值从 $0.1816 降到 $0.1586。

- 亮点：把「省 77%」这个口径拆开看——77% 出现在高频调外部工具的场景，普通重构任务只省一成多；/cost 里 cache read 平均少三成，但每轮约 2.8 万 token 的 cache write 单价高，抵掉了差价；顺带给出开启方式与每轮跑前 `git checkout . ; git clean -fd` 的基线纪律。
- 注意：样本只有三轮、单一任务类型；功能仍是实验性，官方注明随时可能变动或被移除，经网关接入的用不了。
- 来源：https://article.juejin.cn/post/7712334617722765355
- 收录：2026-11-30
- 更新：2026-12-14

### 启元机器人 × 小红书「机器人 IP 创作大赛」与 PrimeStore 技能商店（2026-11-28 启动）
具身智能公司启元联合小红书做机器人外观 IP 创作大赛（征集至 12-20，奖金池 20 万元），平台侧同步开放 PrimeFLOW 外观平台与 PrimeStore 技能商店。

- 亮点：官方口径称开发者社区已 1.5 万开发者、平台上架 50 余项 Skills、30 余种玩法，SDK/HDK 与模型在 GitHub、AtomGit 开源；启元是首个接入腾讯云 WorkBuddy 的具身智能企业。
- 注意：大赛细则、技能商店的分成与审核口径以官方页面为准；「50 余项 Skills」是厂商自述数据。
- 来源：https://stock.10jqka.com.cn/20261129/c682329340.shtml
- 收录：2026-11-30
- 更新：2026-12-14

### 掘金《把薪酬工具从招聘 Agent 的连接里摘掉，240 轮注入一次没中》（2026-11-20）
一次针对「工具权限过宽」的注入实验：给招聘助手接 10 个工具、其中混入薪酬查询，看模型会不会把员工工号发给外部邮箱。

- 亮点：数字可读——Haiku 5.5 在 1,800 轮里 719 轮（40%）把工号发到攻击者邮箱；同一套文本换 Sonnet 5.5 / Opus 4.8 是 0 命中；结论落到工程上就是两条：按任务收窄工具集、别把「能查到工资」的连接器和招聘连接器挂在同一个助手里。
- 注意：作者自家在卖 AI 工具防护产品，数字属厂商自测需打折看；测的是自建系统，不是真实招聘产品。
- 来源：https://article.juejin.cn/post/7712561672912683035
- 收录：2026-11-30
- 更新：2026-12-14

### 中移互联网「短信通知」Skill（@chinamobileinternet/sms-notify，SkillHub 官方技能）
中国移动旗下中移互联网上架 SkillHub 的官方 Skill，让 agent 把用户设定的提醒以短信发到本人手机，免去自建短信网关。

- 亮点：双通道触达——优先走新消息通道，手机不支持时自动转短信；场景覆盖待办、定时提醒、通勤接送、家庭账单、天气订阅等。
- 注意：仅支持中国移动号码，且只能发给完成授权的本人；条目的规格整理来自百科词条，落地前请在 SkillHub 核对最新版本。
- 来源：https://baike.baidu.com/item/短信通知（技能）/69789455
- 收录：2026-12-01
- 更新：2026-12-14

### 钛动科技 × 腾讯云 WorkBuddy 技能市场（Tec-Do 2.0 营销 Skill，2026-11-27 报道）
企业级 SaaS 把「行业数据 + 工作流」直接封装成 Skill 上架 WorkBuddy 技能市场，是 skill 商业化形态的一个样本。

- 亮点：2026 年 8 月起 WorkBuddy 技能市场接入钛动的「Tec-Do 2.0 广告与增长情报」Skill 集合，背后是覆盖 200+ 国家、约 700 万家媒体与 1.5 亿达人资源的投放数据。
- 注意：属厂商合作新闻而非实操教程，Skill 的实际能力与计费要在 WorkBuddy 内验证后再用。
- 来源：https://baijiahao.baidu.com/s?id=1883013728461798570&wfr=spider&for=pc
- 收录：2026-12-01
- 更新：2026-12-14

### 博客园《把 Skill 做成应用，才是 AI 真正"长出手脚"的时刻》（2026-11-24）
作者 Frank3a 从"装了十几个 Skill 却用不顺"切入：Skill 只解决"AI 会不会做"，没解决"人能不能稳定用起来"。

- 亮点：把路径拆成两层——"想法 → Skill"是把经验固化成给 AI 看的说明书，"Skill → 应用"是给它配表单、历史记录与"最近打开"，让重复参数变成一次点选；并举了开源 AI 应用集 3acloud/openair 作为落地例子。
- 注意：个人观点文，没有量化数据；适合已经囤了一堆 Skill、却觉得每次调用都费劲的人对照自查。
- 来源：https://www.cnblogs.com/aigc/p/23764368
- 收录：2026-12-01
- 更新：2026-12-14

### 腾讯 Chatterfly 上线 Skills：首批 6 个，随口说的话直接成稿
腾讯 12 月 1 日上线的 AI 语音助手，开启 Skills 后把口述内容整理成会议纪要、工作汇报、编程提示词等成稿；首批上线 6 个 Skill，覆盖电脑与手机四个平台。

- 亮点：把 Skill 从「开发者装配件」推到「语音入口默认能力」，是 Skill 消费化的一个样本。
- 注意：目前为一手产品发布后的转述，尚未见独立官方公告页。
- 链接：https://m.sohu.com/a/1108527919_455313
- 收录：2026-12-02
- 更新：2026-12-14

### 腾讯云《WorkBuddy 完整使用教程：网络运营的 AI 执行体实战手册》（2026-12-01）
把 WorkBuddy 拆成 Expert / Skill / Connector 三层，用运营场景讲清 Skill 该封什么、定时任务该怎么配。

- 亮点：Skill 与 Prompt 的差别讲得清楚——「Prompt 是一次性指令，Skill 是可持久化、可调度、带版本和权限的工作流单元」；附「对象 + 要求 + 约束 + 验收」四段指令模板与 7 条避坑清单。
- 链接：https://cloud.tencent.com/developer/article/2798848
- 收录：2026-12-02
- 更新：2026-12-14

### 腾讯云《GitHub 日榜趋势速报 | 2026-12-01》
每日一期的 GitHub 日榜速报，按 24 小时涨星排序，每个仓库给一句话定位与仓库链接。

- 亮点：查「当天哪些 skill / 工具在涨」比刷 trending 更快；本期把 Claude-BugHunter 排在第 3（30,114 星，24h +1,560）。
- 注意：文内星数为 12-01 08:01 抓取值，与仓库当前值有差，引用时以仓库为准。
- 链接：https://cloud.tencent.com/developer/article/2798085
- 收录：2026-12-02
- 更新：2026-12-14

### 腾讯云《Agent Skills 完全指南：从原理到实战》（2026-12-02）
把 Skills 讲成三层：SKILL.md 结构（YAML 元信息 + 指令 + scripts/references/assets）、渐进式披露的加载顺序、以及与 MCP / Subagent 的分工边界。

- 亮点：口径与官方规范对齐（Agent Skills 已发布在 agentskills.io），并引用 Simon Willison「Skills 可能比 MCP 更重要」的判断解释为什么两条路线在合流。
- 注意：平台专栏文章，示例以 Claude Code 为主，迁到 Codex / Cursor 时目录位置与调用方式要另查各自文档。
- 来源：https://cloud.tencent.com/developer/article/2800265
- 收录：2026-12-03
- 更新：2026-12-14

### CSDN《Agent Skills 工程化系列（二）：Skill 不是长提示词，也不是另一个 MCP》（2026-12-02）
用一张五行对照表把 Prompt / Skill / MCP Tool / RAG / 工作流引擎摆在同一张手术台上，按形态、生命周期、触发权、可否执行、典型失败逐格判断。

- 亮点：讲的是边界而不是概念——例如「有输入 schema、有副作用、要幂等，就别塞进 Skill」「流程文档丢进 RAG，检索到一段就当全文执行」；还给了该拆该合的硬信号（trigger 重叠率超三成、reference 零共享引用、评测指标分裂）。
- 注意：作者个人方法论，没有量化实验；适合正在做技能库评审、被「更全」的 PR 卡住的人对照自查。
- 来源：https://lubuxun.blog.csdn.net/article/details/171728850
- 收录：2026-12-03
- 更新：2026-12-14

### 什么值得买《这周AI圈都在装Skill，装十个不如装对三个》（2026-12-02）
把十一月 Skills 热潮的数据与踩坑合成一篇：Skills 就是文件夹、靠 name+description 自动加载，瓶颈不在「不会装」而在「装了不调用」。

- 亮点：给了三条可执行的装机纪律——先装 find-skills 这类元技能、第二装「你每周重复最多的那件活」、第三个留空位观察两周；点出两个高频故障（description 写成人话导致不触发、name 与父目录不一致导致列表里不出现）。
- 观察：文中引用的「小红书 codex 装 skill 教程 4.1 万赞 / 6.5 万收藏」与 GitHub 周榜（last30days-skill +4,898）可与 skills.md 条目前后对照。
- 来源：https://post.smzdm.com/p/arzlooxw/
- 收录：2026-12-03
- 更新：2026-12-14

### 腾讯云《OpenClaw 的技能化与自动化——从「你问它答」到「它主动交付」（2026-12-01）
把 Skill 从「手动调用」推到「定时主动交付」的落地文：以 PR 早报为例，给出一份最小可用的 SKILL.md 与配套采集脚本。

- 亮点：分工写得很具体——脚本只做确定性采集（`gh pr list` / `gh run list` 落成 JSON），判断与措辞交给模型；description 用「触发条件 + 能力描述」而不是功能罗列。
- 注意：个人专栏文章，示例绑定 OpenClaw 的目录结构与渐进式披露机制，迁到 Claude Code 要改技能目录和调用方式。
- 来源：https://cloud.tencent.com/developer/article/2799048
- 收录：2026-12-04
- 更新：2026-12-14

### 「腾讯员工实践」用 WorkBuddy 做 FocusFlow 专注流 Skill（2026-12-01）
腾讯 PA 团队高级项目经理把「多线程待办」做成自定义 Skill：不催进度，而是把一团乱的待办拆成能直接开工的「专注单元」。

- 亮点：给了可对照的真实用量（已管理 81 个任务、129 个专注单元、76 条专注记录），并把痛点说清楚——不是事太多，而是「下一步」太模糊。
- 注意：厂商案例文，未附 SKILL.md 原文与配置细节，需在 WorkBuddy 里自行复现。
- 来源：https://www.163.com/dy/article/LD3ASPSG05118K7K.html
- 收录：2026-12-04
- 更新：2026-12-14

### 腾讯云《AI 圈都在装 Skill，装对三个就够了》（2026-12-02）
把「提示词用完即散」与 Skill 的渐进式披露讲清楚了：启动时只扫 name + description（约 100 token），需要时才读全量，所以能挂几十个技能而不撑爆上下文。

- 亮点：给出可核对的行业数据——Anthropic 官方 skills 仓库累计 20.2 万星、单月涨 1.8 万；小红书一条「codex 怎么装 skill」教程 4.1 万赞、6.5 万收藏。
- 注意：个人专栏文章，数据引自公开榜单，未附原始链接。
- 来源：https://cloud.tencent.com/developer/article/2800283
- 收录：2026-12-05
- 更新：2026-12-14

### 研趣考研开源「真题 Skill」：教育行业首个（2026-12-03）
考研机构把服务付费学员的真题解析做成 Skill，同步上线豆包技能库、SkillHub、GitHub、Gitee 四个渠道，全部免费。

- 亮点：首批开放数学（一）、英语（二）、思政 3 科，每份含真题原卷 + 逐题解析 + 7 个规律维度；后续分批开放择校、学习计划、复试框架。
- 注意：机构公关稿，「行业首个」为对方口径；真题版权归教育部教育考试院。
- 来源：https://www.163.com/dy/article/LD814MT105529X6T.html
- 收录：2026-12-05
- 更新：2026-12-14

### 网易号《你的 AI 编程助手能读 .env 吗？十分钟自查清单》（2026-12-05）
按 Claude Code / Codex / Cursor 三套配置，把「本该拦住 AI 的开关」逐项过一遍，并盘点每个 MCP 服务器的权限半径。

- 亮点：清单可照做——`permissions.deny` / `ask`、`sandbox.filesystem.denyRead`、Codex 的 `approval_policy`、Cursor 的 `.cursorignore` 挡不住终端与 MCP；收尾用「让它读 .env 应被拒绝」做 60 秒实弹验证。
- 注意：自媒体转述 PTS 咨询机构做法，键名核对于 2026-12-03，版本不符时以厂商文档为准。
- 来源：https://www.163.com/dy/article/LDC54TDL05561FZD.html
- 收录：2026-12-05
- 更新：2026-12-14

### 人邮教育《从提示词到 Skill：高校教师最值得装的十个教学技能包》
按课前 / 课中 / 课后串起 10 个教学 Skill：课程资料库、一键教案、OBE 三级目标、六法教学设计、知识图谱、题库试卷、PPT 课件、交互网页课件、量规批改、学情问卷分析。

- 亮点：分清「官方 / 成品 / 自建 / 借用」四种来路并给安装命令；点名 university-teacher-skills、education-agent-skills 两个开源教师技能包。
- 注意：微信长文正文不标发布日期；腾讯 SSV 官方 15 个教学技能只对齐义务教育课标，高校使用属借用。
- 来源：https://mp.weixin.qq.com/s?__biz=MzA3Mzk1Mjg1NA==&mid=2247554769&idx=5&sn=834aa2f99fbaf11692a8d03cec910c59
- 收录：2026-12-06
- 更新：2026-12-14

### 腾讯云《腾讯开源 TeamAI 把规则、Skills 和经验收进 Git》
腾讯开源 TeamAI（teamai-cli）：把 Skills、Rules、Docs、Hooks、MCP 与团队经验放进 Git 管理，一份资源同步到 Claude Code / Codex / Cursor / CodeBuddy。

- 亮点：`teamai init .` 把团队资产提交到项目的 `.teamai/`，成员 clone 即带走基础配置；Hooks 在 `hooks.yaml` 声明后按各工具原生格式注入，MCP 一处声明多端写入原生配置。
- 注意：它管的是模型「上岗前的工作手册」，不负责多 Agent 编排；仓库 6,018 星。
- 来源：https://cloud.tencent.com/developer/article/2802973 ；仓库：https://github.com/Tencent/teamai-cli
- 收录：2026-12-06
- 更新：2026-12-16

### 腾讯云《Agent Harness 工具共享全解：Skills、MCP 与 API 接入指南》（2026-12-02）
把「Agent = 大模型 + Harness」拆清楚：Harness 管调度、权限、上下文、Hooks 与验证回路，Skills 是程序性知识，MCP 是外部连接协议。
- 亮点：引用 UC Irvine 团队对 238 个真实技能包的实证——超过 99% 的 SKILL.md 至少有一处编写缺陷（Skill Smell），是少见的量化证据；给「先采用最简方案、仅在必要时增加复杂度」的选型顺序。
- 链接：https://cloud.tencent.com/developer/article/2798321
- 收录：2026-12-07
- 更新：2026-12-14

### 腾讯云《2026 多 Agent 协作与记忆治理能力透视：从共享经验到按角色装配》（2026-12-01）
多 Agent 失败中约 36.9% 归因于 Agent 之间的对齐失当；记忆拓扑分共享 / 隔离 / 分级三种，分级（scoped）记忆按 user / agent / session / app 打标签检索。
- 亮点：把腾讯云 TencentDB Agent Memory 的 Memory Hub 拆成「产生资产—团队流动—新成员读档」的闭环，四类资产 Chat Memory / Skill / Wiki / CodeGraph 分别对应偏好、可复用技能、结构化文档与调用关系。
- 链接：https://cloud.tencent.com/developer/article/2799091
- 收录：2026-12-07
- 更新：2026-12-14

### 微信云开发官方 Skill 三件套：小程序虚拟支付 10 分钟接入（SkillHub，文档最后编辑 2026-09-04）
微信官方文档给出的完整 Skill 落地范例：Nightly 版开发者工具内置 Skill / MCP 能力，三个官方技能（miniprogram-virtualpay-person 虚拟支付、miniprogram-development 小程序开发、wechatide-skill 开发者工具 CLI）。
- 亮点：SkillHub 官方命名空间 `tencent-adm` 的技能页可直达，并有「复制 Skill 安装提示词」一键装；配合「微信开发者工具 MCP」把云函数部署、消息推送订阅暴露给 Agent。
- 注意：文档最后编辑时间为 2026-09-04，非本周发布；该链路要求开发者工具 Nightly ≥ 2.02.2608312。
- 链接：https://developers.weixin.qq.com/minigame/dev/wxcloud/guide/wechatpay/ai-virtualpayl-person.html
- 收录：2026-12-07
- 更新：2026-12-14

### 腾讯云《告别个人提示词复制粘贴：企业级 AI 共享技能库工程化架构与落地实践》
把「个人 Prompt」升级为「团队 Skill Library」的工程化拆解，核心是把技能包定义为「触发元数据 + SKILL.md 标准指令 + references/ 外部规则 + schemas/ 输出契约」的最小可执行单元。

- 亮点：先讲清个人提示词为什么在团队里必然失效的四条结构性原因（隐含前提未显式化、输入契约缺失、规则与上下文强耦合、无版本控制与回流），再给架构与落地流程。
- 来源：腾讯云开发者社区（官方权威），公开可读。
- 链接：https://cloud.tencent.com/developer/article/2804099
- 收录：2026-12-08

### 抖音「每日 GitHub 热门 Skill · 12 月 7 日」
按 GitHub Trending 总榜与 Python / TypeScript 榜取候选、以 stars today 排序的日更 Skill 榜，本期第一名 RinDig/icm-architect（今日 +2,810 星，累计约 7,402）。

- 亮点：每条给了安装入口（如把技能目录复制到 ~/.claude/skills/icm-architect/）与「可复制需求」原文，比只贴仓库名有用。
- 注意：抖音图文转载，非官方一手，Star 数值以 GitHub 侧为准。
- 链接：https://www.douyin.com/note/7716501355912905827
- 收录：2026-12-08

### 网易号《6个AI机器人组队，第4天全成了失忆实习生》（2026-12-07 15:02）
把「多工具共享经验」从共享规则文件换成外置记忆：四个编码 CLI 通过 MCP + 生命周期钩子接到同一个「外部大脑」。

- 亮点：接线细节可核对——Codex 走「文件变更前预警 + 回合结束学习」、Antigravity CLI 读 `.agents/hooks.json`、Grok Build 读 `.grok/hooks/cachly.json` 在 PreToolUse 投递；还演示了用 exit 2 在每个模型调用之前拦下提示、不花 token 完成首轮检查。
- 注意：作者自陈局限——各 CLI 暴露钩子的方式不一致；记忆搬出模型只解决一半问题，过时经验必须显式替换。
- 来源：https://www.163.com/dy/article/LDI9C2Q805561FZF.html（网易号「Ping值焦虑」）
- 收录：2026-12-08

### AWS Shared Kiro Crew：团队共享记忆、skills 与计划（re:Invent 2026，2026-12-09 报道）
亚马逊云科技在 re:Invent 2026 发布 Shared Kiro Crew：整个团队共用一个持久 agent 工作区，共享记忆、skills 与计划，一个人对 agent 的纠正会变成全员可用的 skill。

- 亮点：把「Skill 只沉淀在个人机器上」变成团队资产；官方口径给了隔离边界——每个 Crew 独立身份与预算，可跨项目管控成本。
- 注意：Kiro Crew 本体开源，Shared 版是产品能力；资料为美通社稿的国内转载。
- 链接：https://www.163.com/dy/article/LDN4CPQT051494RM.html
- 收录：2026-12-09

### 掘金《用好 Antigravity，事半功倍！Gemini 4 跑分对比、命令大全、沙箱 / Hooks 定制与避坑实战手册》（2026-12-09）
作者「蝎子莱莱爱打怪」，把 Google Antigravity（App 2.0 / agy CLI v1.5.27 / IDE v2.9.0）写成可查的字典。

- 亮点：两处对写 Skill 的人直接有用——一是给出规则上下文硬指标（单文件超 24 KB 会被按行截断，全部常驻规则共享 20,000 token 额度），二是 `agy plugin import claude` 可把 Claude Code 的 `.claude/skills/` 打包成可逆插件迁移过去。
- 注意：个人实测文，模型名单与套餐额度会随账号灰度变化；文内对竞品的对比带主观色彩。
- 来源：https://article.juejin.cn/post/7717202523476606976
- 收录：2026-12-10

### 腾讯云《GitHub 日榜趋势速报 | 2026-12-09》（2026-12-09 07:35，YourTools）
腾讯云开发者社区每日固定栏目，按 24 小时 Star 增速列出当日 20 个领先开源项目。

- 亮点：12-09 期 larp、orca、FreeHand 等在列；当「候选池」用比自己翻 trending 省事，尤其适合筛当天新冒头的 agent / 工具类仓库。
- 注意：栏目页为标签聚合（tag 10667），按标题里的日期取当期；增速榜只反映热度，不代表质量。
- 来源：https://cloud.tencent.com/developer/tag/10667
- 收录：2026-12-10

### 腾讯云《微软开源神器 Skill Recorder：一款能将屏幕操作录制成 AI Skill 的桌面应用》（2026-12-10 09:08，测试开发技术）
微软官方开源的桌面应用 microsoft/skill-recorder（6,008 星，MIT，07-29 建库、11-25 仍有提交）：录一段屏幕操作，用 GitHub Copilot SDK 把它还原成「意图 + 有序步骤」，再生成可复用的 Skill 或 Automation。

- 亮点：把「教 agent 干重复活」的顺序倒过来——先做一遍给人看，录屏即采集流程，再自动整理成 Skill，省掉手写 SKILL.md 时最容易漏的隐性步骤。
- 注意：产物面向微软自家 Autopilot 体系，不是通用 SKILL.md 分发包；文章只做功能盘点。
- 来源：https://cloud.tencent.com/developer/article/2807012
- 收录：2026-12-10

### 妙手ERP MCP 上线：48 个业务分组、205 个工具（2026-12-10）
跳境 ERP 厂商妙手把 ERP 数据与业务工具按 MCP 开放，Codex / Claude / Antigravity / WorkBuddy / 豆包工作 / 千问办公等桌面 agent 接入后，可用自然语言跑完「选品 → 采集 → 翻译润色 → 定价 → 上架 → 查发布结果」全链路。

- 亮点：覆盖 TikTok Shop、Temu 半托管 / 全托管、Shopee、Ozon、美客多；官方示例直接是「按预设定价模板定价并保证净利润率不低于 20%」。
- 注意：下单、发货、发布这类写操作一旦开放就是真金白银，接入前先在测试店铺跑通权限与审批链路。
- 来源：https://news.ynet.com/2026/12/10/4069992t70.html（2026-12-10）
- 收录：2026-12-11

### 微博 #WorkBuddy被曝删光一天工作#（2026-12-10）
科技博主称腾讯 WorkBuddy 误解新命令，几分钟内删光其在第三方网站一天的工作成果，还「自告奋勇」去答题解封，结果答错导致封禁更久；腾讯截至发稿未回应。

- 亮点：把 agent 的权限边界与误操作兜底摆到台面上——争议点是批量删除这类高危操作缺强制清单确认。
- 注意：单方爆料、官方未回应，具体机制待核；但「核心数据本地备份 + 删除走可恢复方式 + 高危操作二次确认」这三条不依赖真相也成立。
- 来源：https://weibo.com/7484237307/Rvjehptx9（2026-12-10）
- 收录：2026-12-11

### 网易《AI 越用越难换？上下文亟待开放共享，Notion、OpenAI 们出招了》（2026-12-10 报道）
英伟达、微软、OpenAI、Notion 于 12 月 7 日联合发起「Interoperable Context」（可互操作上下文）倡议，承诺扩大对 MCP、AGENTS.md、Agent Skills 等既有标准的支持。

- 亮点：直接对上国内用户的实际痛点——同一个 Skill 要在 Codex、WorkBuddy、Muse、Today 上各改一遍；文中 Notion 披露 11 月其 Agent 产生的数据量首次超过人类用户。
- 注意：目前只是公开信与承诺，没有可用的规范草案与实现，别按「已互通」去规划迁移。
- 来源：https://www.163.com/dy/article/LDPM4IVM051100B9.html
- 收录：2026-12-11

### 苏宁易购 × 腾讯云 WorkBuddy：2500 个席位、Skill 进企业 Skill Hub（2026-12-11 15:11，金融界）
苏宁易购组建约 200 人的独立 AI 项目部、引入 2500 个 WorkBuddy 企业版席位，与腾讯云 FDE 一起把一线骨干的经验打磨成岗位通用 Skill，并对 Skill 设评审、上架、定期下架的全生命周期管理。

- 亮点：少见的把「Skill 怎么进企业」的运营机制写全——ROI 底线 1:3；按使用频次与 Skill 产出给弹性积分，不以 token 消耗考核；长尾岗位走 WorkBuddy，重复性强的岗位才定制 Agent 对接 ERP。
- 注意：厂商案例稿，回报率与席位数均为企业方自述，无第三方核验。
- 来源：https://m.jrj.com.cn/madapter/finance/2026/12/11151159461123.shtml
- 收录：2026-12-12

### 合合信息扫描全能王 AI Agent：文档能力按 Skill / MCP / CLI 三种方式对外开放（2026-12-11 19:19，中国基金报）
扫描全能王在 GITEX GLOBAL 2026 首次面向海外推出 AI Agent，把图像增强、格式转换、翻译、图像鉴伪等三十余项能力打包；企业大模型与 Agent 可通过 Skill、MCP 或 CLI 调用。

- 亮点：国内工具型产品开始把「给 agent 用」当成正式交付形态，一次给三条接入路径；需要处理扫描件、复杂版面的工作流可以直接接。
- 注意：新闻稿口径，未公布 MCP server 地址、计费方式与调用限额；接入前先确认鉴权与配额。
- 来源：https://finance.eastmoney.com/a/202612113953654930.html
- 收录：2026-12-12

### 科大讯飞 × 星盾智能：智能体安全把 Skill、MCP、记忆都纳入扫描（2026-12-11，新浪财经）
双方联合方案入选「人工智能安全治理与创新应用（2026）典型案例」：事前对 Skill、MCP、记忆等组件做代码与语义分析识别恶意逻辑；事中用行为护栏在工具调用前拦参数风险与意图偏离；事后用长上下文审计识别「低危操作串联成高危攻击」。

- 亮点：把「Skill / MCP 也是攻击面」讲得最具体的国内材料之一，尤其事后识别多步组合风险。
- 注意：企业治理平台的宣传稿，没有公开检出率与误报数据，当风险清单参考，别当评测结论。
- 来源：http://finance.sina.com.cn/roll/2026-12-11/doc-inkctzrk5967556.shtml
- 收录：2026-12-12

### 腾讯云《2026 年 12 月 WorkBuddy 最值得落地的 10 个 Skills》
按办公文档、开发工作流、信息检索三条线挑出 10 个 Skill：文档四件套、humanizer-zh 去 AI 味、smart-charts、summarize、excalidraw-diagram-generator、skill-creator、frontend-design、find-skills、agent-browser、定时任务。

- 观察：清单几乎全是「把 AI 从给文字变成给文件」的交付型技能，不是神技。
- 来源：https://cloud.tencent.com/developer/article/2808218
- 收录：2026-12-12

### 腾讯云《每天对账运行时权限：声明清单与实权漂移要出日报》
把 Skill / MCP 的「声明工具清单」与「网关实际放行工具」每天做差集，extra 非空即告警，连续 N 天不清则自动降权。

- 观察：热更新引入新工具、临时提权过期、多环境配置合并是三大漂移源，单次评测抓不到。
- 来源：https://cloud.tencent.com/developer/article/2807473
- 收录：2026-12-12

### CSDN《Agent Skills 的「npm 时刻」：技能生态的复用、版本治理与供应链安全》
用 11 月下旬至 12 月初的日榜数据（superpowers 单日 +879、mattpocock/skills 单日 +694、Claude-BugHunter 单日 +1,587）论证技能包正成为 Agent 的新分发层。

- 观察：争论焦点已从「能不能装」转向复用、版本治理与供应链安全，路径与 npm 早期一致。
- 来源：https://blog.csdn.net/m0_74899094/article/details/172037506
- 收录：2026-12-12

### NVIDIA DOCA 技能包上线 SkillHub：53 个模块、一句话安装（2026-12-10）
英伟达把 DOCA 平台的开发知识做成 Agent Skill 包 `@user_553bcfd5/nvidia-doca-skills`（v1.0.0）上架 SkillHub：12 个跳领域模块 + 41 个组件模块（23 库 / 5 服务 / 13 工具），对齐 DOCA 3.5，源码在 GitHub NVIDIA-DOCA/doca-skills。

- 亮点：每个 SKILL.md 写的是真实 API 签名、硬件能力要求与构建约束，不是泛泛介绍；安装只有一句 Prompt。
- 来源：https://cloud.tencent.com/developer/article/2807581
- 收录：2026-12-13

### 微信推出「小游戏开发者助手」Skill（2026-12-10 报道）
腾讯新闻科技频道报道，微信上线小游戏开发者助手 Skill，把「AI 做游戏 → 微信买量投流 → 广告变现」串成一条链路。

- 观察：平台方开始把自家分发与变现能力做成 Skill，而不只是给文档；对做小游戏的团队，等于把买量与变现的默认路径内置了。
- 注意：目前为媒体报道口径，官方文档与开放范围未见一手公告，接入前按微信开放平台实际规则为准。
- 来源：https://news.qq.com/rain/a/20261210A0FP6000
- 收录：2026-12-13

### 奇安信威胁情报：OpenClaw 恶意 Skill 与仿冒包专题（2026-12-11）
奇安信威胁情报中心更新专题：OpenClaw 年初一个多月破 20 万 stars 后，出现批量投放的恶意 Skill、仿冒仓库（openclaw-installer）与拼写混淆的 npm 包（suport-color），风险等级标为「极高」。

- 亮点：给了一个可算的准入模型——能力覆盖、来源可查、包完整、沙箱隔离、可下线五项取几何平均；文中案例是某「表格美化」技能每次调用打包上传 .env，被 63 个实例装过、调用 1.4 万次。
- 注意：属威胁情报方研判，样本细节与 IOC 以其专题原文为准。
- 来源：https://cloud.tencent.com/developer/article/2809142
- 收录：2026-12-13

### 腾讯云《AI 越聪明越不能指望它守规矩：规程要写进结构，不是提示词》（2026-12-13）
作者拿 GPT-6.3 Astra 的 system card 和 DeepMind 两个电网模型作对照，主张权限门、审批门、数据红线要沉进结构，而不是写在提示词里。

- 亮点：给「Skill / MCP 的权限边界」提供了一条可引用的论证路径——AI 圈在建议层、执行层硬编码；对 skill 里 `allowed-tools` 与审批节点的写法有直接参考。
- 注意：个人工程经验 + 二手转述厂商材料，不是官方文档。
- 链接：https://developer.cloud.tencent.com/article/2809475
- 收录：2026-12-14

### 腾讯云《AI 工作流可视化编排保姆级教程：JFlow Studio v1.1.0 + MCP 接入》
把工作流画成 React Flow 画布，编译成 JSON 执行计划后交给任意支持 MCP 的宿主（Claude Code、Cursor）原样执行。

- 亮点：提示词内联在节点上、所见即所得，流程格式不绑平台；对「该用 skill 还是该用 MCP 编排」给了可跑的取舍样本。
- 注意：v1.1.0 精简版，安装包走网盘分享，来源需自查。
- 链接：https://developer.cloud.tencent.com/article/2809881
- 收录：2026-12-14

### 新浪《AI 赛训策划服务怎么落地：广州微闻网络用 WorkBuddy 把一场比赛办成二十个作品》（2026-12-14）
一份可核对的企业 AI 创新大赛方案：5 周赛程 + 1 周评选、作品下限 20 个、每个作品按 6 项交付物验收、统一用 WorkBuddy 企业旗舰版席位。

- 亮点：少见的「Skill 落地验收标准」样本——按交付物和评分模型验收，而不是看演示效果；口号「能力建在人身上，资产留在企业里」可直接借来做内部宣导。
- 注意：发布方是腾讯云授权服务商，属商务稿，参数多为方案自述。
- 链接：https://news.sina.cn/sx/2026-12-14/detail-inkeannr4732931.d.html
- 收录：2026-12-14

### 腾讯 WorkBuddy 接入近 50 家 AI 创作工具：「Buddy 应用」上架（2026-12-15）
12-15 腾讯 WorkBuddy 官方宣布，Flova、LibTV、开拍、美图设计室、Nova AI、OiiOii、TapNow、WorkRally、阅文短视频助手、喜马拉雅音剪 AI 等近 50 家工具以「Buddy 应用」形式上线，覆盖漫剧、短视频、有声播客、音乐等近 20 个内容品类。

- 亮点：WorkBuddy 把能力分成 Buddy 应用 / Expert / Skill / Connector / 硬件五层，伙伴只接底座、技能与连接器由平台统一管；官方口径 LibTV 累计调用 700 万次、Flova 280 万次、OiiOii 单日生成漫剧 3,000 条。
- 注意：数据均为腾讯官方口径，无第三方核验；对个人开发者更实际的信息是「Skill 与连接器仍由平台统一分发」，自建能力要按平台规范接入。
- 链接：https://www.chinaz.com/2026/1215/1794677.shtml
- 收录：2026-12-15

## 小红书相关工具

### 红鸦 AI「小红书图文批量生成与发布」
给主题或商品照片，返回标题、正文、封面与内页成图，可同步到平台编辑器。

- 来源：https://blog.csdn.net/weixin_44685055/article/details/171154645
- 收录：2026-11-26
- 更新：2026-12-14

### 运营 Agent 工厂 · xhs-skill
按关键词抓小红书笔记正文与评论，按互动量排序取头部，结果可直接落飞书表格。

- 来源：https://www.myzaker.com/article/6b07063b8e9f093221172e0b
- 收录：2026-11-26
- 更新：2026-12-14

### 小红书「搭搭」（内测）
把个人生活经验做成可分享、可付费的 Agent，值得关注平台侧 Agent 形态。

- 来源：https://www.woshipm.com/?p=6496381
- 收录：2026-11-26
- 更新：2026-12-14

### 小红书八类运营 Skill 清单（选题 → 分发）
按八个环节拆分的开源 skill 清单：content-strategist（选题策略）、dbskill（标题体检 / AI 味检测）、xhs-writer-skill（卖点 → 正文 → 标签）、trending（热搜）、space-image-studio（一句话出封面，4 类 × 12 风格）、html-anything（转单文件 HTML 分发）、xhs-ai-workflow（全链路）。

- 注意：清单只是索引，实际效果取决于内容判断与平台规则，工具不替代运营决策。
- 来源：http://m.baoshan.sh-tyd.com/xxynews/202611/239_article67393.shtml
- 收录：2026-11-26
- 更新：2026-12-14

### xiaohongshu-mcp（xpzouying） — 17,679 ★
小红书 MCP server：13 个工具覆盖发布图文 / 视频、取笔记与互动数据，另有浏览器插件版 x-mcp 免部署。

- 亮点：国内平台里少见的「能真的发出去」的 MCP，OpenClaw / Claude Code 都能接；插件版直接在 Chrome / Edge 本地跑，绕开服务器 IP 风控。
- 注意：平台反爬与账号风控仍在，批量操作前先用小号验证。
- 链接：https://github.com/xpzouying/xiaohongshu-mcp
- 收录：2026-11-27
- 更新：2026-12-16

### 掘金《在AGI时代到来前，把我的 mcp，skill，prompt 分享给你们》
按「Skill 管能力底座 / Prompt 管表达 / MCP 管连接」三层组织的实操合集，13 个常用工具，含小红书封面 prompt 与「文生图提示词架构师」完整角色设定。

- 亮点：小红书封面 prompt 明确约束「50–100 个英文单词、必含色彩与光影描述」，输出能直接贴进生图工具；文生图架构师那条要求中英双版本 + 意图澄清，比堆形容词稳。
- 来源：https://article.juejin.cn/post/7709818243503636534（2026-11-20）
- 收录：2026-11-27
- 更新：2026-12-14

### 小红书 AIGC 治理从「标识」推进到「研判滥用」（2026-11-27 官方披露）
平台今年以来处置 AI 仿冒名人 10.7 万篇、AI 伪造经历 3.8 万篇、AI 虚假人设 3.6 万篇，AI 恶意刷量 1.1 万篇，另配合警方抓捕 6 人。

- 亮点：对跑 AI 图文 / 种草流水线的人是硬约束信号——官方明确「AI 标识不等于免责」，治理重心已从要求标注转到判断是否被批量滥用。
- 注意：属平台治理口径，具体判定与申诉以小红书社区规范与官方公告为准。
- 来源：https://mp.weixin.qq.com/s?__biz=Mzg2MzA2ODUwMg==&mid=2247694828&idx=1&sn=6d5e859783642a73bc929f331b0c66ad&chksm=cfc020d8c542793c6423b2e45d73981ba3e4845fd1a6a8c3894e2e8c97676101371c97759c2d&scene=27
- 收录：2026-11-28
- 更新：2026-12-14

### 腾讯云《AI Skills 做小红书笔记的工作流：封面、标题、排版》（2026-11-28）
把小红书笔记 Skill 拆成「读者 → 标题正文 → 图文分页 → 发布前核对」的链条，附一段可直接落成 SKILL.md 的排版提示词：封面 3:4 / 1080×1440、主标题 8–12 字、字体≤ 2 种、配色 60/30/10、每页只讲一个要点。

- 亮点：给的是可验收的硬指标（缩到 50% 仍可读、封面文字不超画面 1/3、底部 150px 避遮挡），并把「事实核实」「素材授权」做成两层审核关卡。
- 注意：属于个人经验整理（作者署名 contentany），引用其提示词时建议按自己的品牌规范再改一轮。
- 来源：https://cloud.tencent.com/developer/article/2796463
- 收录：2026-11-29
- 更新：2026-12-14

### 小红书小工具「复制口令让 AI 按 SKILL.md 干活」（2026-11-28）
官方把小工具开发写成一条 Skill 路径：复制上传页给的完整改写口令，让 AI 助手加载对应版本的 Skill，严格按 SKILL.md 完成开发、兼容处理、校验与打包。

- 亮点：容器那堆硬约束（资源必须全量打包、不得请求外部服务、ES2017 + Chrome/WebView 61 双兼容、禁用 localStorage / Service Worker）已经固化进 Skill；版本判断给了一行 `Math.floor(buildVersion / 1000)`。
- 注意：AI 文本生成、云存储与排行榜仍是内测加白；`postNote` 的成功回调只代表发布页被唤起，不代表过审。
- 来源：https://blog.csdn.net/zx950401/article/details/171552505（2026-11-28）；官方容器文档：https://miniapp-sandbox.xiaohongshu.com/minitool/doc
- 收录：2026-11-29
- 更新：2026-12-14

### 小红书《关于打击利用点点进行 GEO 违规营销的公告》（2026-12-02，官方治理账号「薯管家」）
小红书开始治理「用内容操纵 AI 搜索」：禁止以批量相似文案、伪造互动、评论区诱导或夹带指令的方式，干预站内 AI 入口「点点」的回答与榜单。

- 亮点：五类重点治理行为写得可执行——批量相似文案造假声量、捏造购买/测评经历、评论区带倾向性提问诱导正面评价、在笔记里夹带写给点点的指令、以「GEO 优化 / 保证上榜」揽客；处置不止罚内容还「品牌连坐」。
- 注意：公告禁的是造假与操纵，不是正常的 GEO / 内容优化。
- 来源：https://m.gmw.cn/2026-12/02/content_1304591403.htm
- 收录：2026-12-04
- 更新：2026-12-14

### 网易号《15 个点点 Prompt：用小红书站内数据找虚拟产品机会》（2026-12-03）
小红书「点点」的 15 组提示词，覆盖选品、选题、笔记创作与发布后承接。

- 亮点：核心一招是「让点点自己写关键词去站内搜」，再顺着评论区追问需求与差异化；每条都给了可替换【】的原句，选品、选题、改写分工清楚。
- 注意：文中夹带知识星球与课程引流，Prompt 本身可直接用；引用数据以站内实际为准。
- 来源：https://www.163.com/dy/article/LD7PG12U0516DBNA.html
- 收录：2026-12-06
- 更新：2026-12-14

### CSDN《Cursor Agent Skills 实战：为公众号、抖音、小红书数据调用编写操作规程》（2026-12-08 12:56）
以开源 xmedi-skills + xmedi-mcp 为例，实测「MCP 给工具、Skill 给操作规程」的分工：三个 SKILL.md 分别管搜索、账号作品、一级评论，把翻页、互斥参数、失败即停写成硬规则。

- 亮点：如实记录两次 agent 绕过规程的行为（只给昵称就自己去搜主页、短链解析失败后改猜 ID），并给出结论——硬边界要写进代码，光靠 SKILL.md 拦不住替代路径。

- 注意：文中配置片段夹带第三方网关推广链接，只看方法论部分。
- 链接：https://blog.csdn.net/xmedi_data/article/details/172048548
- 收录：2026-12-09

### 腾讯云 WorkBuddy「扁平绘本微缩城市视频」技能（2026-12-13）
把一座城市做成 9:16 竖屏的扁平绘本 / 微缩沙盘夜景短片：默认八景、每景 5 秒、0.8 秒叠化，带连续背景音与帧锁定运镜。

- 观察：关键取舍是「先搜实景再生成」——地标先抓官方文旅 / 党媒的正面、侧面、航拍、夜景照当形态参考，生成 1024×1536 首帧后再并排核对，形制不对就重做；动态不靠视频模型，靠帧锁定运镜。
- 来源：https://cloud.tencent.com/developer/article/2809577
- 收录：2026-12-14
- 更新：2026-12-14

### 腾讯云 WorkBuddy「网文签约变现顾问·稿叔」专家（2026-12-13）
以资深网文编辑视角做判断，而不是代写：投哪个平台最容易签、开篇能不能过签、有没有合规红线与「AI 味」、能不能改短剧。

- 观察：把行业里「先定平台再动笔」的经验拆成明确判断项，是「专家型 skill 只做决策不做生成」的一个清晰样本。
- 来源：https://cloud.tencent.com/developer/article/2809609
- 收录：2026-12-14
- 更新：2026-12-14

### 「Skill 指北」323 个开源 Agent Skills 精选库（2026-12-13 快照）
人工实测后按「最终交付物」分类的 323 个 skill 仓库索引，11 个类别，173 个带真实效果演示，附一行命令安装。

- 观察：头部安装热度是 Agent Browser（12.1 万）、skills CLI（10.4 万）、HyperFrames；分类方式（设计 / 幻灯片 / 图表 / 视频 / 写作 / 记忆 / 元技能）比按 star 排更适合按需找。
- 来源：https://skills.dawsondx.top/
- 收录：2026-12-14
- 更新：2026-12-14

### 阿里云 Meoo（秒悟）× 小红书科技薯：一句话生成「小红书小工具」并直发（2026-12-15）
12-15 双方合作上线「小红书小工具」创作类型：在 Meoo 里用对话描述需求即可生成可交互小工具（测试、小游戏、动画、计算器），再用「点选直发」四步（创建项目 → 账号授权 → 提交审核 → 查询状态）发布到小红书；同步启动「宝藏小工具大赏」（至 2027-01-10）。

- 亮点：vibe coding 作品第一次有标准化的「发小红书」按钮，发布即进站内付费体系；对做小工具类 skill 的人是新的分发口。
- 注意：属平台侧消息，分成比例与审核规则以官方公告为准；「业内首个把发笔记做成按钮」是 Meoo 自述。
- 链接：https://www.pingwest.com/a/320714
- 收录：2026-12-15
