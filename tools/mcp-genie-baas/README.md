# genie-baas

- 类型：MCP 服务器 / 工具组
- 归类：云服务
- 状态：配合 workbuddy_cloud_service 使用：云数据库 / 存储 / 认证 / 大模型
- 工具数：13

## 工具清单

- `workbuddy_cloudservice_db_list_tables`
- `workbuddy_cloudservice_db_describe_table`
- `workbuddy_cloudservice_db_exec_sql`
- `workbuddy_cloudservice_db_list_rls`
- `workbuddy_cloudservice_llm_list_models`
- `workbuddy_cloudservice_storage_list_objects`
- `workbuddy_cloudservice_storage_list_owners`
- `workbuddy_cloudservice_user_list_end_users`
- `workbuddy_miniprogram_create_virtual_payment_goods`
- `workbuddy_miniprogram_create_virtual_payment_default_goods`
- `workbuddy_miniprogram_init_virtual_payment_goods`
- `workbuddy_miniprogram_inspect_virtual_payment`
- `workbuddy_miniprogram_query_virtual_payment_goods`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__genie-baas__<tool>`。

