# weixinpay

- 类型：MCP 服务器 / 工具组
- 归类：插件
- 状态：微信支付：注册、预授权、支付、重试、反馈
- 工具数：7

## 工具清单

- `weixinpay_register`
- `weixinpay_preauthorize_payment`
- `weixinpay_retry_pay`
- `weixinpay_reorder`
- `weixinpay_feedback`
- `weixinpay_api_level`
- `weixinpay_internal_get_open_authorization`

## 调用方式

1. `ToolSearch` 载入工具 schema；
2. `DeferExecuteTool` 调用 `mcp__weixinpay__<tool>`。

