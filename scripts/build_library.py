#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""根据 catalog/tools.json 生成「库 → 各个工具」的目录结构与索引。

输出:
    INDEX.md                     # 全库索引（按类别）
    tools/<slug>/README.md       # 每个工具一个目录

用法: python scripts/build_library.py
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CATALOG = REPO_ROOT / "catalog" / "tools.json"
TOOLS_DIR = REPO_ROOT / "tools"

SLUG_MANUAL = {
    "发布为应用": "sites-publish",
}

# 剪辑/短视频相关单元（首页高亮）
VIDEO_KEYS = {
    "mcp:jianying-mcp",
    "mcp:jianying-sop-local",
    "skill:jianying-create",
    "skill:jianying-draft-reader",
    "skill:b2b-oral-video-matcher",
    "skill:short-video-editing-toolkit",
    "skill:short-video-script",
}

SERVER_META = {
    "agent-mail": ("连接器", "已连接（Agent Mail 智能体邮箱）"),
    "browser": ("内置插件", "浏览器自动化：WorkBuddy Browser / Chrome·Edge 扩展"),
    "genie-baas": ("云服务", "配合 workbuddy_cloud_service 使用：云数据库 / 存储 / 认证 / 大模型"),
    "inspiration-community": ("内置服务", "灵感社区作品发布与管理"),
    "jianying-mcp": ("本地 MCP 服务器", "剪映 MCP：工程、多轨剪辑、任务与导出"),
    "jianying-sop-local": ("本地 MCP 服务器", "本地剪辑 SOP 服务：任务编排、素材扫描、字幕、校验、报告"),
    "sheetagent": ("插件", "表格智能体：读写分析 xlsx/csv"),
    "space-mount": ("内置服务", "资料库空间挂载：搜索 / 读取 / 下载"),
    "weixinpay": ("插件", "微信支付：注册、预授权、支付、重试、反馈"),
}


def slugify(name: str) -> str:
    if name in SLUG_MANUAL:
        return SLUG_MANUAL[name]
    s = re.sub(r"[^a-zA-Z0-9._-]+", "-", name).strip("-").lower()
    return s or "tool"


def load() -> dict:
    return json.loads(CATALOG.read_text(encoding="utf-8"))


def build_units(cat: dict) -> list[dict]:
    units: list[dict] = []
    servers = {m["name"]: m for m in cat["mcp_servers"]}

    # 1) MCP 工具组 / 服务器
    for srv, tool_list in cat["agent"]["mcp_tools"].items():
        cat_name, status = SERVER_META.get(srv, ("MCP 工具组", "已接入"))
        cfg = servers.get(srv)
        units.append(
            {
                "key": f"mcp:{srv}",
                "kind": "mcp",
                "slug": f"mcp-{slugify(srv)}",
                "title": srv,
                "category": "MCP 服务器 / 工具组",
                "summary": status,
                "tools": tool_list,
                "config": cfg,
            }
        )

    # 2) 连接器（无对应 MCP 工具组的）
    mcp_names = set(cat["agent"]["mcp_tools"])
    for c in cat["connectors"]:
        if c["name"] in mcp_names:
            continue
        units.append(
            {
                "key": f"connector:{c['name']}",
                "kind": "connector",
                "slug": f"connector-{slugify(c['name'])}",
                "title": c["name"],
                "category": "连接器",
                "summary": f"{c['status']} — {c.get('note', '')}",
            }
        )

    # 3) 顶层技能
    for s in cat["skills"]:
        units.append(
            {
                "key": f"skill:{s['name']}",
                "kind": "skill",
                "slug": f"skill-{slugify(s['name'])}",
                "title": s["name"],
                "category": "技能（Skills）",
                "summary": s["description"],
                "skill": s,
            }
        )

    # 4) 内置工具与运行环境
    units.append(
        {
            "key": "env:agent-tools",
            "kind": "env",
            "slug": "agent-builtin-tools",
            "title": "智能体内置工具",
            "category": "运行环境与内置能力",
            "summary": f"{len(cat['agent']['native_tools'])} 个原生工具 + {len(cat['agent']['deferred_tools'])} 个延迟工具",
        }
    )
    units.append(
        {
            "key": "env:cli",
            "kind": "env",
            "slug": "cli-runtime",
            "title": "命令行运行环境",
            "category": "运行环境与内置能力",
            "summary": "Python / Node / Git 等命令行工具可用性",
        }
    )
    return units


