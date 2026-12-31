# inspiration-community

- 类型：MCP 服务器 / 工具组
- 归类：内置服务
- 状态：灵感社区作品发布与管理
- 工具数：14

## 工具清单

- `community_creation_create`
- `community_creation_edit`
- `community_creation_get`
- `community_creation_mine`
- `community_creation_search`
- `community_creation_delete`
- `community_creation_cancel`
- `community_creation_preview`
- `community_creation_relist`
- `community_creation_unpublish`
- `community_creation_translation_list`
- `community_creation_translation_put`
- `community_creation_translation_delete`
- `community_upload_token`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__inspiration-community__<tool>`。

