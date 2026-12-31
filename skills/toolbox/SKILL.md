---
name: toolbox
description: 查询本机 WorkBuddy 的完整工具面（内置工具、延迟工具、MCP 工具组、技能、插件、连接器、运行环境）。当用户问"我们有哪些工具/技能/插件""能不能做 X""这个能力靠什么工具实现""工具清单/工具箱/能力清单"，或需要确认某工具是否存在、如何调用时使用。也用于刷新清单（重新扫描）。
---

# 工具箱查询（toolbox）

维护「本机可用工具」清单库 `AI剪辑视频工具通用剪辑库`（目录常名 `workbuddy-toolbox`），作答前先读清单，不凭记忆列举。

## 清单位置

1. 环境变量 `TOOLBOX_REPO` 指向的目录；
2. 否则在当前工作区及上级目录查找 `workbuddy-toolbox` 文件夹；
3. 都没有则如实说明尚未拉取（GitHub 仓库 `AI-video-editing-tools-library`）。

## 标准流程

1. 读 `<TOOLBOX_REPO>/catalog/tools.json`（机读，schema 2）；
2. 给人看时读 `INDEX.md`（分类索引，链到 `tools/<slug>/README.md`）；
3. 回答「能不能做 X」：先核对 `agent.mcp_tools`、`skills[].description`、`mcp_servers`、`connectors`，再下结论；**不能只凭工具名猜测能力**；
4. 用户要求刷新：依次运行 `python scripts/scan_tools.py`、`python scripts/build_library.py`，再读新生成的 `catalog/tools.json`。

## 字段速查（schema 2）

| 字段 | 含义 | 怎么调用 |
| --- | --- | --- |
| `agent.native_tools[]` | 直接可用的内置工具 `{name,group,desc}` | 直接调用工具名 |
| `agent.deferred_tools[]` | 延迟工具 | 先 ToolSearch 取 schema，再 DeferExecuteTool |
| `agent.mcp_tools{server:[tool]}` | MCP 服务器提供的工具组 | `mcp__<server>__<tool>`（同样先 ToolSearch） |
| `skills[]` | 顶层技能 `{name,source,description,path}` | `Skill(skill="<name>")` |
| `plugins[]` | 已安装插件 `{name,marketplace,version,scope}` | 能力由其技能/工具提供 |
| `mcp_servers[]` | 本地 MCP 服务器配置 | 由客户端拉起，工具见 `agent.mcp_tools` |
| `connectors[]` | 连接器及授权状态 | 未授权需用户先在插件市场连接 |
| `cli[]` | 可用的命令行工具 | Bash / PowerShell 直接执行 |

## 注意

- 清单是快照，`generated_at` 之后的变更不会自动出现，有疑问先重扫。
- `skills[]` 只含顶层技能；插件内嵌子技能（如文档专家）不单列，需经所属插件进入。
- 回答「有没有某工具」时给出：名称 + 来源 + 调用方式，三者齐全才算答完。
