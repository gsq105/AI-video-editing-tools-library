# jianying-mcp

- 类型：MCP 服务器 / 工具组
- 归类：本地 MCP 服务器
- 状态：剪映 MCP：工程、多轨剪辑、任务与导出
- 工具数：27
- 启动命令：`C:\Users\Administrator\.workbuddy\binaries\node\versions\22.23.4-6\node.exe C:\Users\Administrator\.workbuddy\binaries\node\versions\22.23.4-6\node_modules\npm\bin\npx-cli.js --yes --package=@capcut/jianying-mcp@latest --registry=https://registry.npmjs.org/ jianying-mcp`
- 环境变量名：PATH

## 工具清单

- `create_project`
- `list_projects`
- `open_project`
- `get_jianying_state`
- `get_jianying_installation`
- `get_jianying_login_state`
- `get_agent_sessions`
- `switch_agent_session`
- `create_and_submit_task`
- `open_and_submit_task`
- `resume_open_and_submit_task`
- `submit_task`
- `get_task`
- `cancel_task`
- `export_video`
- `preview_video`
- `preview_export_artifact`
- `find_nodes`
- `show_task_interaction`
- `respond_interaction`
- `get_deeplink`
- `set_assistant`
- `set_editor_window_layout`
- `install_jianying`
- `show_client_update`
- `show_client_install`
- `claim_invite_reward`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__jianying-mcp__<tool>`。

