# agent-mail

- 类型：MCP 服务器 / 工具组
- 归类：连接器
- 状态：已连接（Agent Mail 智能体邮箱）
- 工具数：11

## 工具清单

- `SendMessage`
- `ListMessages`
- `GetMessage`
- `SearchMessages`
- `ReplyMessage`
- `ForwardMessage`
- `DeleteMessage`
- `PermanentDeleteMessage`
- `ClearTrash`
- `ListAttachments`
- `GetMe`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__agent-mail__<tool>`。

