# AI剪辑视频工具通用剪辑库

> 本机 WorkBuddy 智能体「工具面」的完整清单：**内置工具 + 延迟工具 + MCP 工具组 + 技能（Skills）+ 插件 + 连接器 + 运行环境**。
> 库里每个工具一个目录，可查、可拉取、可交给 AI 调用。

## 库结构

```
├── README.md                # 本文件
├── INDEX.md                 # 总索引（剪辑工具链高亮 + 全部分类）
├── tools/<工具>/README.md   # 各个工具，共 57 个目录（MCP 9 / 连接器 3 / 技能 43 / 环境 2）
├── catalog/tools.json       # 全量机读清单（schema 2，紧凑 JSON）
├── skills/toolbox/SKILL.md  # 「工具箱查询」技能：让 AI 自动查这份库
└── scripts/
    ├── scan_tools.py        # 扫描本机 → catalog/tools.json
    ├── build_library.py     # 由 catalog → INDEX.md + tools/*/
    └── agent_surface.json   # 智能体工具面定义（原生/延迟工具、MCP 工具组、连接器状态）
```

## 库里有什么

| 类别 | 数量 | 说明 |
| --- | --- | --- |
| MCP 服务器 / 工具组 | 9 | jianying-mcp、jianying-sop-local、sheetagent、browser、agent-mail、weixinpay、genie-baas、space-mount、inspiration-community |
| 连接器 | 3 | github（已连接）、tencent-docs（未授权）、vectcut（未启用） |
| 顶层技能 | 43 | 3 个自建技能（剪映创作 / 剪映草稿解读 / 口播配镜）+ 40 个插件技能 |
| 运行环境 | 2 | 智能体内置工具（28 原生 + 25 延迟）、命令行环境（Python 3.13 / Node 22 / Git 2.55） |

剪辑高频工具：`jianying-mcp`、`jianying-sop-local`、`jianying-create`、`jianying-draft-reader`、`b2b-oral-video-matcher`、`short-video-editing-toolkit`、`short-video-script`。

## 使用方式

**人看** — 打开 [`INDEX.md`](INDEX.md)，点进 `tools/<工具>/README.md` 看用途与调用方式。

**程序读** — `catalog/tools.json`（紧凑单行 JSON，字段固定）：

```json
{
  "schema": 2, "generated_at": "...",
  "host": {"os":"","python":"","node":"","git":""},
  "summary": {"native_tools":28,"deferred_tools":25,"mcp_tool_groups":9,"mcp_tools_total":136,"skills":43,"skills_embedded":67,"plugins":66,"mcp_servers":2,"connectors":4},
  "agent": {"native_tools":[{"name":"","group":"","desc":""}],"deferred_tools":[],"mcp_tools":{"<server>":["<tool>"]}},
  "skills": [{"name":"","source":"user|plugin:...","description":"","path":"~/.workbuddy/..."}],
  "plugins": [{"name":"","marketplace":"","version":"","scope":""}],
  "mcp_servers": [{"name":"","type":"","command":"","args":[]}],
  "connectors": [{"name":"","status":"","note":""}],
  "cli": [{"name":"git","available":true,"path":""}]
}
```

**让 AI 自己查** — 把 `skills/toolbox/` 拷到技能目录，之后任何会话问「我们有哪些工具 / 能不能做 X」都会自动读这份库：

```bash
cp -r skills/toolbox ~/.workbuddy/skills/     # 用户级
# 或 mkdir -p .workbuddy/skills && cp -r skills/toolbox .workbuddy/skills/   # 项目级
```

## 刷新库

```bash
python scripts/scan_tools.py      # 只读扫描本机 → catalog/tools.json（同时在本机另存 catalog/TOOLS.md 全量表格，不入库）
python scripts/build_library.py   # 重建 INDEX.md 与 tools/*/
```

支持 `--project` 与 `WORKBUDDY_HOME` 指定路径；只读扫描，不改配置、不上传内容。

## 刷新后同步到 GitHub

```bash
git add -A && git commit -m "chore: 刷新工具库" && git push
```

## 隐私与边界

- 只记录工具名称、描述、版本、路径与命令行可用性，不记录任何密钥值；路径已归一化为 `~/.workbuddy/...`。
- 快照时间见 `generated_at`；技能来源 `user`/`project` 为已加载，`plugin:*`/`builtin:*` 来自磁盘扫描。
- 插件内嵌子技能（67 个，如文档专家）不单独建目录，只在本机 `catalog/TOOLS.md` 中可见；调用需经所属插件。
- 连接器状态由 `scripts/agent_surface.json` 维护，重新授权后需手动更新。
