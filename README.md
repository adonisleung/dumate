# dumate

每日自动整理的 AI 工具精选：Agent Skill / 插件、MCP 服务器、生图 Prompt、国内社区玩法。

每天 **06:30** 与 **18:30**（Asia/Shanghai）自动搜集一次，去重后增量追加到对应分类文件；无新增则不产生提交。

最近更新：2026-12-10 18:50（Asia/Shanghai）

## 目录

| 文件 | 内容 | 当前条目 |
| --- | --- | --- |
| [skills.md](skills.md) | Agent Skill 与插件仓库（官方 / 单点能力 / 候选） | 55 |
| [mcp.md](mcp.md) | 官方与垂直领域 MCP server、调试评测工具 | 54 |
| [image-prompts.md](image-prompts.md) | 生图提示词库与可复用模板 | 32 库 + 24 模板 |
| [community.md](community.md) | 小红书、腾讯 SkillHub、国内社区工具 | 52 |

## 条目格式

名称 — Star → 说明 → 亮点 / 注意 → 链接 → 收录日期。同一项目只保留一条，Star 按采集当日更新；已收录条目只刷 Star 并追加「更新」行，不重复插入。

## 数据口径

- GitHub 项目的 Star 与最近提交时间取自 GitHub API，并标注采集日期；
- 国内平台条目为公开文章 / 聚合页的转述，均附原文链接；小红书站内需登录，不做直接抓取。

## 更新日志

- 2026-12-10 18:50：新增 1 条（community 1），刷新 122 条 Star（skills 54 / mcp 49 / image-prompts 18 / community 1）；当日 06:58 轮已用 11 条新增配额（skills 3 / mcp 3 / image-prompts 3 / community 2），按「每类每日 ≤3」规则本轮 skills、mcp、image-prompts 三类不再新增，仅 community 剩 1 个名额，合计 12 条达当日上限，未用「官方大发布」例外——本轮检索未见新的一手官方 skill / MCP 发布。新增为腾讯云《微软开源神器 Skill Recorder》（12-10 09:08，测试开发技术）：对应 microsoft/skill-recorder（6,008 星，MIT，07-29 建库、11-25 仍有提交），录屏后用 GitHub Copilot SDK 还原成「意图 + 有序步骤」并生成可复用的 Skill / Automation，产物面向 Scout / Copilot Cowork / Copilot Studio，不是通用 SKILL.md 分发包。Star 涨幅前列：morluto/rea（+567）、mattpocock/skills（+402）、tt-a1i/archify（+331）、affaan-m/ECC（+326）、DietrichGebert/ponytail（+318）、cloudflare/security-audit-skill（+300）、nextlevelbuilder/ui-ux-pro-max-skill（+277）、ChromeDevTools/chrome-devtools-mcp（+277）。
