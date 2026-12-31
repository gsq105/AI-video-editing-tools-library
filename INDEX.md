# 索引 INDEX

> 自动生成，请勿手工编辑；改动请改 `scripts/build_library.py` 后重新运行。

共 **57** 个工具目录：MCP 工具组 9，连接器 4，顶层技能 43，内置/环境 2，另有已安装插件 66 个记录在 catalog。

## 剪辑 / 短视频工具链

| 工具 | 类型 | 说明 | 目录 |
| --- | --- | --- | --- |
| **jianying-mcp** | MCP | 剪映 MCP：工程、多轨剪辑、任务与导出 | [mcp-jianying-mcp](tools/mcp-jianying-mcp/README.md) |
| **jianying-sop-local** | MCP | 本地剪辑 SOP 服务：任务编排、素材扫描、字幕、校验、报告 | [mcp-jianying-sop-local](tools/mcp-jianying-sop-local/README.md) |
| **b2b-oral-video-matcher** | 技能 | 面向工厂 / B端企业的口播视频混剪配镜（素材选择）工具。当用户要做"口播配画面""按文案选素材""逐句配镜表""混剪素材怎么选""B端工厂短… | [skill-b2b-oral-video-matcher](tools/skill-b2b-oral-video-matcher/README.md) |
| **jianying-create** | 技能 | 用户说“使用剪映 MCP”或要列出、查找、打开剪映草稿时，先加载本技能。当前任务在云电脑时，直接请用户手动切换到「本地电脑」，暂停搜索和调用剪… | [skill-jianying-create](tools/skill-jianying-create/README.md) |
| **jianying-draft-reader** | 技能 | 只读解密并解读本机剪映专业版（6.0–12.x）已剪辑草稿的工程文件。当用户要“解读/分析剪映草稿”“看工程文件里字幕的字号、位置、颜色、描边… | [skill-jianying-draft-reader](tools/skill-jianying-draft-reader/README.md) |
| **short-video-editing-toolkit** | 技能 | Evidence-first routing, footage audit, edit planning, preview gates, an… | [skill-short-video-editing-toolkit](tools/skill-short-video-editing-toolkit/README.md) |
| **short-video-script** | 技能 | 大壮·短视频脚本专家的工作台 Skill。包含分镜格式铁律、黄金开场 5 模板、5 大 IP 创作指南、性光检验 6 关、预置库 100 条（… | [skill-short-video-script](tools/skill-short-video-script/README.md) |

## MCP 服务器 / 工具组

| 工具 | 说明 | 目录 |
| --- | --- | --- |
| `agent-mail` | 已连接（Agent Mail 智能体邮箱） | [mcp-agent-mail](tools/mcp-agent-mail/README.md) |
| `browser` | 浏览器自动化：WorkBuddy Browser / Chrome·Edge 扩展 | [mcp-browser](tools/mcp-browser/README.md) |
| `genie-baas` | 配合 workbuddy_cloud_service 使用：云数据库 / 存储 / 认证 / 大模型 | [mcp-genie-baas](tools/mcp-genie-baas/README.md) |
| `inspiration-community` | 灵感社区作品发布与管理 | [mcp-inspiration-community](tools/mcp-inspiration-community/README.md) |
| `jianying-mcp` | 剪映 MCP：工程、多轨剪辑、任务与导出 | [mcp-jianying-mcp](tools/mcp-jianying-mcp/README.md) |
| `jianying-sop-local` | 本地剪辑 SOP 服务：任务编排、素材扫描、字幕、校验、报告 | [mcp-jianying-sop-local](tools/mcp-jianying-sop-local/README.md) |
| `sheetagent` | 表格智能体：读写分析 xlsx/csv | [mcp-sheetagent](tools/mcp-sheetagent/README.md) |
| `space-mount` | 资料库空间挂载：搜索 / 读取 / 下载 | [mcp-space-mount](tools/mcp-space-mount/README.md) |
| `weixinpay` | 微信支付：注册、预授权、支付、重试、反馈 | [mcp-weixinpay](tools/mcp-weixinpay/README.md) |

