# jianying-sop-local

- 类型：MCP 服务器 / 工具组
- 归类：本地 MCP 服务器
- 状态：本地剪辑 SOP 服务：任务编排、素材扫描、字幕、校验、报告
- 工具数：14
- 启动命令：`C:\Users\Administrator\.workbuddy\binaries\python\versions\3.13.12\python.exe C:\Users\Administrator\WorkBuddy\2026-12-30-12-58-56\sop-mcp\server.py`
- 环境变量名：PYTHONIOENCODING

## 工具清单

- `sop_env_check`
- `sop_init_task`
- `sop_list_tasks`
- `sop_scan_library`
- `sop_build_request`
- `sop_check_plan`
- `sop_inspect`
- `sop_dump`
- `sop_subtitles`
- `sop_verify`
- `sop_report`
- `sop_status`
- `sop_resume`
- `sop_online_handoff`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__jianying-sop-local__<tool>`。

