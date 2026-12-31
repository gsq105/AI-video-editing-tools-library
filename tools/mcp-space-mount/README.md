# space-mount

- 类型：MCP 服务器 / 工具组
- 归类：内置服务
- 状态：资料库空间挂载：搜索 / 读取 / 下载
- 工具数：3

## 工具清单

- `library_search`
- `library_read`
- `library_download`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__space-mount__<tool>`。

