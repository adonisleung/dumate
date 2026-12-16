# dumate

每日自动整理的 AI 工具精选：Agent Skill / 插件、MCP 服务器、生图 Prompt、国内社区玩法。

每天 **06:30** 与 **18:30**（Asia/Shanghai）自动搜集一次，去重后增量追加到对应分类文件；无新增则不产生提交。

最近更新：2026-12-17 06:38（Asia/Shanghai）

## 目录

| 文件 | 内容 | 当前条目 |
| --- | --- | --- |
| [skills.md](skills.md) | Agent Skill 与插件仓库（官方 / 单点能力 / 候选） | 88 |
| [mcp.md](mcp.md) | MCP 服务器、垂直领域与调试评测工具 | 85 |
| [image-prompts.md](image-prompts.md) | 生图提示词库与可复用模板 | 41 库 + 16 模板 |
| [community.md](community.md) | 小红书、腾讯 SkillHub、国内社区工具 | 83 |

## 条目格式

名称 — Star → 说明 → 亮点 / 注意 → 链接 → 收录日期。同一项目只保留一条，Star 按采集当日更新；已收录条目只刷 Star 并追加「更新」行，不重复插入。

## 数据口径

- GitHub 项目的 Star 与最近提交时间取自 GitHub API，并标注采集日期；
- 国内平台条目为公开文章 / 聚合页的转述，均附原文链接；小红书站内需登录，不做直接抓取。

## 更新日志

- 2026-12-17 06:38：新增 12 条（skills 3 / mcp 3 / image-prompts 2 / community 3），刷新 skills 49 条、mcp 33 条、image-prompts 18 条 Star（走 ungh.cc 镜像批量取数，204 个仓库取到 203 个；trailofbits/skills 未取到，保留旧值并标注「Star 未更新（2026-12-17）」）；本轮未使用「官方大发布」例外，合计 12 条为当日上限。skills 三条：KnowifyLab/Understand-Anything（96,676 星，把代码库 / 知识库 / 文档转成可点、可搜、可追问的交互式知识图谱，兼容 Claude Code、Codex、Cursor、Copilot、Gemini CLI）、VoltAgent/claude-code-skills（38,155 星，VoltAgent 手工挑选的 1,497+ 技能索引，自述非 AI 堆量）、alirezarezvani/claude-skills（31,357 星，410+ skills / 120+ subagent / 自定义命令的整套合集）。mcp 三条：modelcontextprotocol/access（53 星，官方访问管理 IaC，TOML 描述身份角色 + TypeScript 描述规则 + Pulumi 落地）、modelcontextprotocol/go-sdk（5,482 星，官方 Go SDK）、ffroliva/gflow-cli（2,338 星，Google Flow 的 MCP server + CLI，Veo 3.1 / Omni / Nano Banana，MIT、PyPI）。image-prompts 两条：wquguru/shisei（636 星，CC0 人体姿势参考库 280 姿势 × 5 机位，四语命名）、模板 16（同一人物「影棚 → 咖啡馆」两步换景，Nano Banana 3，两轮 prompt 原文来自 SeeAPI cases / @KhanWasdn）。community 三条均为 12-16 腾讯云官方文章：AI 办公智能体按生态选型、跨软件执行链路（连接器 / 桌面操作 / RPA 三路线）、长任务按探索-执行-验收分段换模型档位。另：code-yeongyu/oh-my-openagent（71,544 星）形态是 TUI 型 agent 编排应用而非 skill 本体，本轮未按 skills 收录。