## 连接器

| 工具 | 说明 | 目录 |
| --- | --- | --- |
| `tencent-docs` | auth-required — 腾讯文档个人版：已安装，未授权（需在插件市场重新连接） | [connector-tencent-docs](tools/connector-tencent-docs/README.md) |
| `vectcut` | disabled — VectCut 剪映助手：已安装但未启用/未绑定 | [connector-vectcut](tools/connector-vectcut/README.md) |
| `github` | connected — GitHub 官方连接器：已授权（账号 gsq105）；可读写已有仓库，创建仓库受限 | [connector-github](tools/connector-github/README.md) |

## 技能（Skills）

| 工具 | 说明 | 目录 |
| --- | --- | --- |
| `b2b-oral-video-matcher` | 面向工厂 / B端企业的口播视频混剪配镜（素材选择）工具。当用户要做"口播配画面""按文案选素材""逐句配镜表""混剪素材怎么选""B端工厂短… | [skill-b2b-oral-video-matcher](tools/skill-b2b-oral-video-matcher/README.md) |
| `jianying-create` | 用户说“使用剪映 MCP”或要列出、查找、打开剪映草稿时，先加载本技能。当前任务在云电脑时，直接请用户手动切换到「本地电脑」，暂停搜索和调用剪… | [skill-jianying-create](tools/skill-jianying-create/README.md) |
| `jianying-draft-reader` | 只读解密并解读本机剪映专业版（6.0–12.x）已剪辑草稿的工程文件。当用户要“解读/分析剪映草稿”“看工程文件里字幕的字号、位置、颜色、描边… | [skill-jianying-draft-reader](tools/skill-jianying-draft-reader/README.md) |
| `ardot-design-core` | Foundational workflow and hard rules shared by ALL Ardot canvas design … | [skill-ardot-design-core](tools/skill-ardot-design-core/README.md) |
| `ardot-design-to-code` | Use this skill for Ardot canvas tasks that convert a design into fronte… | [skill-ardot-design-to-code](tools/skill-ardot-design-to-code/README.md) |
| `ardot-poster` | Use this skill for Ardot canvas design tasks whose deliverable is a vis… | [skill-ardot-poster](tools/skill-ardot-poster/README.md) |
| `ardot-slides` | Use this skill for Ardot canvas design tasks whose deliverable is a sli… | [skill-ardot-slides](tools/skill-ardot-slides/README.md) |
| `ardot-ui-design` | Use this skill for Ardot canvas design tasks whose deliverable is a UI … | [skill-ardot-ui-design](tools/skill-ardot-ui-design/README.md) |
| `buddy-image-processing` | Process existing images with text and watermark removal, general enhanc… | [skill-buddy-image-processing](tools/skill-buddy-image-processing/README.md) |
| `buddy-multimodal-generation` | Generate 3D models or apply template-based image-to-video effects. Use … | [skill-buddy-multimodal-generation](tools/skill-buddy-multimodal-generation/README.md) |
| `cloud-service` | 网站或小程序需要后端、服务端或数据库时的托管方案（对标 Supabase）：云数据库、文件存储、用户认证（邮箱、手机短信验证码、微信和 Wor… | [skill-cloud-service](tools/skill-cloud-service/README.md) |
| `design-router` | Dispatcher for WorkBuddy's Design assistant. Use this when a design tas… | [skill-design-router](tools/skill-design-router/README.md) |
| `expert-manager` | 专家包的全生命周期运营：转化(从开源仓库/本地项目创建专家包)、修改已有专家、合规检查、批量更新、质量审查。 触发词：创建专家、转化专家、转成… | [skill-expert-manager](tools/skill-expert-manager/README.md) |
| `geo-map-compliance-guard` | ALWAYS TRIGGER map compliance skill for any map generation, visualizati… | [skill-geo-map-compliance-guard](tools/skill-geo-map-compliance-guard/README.md) |
| `library` | Always first route here (资料库/知识库/网盘/空间) when users create, edit, organi… | [skill-library](tools/skill-library/README.md) |
| `livestream-poster` | 生成直播宣传海报：支持完整风格文件、风格目录静默匹配和用户风格参考图三种工作流，收集人物、Logo、文案与比例后，用 ImageGen 生成底… | [skill-livestream-poster](tools/skill-livestream-poster/README.md) |
| `marketplace-skill-installer` | 在 WorkBuddy 对话中通过一句话搜索并安装 Skill。 触发词：安装 skill、安装技能、install skill、添加技能、装… | [skill-marketplace-skill-installer](tools/skill-marketplace-skill-installer/README.md) |
| `mini-program-development` | 在 WorkBuddy 内创建、修改、预览和托管发布微信小程序。适用于静态小程序，或需要数据库、登录、文件、LLM 等云服务的小程序；发布、上… | [skill-mini-program-development](tools/skill-mini-program-development/README.md) |
| `miora-brand-design` | 品牌视觉设计的决策层。当交付物是品牌资产时使用——Logo、品牌吉祥物 / IP 角色、品牌 VI 全案、IP 物料延展。负责品牌信息采集、需… | [skill-miora-brand-design](tools/skill-miora-brand-design/README.md) |
| `miora-creative-core` | 创意媒体生成的通用底座。当交付物是 AI 生成的图片或视频时使用——覆盖意图识别与场景判定、输入与参数契约、生成前确认与费用边界、生成工具路由… | [skill-miora-creative-core](tools/skill-miora-creative-core/README.md) |
| `miora-image-generation` | 图片生成与编辑的决策层。当交付物是静态图片时使用——覆盖 prompt 构建、比例与尺寸映射、参考图使用、系列一致性锚点链、数量纪律，以及电商… | [skill-miora-image-generation](tools/skill-miora-image-generation/README.md) |
| `miora-video-generation` | 视频生成的决策层。当交付物是会动的内容时使用——覆盖镜头与运动描述、时长与画幅、主体一致性、失败处置与跨轮次。 | [skill-miora-video-generation](tools/skill-miora-video-generation/README.md) |
| `plugin-creator` | 创建和维护 WorkBuddy 插件。插件是可安装、可分享的能力包，由技能（Skill）、连接器（MCP 服务）和命令行工具（CLI）组合而成… | [skill-plugin-creator](tools/skill-plugin-creator/README.md) |
| `recommend-connectors` | When a user task requires an external app, service, API, MCP server, au… | [skill-recommend-connectors](tools/skill-recommend-connectors/README.md) |
| `recommend-experts` | When a task needs professional judgment, deep research, a specialist ro… | [skill-recommend-experts](tools/skill-recommend-experts/README.md) |
| `recommend-plugins` | Discover plugins or connectors when the task needs a capability that ex… | [skill-recommend-plugins](tools/skill-recommend-plugins/README.md) |
| `short-video-editing-toolkit` | Evidence-first routing, footage audit, edit planning, preview gates, an… | [skill-short-video-editing-toolkit](tools/skill-short-video-editing-toolkit/README.md) |
| `short-video-script` | 大壮·短视频脚本专家的工作台 Skill。包含分镜格式铁律、黄金开场 5 模板、5 大 IP 创作指南、性光检验 6 关、预置库 100 条（… | [skill-short-video-script](tools/skill-short-video-script/README.md) |
| `skill-creator` | Guide for creating effective skills. This skill should be used when use… | [skill-skill-creator](tools/skill-skill-creator/README.md) |
| `tencent-docs-routing` | Load this Skill before handling local Office/WPS files such as doc/docx… | [skill-tencent-docs-routing](tools/skill-tencent-docs-routing/README.md) |
| `tencent-docx` | 专业 Word 文档（.docx）创作与美化助手。用于生成研报、论文、公文、合同等垂类专业 Word 文档，或对已有 .docx 进行排版美化… | [skill-tencent-docx](tools/skill-tencent-docx/README.md) |
| `tencent-local-office-edit` | 通过本地 editor_sdk 实时读写本机磁盘上的 Office/WPS 类型文件——文件打开后用户在编辑器中实时可见，编辑所见即所得，保存… | [skill-tencent-local-office-edit](tools/skill-tencent-local-office-edit/README.md) |
| `wb-finance-skill` | 金融/投资/股票/基金/ETF/板块/指数/宏观/外汇/大宗商品/财报/估值/持仓/交易/量化/选股/期权/衍生品/投行建模/技术指标/行情等… | [skill-wb-finance-skill](tools/skill-wb-finance-skill/README.md) |
| `wecom-forwarded-chat-resources` | Fetch the online resources listed in a WeCom forwarded-chat archive. Lo… | [skill-wecom-forwarded-chat-resources](tools/skill-wecom-forwarded-chat-resources/README.md) |
| `wecom-media-upload` | 仅用于通过 A2ASendMessage 给企业微信聊天 Agent 发送本地文件（文件/图片/语音/视频）前上传到企业微信 third_ai… | [skill-wecom-media-upload](tools/skill-wecom-media-upload/README.md) |
| `workbuddy-docx` | 本地 Word 文档创作、读取、编辑与美化助手。支持生成 .docx，读取已有 Word/WPS 文档，原位修改、润色、批注、表格及局部样式编… | [skill-workbuddy-docx](tools/skill-workbuddy-docx/README.md) |
| `workbuddy-finance-skill` | 金融/投资/股票/基金/ETF/板块/指数/宏观/外汇/大宗商品/财报/估值/持仓/交易/量化/选股/期权/衍生品/投行建模/技术指标/行情等… | [skill-workbuddy-finance-skill](tools/skill-workbuddy-finance-skill/README.md) |
| `workbuddy-html` | Always route here first for data-backed HTML (工作台/关联表格/接外部数据源/导入CSV或Exc… | [skill-workbuddy-html](tools/skill-workbuddy-html/README.md) |
| `workbuddy-local-office-edit` | 通过本地 editor_sdk 实时读写本机磁盘上的 Office/WPS 类型文件——文件打开后用户在编辑器中实时可见，编辑所见即所得，保存… | [skill-workbuddy-local-office-edit](tools/skill-workbuddy-local-office-edit/README.md) |
| `workbuddy-office-routing` | Read-only tasks use this skill only when needed. Load first before edit… | [skill-workbuddy-office-routing](tools/skill-workbuddy-office-routing/README.md) |
| `workbuddy-pdf` | 阅读和理解 PDF，支持提取文字、表格及图片，支持将 PDF 解析为 markdown 格式文件，并在需要时核对原页。适用于总结、问答、事实查… | [skill-workbuddy-pdf](tools/skill-workbuddy-pdf/README.md) |
| `workbuddy-sheetagent` | 所有表格任务的统一入口：读取、查询、编辑、分析、清洗、透视、排序、筛选、 格式化、公式、图表、增删行列，以及从零创建新工作簿。 适用于本地 E… | [skill-workbuddy-sheetagent](tools/skill-workbuddy-sheetagent/README.md) |
| `发布为应用` | 将生成内容发布为在线链接，或取消发布已上线的应用；也负责为开发完成的微信小程序创建或复用应用卡以供预览（应用卡注册不等于发布）。适合网站、小游… | [skill-sites-publish](tools/skill-sites-publish/README.md) |

## 运行环境与内置能力

| 工具 | 说明 | 目录 |
| --- | --- | --- |
| `智能体内置工具` | 28 个原生工具 + 25 个延迟工具 | [agent-builtin-tools](tools/agent-builtin-tools/README.md) |
| `命令行运行环境` | Python / Node / Git 等命令行工具可用性 | [cli-runtime](tools/cli-runtime/README.md) |
