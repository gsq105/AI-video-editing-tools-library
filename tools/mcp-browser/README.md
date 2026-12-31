# browser

- 类型：MCP 服务器 / 工具组
- 归类：内置插件
- 状态：浏览器自动化：WorkBuddy Browser / Chrome·Edge 扩展
- 工具数：38

## 工具清单

- `browsers_list`
- `browser_info`
- `tabs_new`
- `tabs_list`
- `tabs_get`
- `tabs_selected`
- `tabs_focus`
- `tabs_goto`
- `tabs_reload`
- `tabs_back`
- `tabs_forward`
- `tabs_close`
- `tabs_claim`
- `tabs_finalize`
- `tab_goto`
- `tab_screenshot`
- `tab_title`
- `tab_url`
- `tab_back`
- `tab_forward`
- `tab_reload`
- `tab_focus`
- `cua_click`
- `cua_double_click`
- `cua_drag`
- `cua_execute`
- `cua_keypress`
- `cua_move`
- `cua_scroll`
- `cua_type`
- `dom_cua_click`
- `dom_cua_double_click`
- `dom_cua_get_visible_dom`
- `dom_cua_keypress`
- `dom_cua_scroll`
- `dom_cua_set_form_value`
- `dom_cua_type`
- `user_open_tabs`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__browser__<tool>`。

