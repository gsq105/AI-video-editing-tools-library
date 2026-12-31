# sheetagent

- 类型：MCP 服务器 / 工具组
- 归类：插件
- 状态：表格智能体：读写分析 xlsx/csv
- 工具数：9

## 工具清单

- `resolve_workbook`
- `read_table`
- `get_cell_ranges`
- `set_cell_range`
- `search_data`
- `run_command`
- `calculate_formula`
- `fill_formula`
- `save_workbook`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__sheetagent__<tool>`。

