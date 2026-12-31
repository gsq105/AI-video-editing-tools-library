# 智能体内置工具

- 类型：智能体内置工具面（运行时注入）

## 原生工具（直接调用）

- `Read`（文件）：读取本地文本/图片/notebook 文件内容
- `Write`（文件）：写入/覆盖本地文件
- `Edit`（文件）：对已有文件做精确字符串替换
- `Glob`（文件）：按文件名模式快速查找文件
- `Grep`（文件）：基于 ripgrep 的内容检索
- `ViewImage`（文件）：查看本地图片内容
- `Bash`（执行）：在 Git Bash(POSIX) 中执行命令
- `PowerShell`（执行）：执行 Windows PowerShell 命令（注册表/服务/COM/.NET）
- `WebSearch`（联网）：联网搜索，支持网页/图片/公众号/视频号检索
- `WebFetch`（联网）：抓取并提取指定 URL 内容（含公众号链接）
- `AskUserQuestion`（交互）：向用户提出结构化选择题以澄清需求
- `present_files`（交互）：把产物文件/预览页呈现给用户
- `show_widget`（可视化）：在对话中内联渲染 SVG/HTML 图表、示意图、交互组件
- `widget_guidelines`（可视化）：加载可视化设计规范（配色/尺寸/组件）
- `screenshot_file_preview`（可视化）：对本地 HTML/SVG 文件截图自检
- `Skill`（技能）：加载并执行一个 Skill（技能包）
- `Agent`（编排）：派发子智能体处理独立子任务
- `ToolSearch`（编排）：检索并加载延迟加载工具的 schema
- `DeferExecuteTool`（编排）：调用经 ToolSearch 加载的延迟工具
- `TaskCreate`（任务）：创建任务清单条目
- `TaskGet`（任务）：查看单个任务详情
- `TaskList`（任务）：列出全部任务
- `TaskUpdate`（任务）：更新任务状态/内容
- `TaskOutput`（任务）：读取后台任务输出
- `TaskStop`（任务）：停止后台任务
- `MemoryRecall`（记忆）：检索云端长期记忆
- `MemoryUpdate`（记忆）：写入/修正/删除长期记忆
- `automation_update`（自动化）：创建/更新/删除定时与一次性自动化任务

## 延迟工具（ToolSearch → DeferExecuteTool）

- `AudioTranscribe`（多模态）：长音频转写（中英及方言，支持说话人分离）
- `ImageGen`（多模态）：文生图/图生图（可列出可用图像模型）
- `VideoGen`（多模态）：文生视频/图生视频（可列出可用视频模型）
- `LibraryUpload`（资料库）：上传本地文件到用户资料库
- `LSP`（代码）：代码语言服务（补全/跳转/诊断）
- `connect_cloud_service`（云服务）：获取云服务会话凭据（供 miora_* 工具使用）
- `workbuddy_cloud_service`（云服务）：托管后端：云数据库/文件存储/用户认证/免密钥大模型
- `workbuddy_miniprogram_scaffold`（开发）：展开版本化原生微信小程序模板
- `workbuddy_sites_deploy`（发布）：把本地项目发布为在线链接
- `workbuddy_sites_unpublish`（发布）：下线已发布的在线链接
- `workbuddy_app_set_conversation_title`（交互）：重命名当前任务会话
- `connect_open_platform`（连接器）：获取开放平台短期令牌
- `im_list_conversations`（IM）：列出 IM 会话
- `im_get_messages`（IM）：读取指定 IM 会话消息
- `list_installed_plugins`（插件）：列出已安装连接器及授权状态
- `search_plugins`（插件）：检索插件市场候选（plugin/expert）
- `suggest_plugin_install`（插件）：弹出插件/专家安装推荐卡片
- `uninstall_plugin`（插件）：卸载市场插件或独立连接器
- `reconnect_plugin`（插件）：重新授权/恢复连接器
- `search_and_install_skills`（技能）：搜索并安装技能
- `skill_management`（技能）：列出/停用已安装技能
- `ListMcpResources`（MCP）：列出 MCP 服务器暴露的资源
- `ReadMcpResource`（MCP）：读取指定 MCP 资源
- `agent_mail_download_attachment`（邮件）：下载 Agent Mail 邮件附件
- `agent_mail_upload_attachment`（邮件）：上传本地文件为邮件附件