def render_unit(u: dict, cat: dict) -> str:
    L: list[str] = [f"# {u['title']}", ""]
    if u["kind"] == "mcp":
        cat_name, status = SERVER_META.get(u["title"], ("MCP 工具组", "已接入"))
        L += ["- 类型：MCP 服务器 / 工具组", f"- 归类：{cat_name}", f"- 状态：{status}", f"- 工具数：{len(u['tools'])}"]
        cfg = u.get("config")
        if cfg:
            if cfg.get("url"):
                L.append(f"- 地址：`{cfg['url']}`")
            else:
                cmd = (cfg.get("command", "") + " " + " ".join(cfg.get("args", []))).strip()
                L.append(f"- 启动命令：`{cmd}`")
                if cfg.get("env_keys"):
                    L.append(f"- 环境变量名：{', '.join(cfg['env_keys'])}")
        L += ["", "## 工具清单", ""]
        L += [f"- `{t}`" for t in u["tools"]]
        L += [
            "",
            "## 调用方式",
            "",
            "1. `ToolSearch` 载入工具 schema；",
            f"2. `DeferExecuteTool` 调用 `mcp__{u['title']}__<tool>`。",
            "",
        ]
    elif u["kind"] == "connector":
        L += ["- 类型：连接器（Connector）", f"- 状态：{u['summary']}"]
        L += [
            "",
            "## 调用方式",
            "",
            "- 连接器连接成功后在会话中直接可用（工具名以 `mcp__<name>__` 开头）；",
            "- 未授权时到 WorkBuddy「设置 → 插件市场 → 已安装」重新连接。",
            "",
        ]
    elif u["kind"] == "skill":
        s = u["skill"]
        src = s["source"]
        src_desc = {
            "user": "用户级（~/.workbuddy/skills，本会话已加载）",
            "project": "项目级（.workbuddy/skills）",
        }.get(src, "插件 " + (src[len("plugin:"):].rsplit("@", 1)[0] if src.startswith("plugin:") else ""))
        L += [
            "- 类型：技能（Skill）",
            f"- 来源：{src_desc}",
        ]
        if s.get("version"):
            L.append(f"- 版本：{s['version']}")
        if s.get("display_name"):
            L.append(f"- 显示名：{s['display_name']}")
        L.append(f"- 本地路径：`{s['path']}`")
        L += ["", "## 用途", "", s["description"] or "（无描述）", ""]
        L += [
            "## 调用方式",
            "",
            "```text",
            f'Skill(skill="{s["name"]}")',
            "```",
            "",
        ]
    elif u["key"] == "env:agent-tools":
        L += ["- 类型：智能体内置工具面（运行时注入）", ""]
        L += ["## 原生工具（直接调用）", ""]
        L += [f"- `{t['name']}`（{t['group']}）：{t['desc']}" for t in cat["agent"]["native_tools"]]
        L += ["", "## 延迟工具（ToolSearch → DeferExecuteTool）", ""]
        L += [f"- `{t['name']}`（{t['group']}）：{t['desc']}" for t in cat["agent"]["deferred_tools"]]
        L.append("")
    elif u["key"] == "env:cli":
        h = cat["host"]
        L += ["- 类型：本机命令行环境", ""]
        L += ["## 版本", "", f"- 系统：{h['os']}（{h['machine']}）", f"- Python：{h['python']}", f"- Node：{h['node'] or '缺失'} / npm：{h['npm'] or '缺失'}", f"- Git：{h['git'] or '缺失'}", ""]
        L += ["## 命令可用性", "", "| 命令 | 可用 | 路径 |", "| --- | --- | --- |"]
        for c in cat["cli"]:
            L.append(f"| `{c['name']}` | {'是' if c['available'] else '否'} | {c['path'] or '-'} |")
        L.append("")
    return "\n".join(L) + "\n"


KIND_LABEL = {"mcp": "MCP", "connector": "连接器", "skill": "技能", "env": "环境"}


def clip(text: str, n: int = 64) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= n else text[: n - 1] + "…"


def render_index(units: list[dict], cat: dict) -> str:
    L = ["# 索引 INDEX", "", "> 自动生成，请勿手工编辑；改动请改 `scripts/build_library.py` 后重新运行。", ""]
    s = cat["summary"]
    L += [
        f"共 **{len(units)}** 个工具目录：MCP 工具组 {s['mcp_tool_groups']}，连接器 {s['connectors']}，顶层技能 {s['skills']}，内置/环境 {2}，另有已安装插件 {s['plugins']} 个记录在 catalog。",
        "",
    ]
    L += ["## 剪辑 / 短视频工具链", "", "| 工具 | 类型 | 说明 | 目录 |", "| --- | --- | --- | --- |"]
    for u in units:
        if u["key"] in VIDEO_KEYS:
            L.append(f"| **{u['title']}** | {KIND_LABEL.get(u['kind'], u['kind'])} | {md(clip(u['summary'], 72))} | [{u['slug']}](tools/{u['slug']}/README.md) |")
    L.append("")
    order = ["MCP 服务器 / 工具组", "连接器", "技能（Skills）", "运行环境与内置能力"]
    for cat_name in order:
        rows = [u for u in units if u["category"] == cat_name]
        if not rows:
            continue
        L += [f"## {cat_name}", "", "| 工具 | 说明 | 目录 |", "| --- | --- | --- |"]
        for u in rows:
            L.append(f"| `{u['title']}` | {md(clip(u['summary'], 72))} | [{u['slug']}](tools/{u['slug']}/README.md) |")
        L.append("")
    return "\n".join(L)


def md(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ")


def main() -> int:
    cat = load()
    units = build_units(cat)
    if TOOLS_DIR.exists():
        shutil.rmtree(TOOLS_DIR)
    TOOLS_DIR.mkdir(parents=True)
    for u in units:
        d = TOOLS_DIR / u["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(render_unit(u, cat), encoding="utf-8")
    (REPO_ROOT / "INDEX.md").write_text(render_index(units, cat), encoding="utf-8")
    print(f"units={len(units)} -> {TOOLS_DIR}")
    return 0


if __name__ == "__main__":
    if not CATALOG.is_file():
        sys.exit("catalog/tools.json 不存在，请先运行 python scripts/scan_tools.py")
    raise SystemExit(main())
