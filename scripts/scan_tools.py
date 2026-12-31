#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描本机 WorkBuddy 工具面，生成 catalog/tools.json 与 catalog/TOOLS.md。

用法:
    python scripts/scan_tools.py                # 扫描 ~/.workbuddy
    WORKBUDDY_HOME=D:/x/.workbuddy python scripts/scan_tools.py
    python scripts/scan_tools.py --project C:/path/to/project

只读取文件系统信息，不修改任何 WorkBuddy 配置，也不会上传任何内容。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
CATALOG_DIR = REPO_ROOT / "catalog"
SURFACE_FILE = SCRIPT_DIR / "agent_surface.json"


# --------------------------------------------------------------------------- #
# 基础工具
# --------------------------------------------------------------------------- #
def run(cmd: list[str]) -> str | None:
    try:
        out = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=15,
            encoding="utf-8",
            errors="replace",
            shell=(os.name == "nt"),
        )
        text = (out.stdout or out.stderr or "").strip().splitlines()
        return text[0].strip() if text else None
    except Exception:
        return None


def read_text(path: Path, limit: int = 200_000) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read(limit)
    except Exception:
        return ""


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1].replace('\\"', '"').replace("\\n", " ")
    return value


def parse_front_matter(text: str) -> dict:
    """极简 YAML front matter 解析：只取顶层标量字段 + metadata.display_name。"""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    data: dict[str, str] = {}
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key, raw = m.group(1), m.group(2).strip()
        i += 1
        if raw in ("|", ">", "|-", ">-"):
            buf = []
            while i < len(lines) and (lines[i].startswith("  ") or lines[i].strip() == ""):
                buf.append(lines[i].strip())
                i += 1
            data[key] = " ".join(x for x in buf if x).strip()
            continue
        if raw.startswith('"') and not (raw.endswith('"') and len(raw) > 1):
            buf = [raw[1:]]
            while i < len(lines):
                nxt = lines[i].strip()
                i += 1
                if nxt.endswith('"'):
                    buf.append(nxt[:-1])
                    break
                buf.append(nxt)
            data[key] = " ".join(buf).replace("\\n", " ").strip()
            continue
        data[key] = unquote(raw)
    # metadata.display_name
    m = re.search(r"^\s{2,}display_name:\s*(.+)$", block, re.M)
    if m:
        data["display_name"] = unquote(m.group(1))
    return data


def skill_entry(skill_md: Path) -> dict | None:
    text = read_text(skill_md)
    fm = parse_front_matter(text)
    name = fm.get("name") or skill_md.parent.name
    desc = fm.get("description") or fm.get("description_en") or fm.get("summary") or ""
    if not desc:
        body = text.split("\n---", 1)[-1] if text.startswith("---") else text
        for ln in body.splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#") or ln.startswith("|") or ln.startswith("```"):
                continue
            desc = ln
            break
    desc = re.sub(r"\s+", " ", desc).strip()
    if len(desc) > 420:
        desc = desc[:417] + "..."
    return {
        "name": name,
        "display_name": fm.get("display_name", ""),
        "description": desc,
        "version": fm.get("version", ""),
        "path": str(skill_md),
    }


def version_key(v: str) -> tuple:
    parts = re.findall(r"\d+", v or "")
    return tuple(int(p) for p in parts[:4]) if parts else (0,)


# --------------------------------------------------------------------------- #
# 扫描
# --------------------------------------------------------------------------- #
def scan_skills(home: Path, project: Path | None) -> list[dict]:
    found: dict[str, dict] = {}

    def add(entry: dict, source: str, priority: int, uid: str):
        cur = found.get(uid)
        incoming = dict(entry, source=source, priority=priority)
        if cur is None or priority > cur["priority"]:
            if cur is not None:
                incoming["also_in"] = sorted(set(cur.get("also_in", []) + [cur["source"]]))
            found[uid] = incoming
        else:
            cur.setdefault("also_in", [])
            if source not in cur["also_in"]:
                cur["also_in"].append(source)
                cur["also_in"] = sorted(set(cur["also_in"]))

    # 1) 用户级技能
    user_dir = home / "skills"
    if user_dir.is_dir():
        for md in sorted(user_dir.glob("*/SKILL.md")):
            e = skill_entry(md)
            if e:
                add(e, "user", 30, f"user:{e['name']}")

    # 2) 项目级技能
    if project:
        for md in sorted((project / ".workbuddy" / "skills").glob("*/SKILL.md")):
            e = skill_entry(md)
            if e:
                add(e, "project", 40, f"project:{e['name']}")

    # 3) 插件缓存中的技能（同一插件同一路径只保留最新版本）
    cache = home / "plugins" / "cache"
    if cache.is_dir():
        best: dict[str, tuple[tuple, dict]] = {}
        for md in cache.rglob("SKILL.md"):
            rel = md.relative_to(cache).parts
            if len(rel) < 4:
                continue
            marketplace, plugin, ver = rel[0], rel[1], rel[2]
            e = skill_entry(md)
            if not e:
                continue
            sub = "/".join(rel[3:-1])
            pid = f"{plugin}@{marketplace}"
            uid = f"plugin:{pid}::{sub}"
            if uid not in best or version_key(ver) > best[uid][0]:
                top_level = len(rel) == 4 or marketplace == "experts"
                best[uid] = (
                    version_key(ver),
                    dict(
                        e,
                        source=f"plugin:{pid}@{ver}",
                        embedded=not top_level,
                        plugin=pid,
                    ),
                )
        for uid, (_v, e) in best.items():
            add(e, e["source"], 20, uid)

    # 4) 技能索引缓存（内置技能兜底）
    idx = home / ".skill-list-cache.json"
    if idx.is_file():
        try:
            names = {v["name"] for v in found.values()}
            for r in json.loads(read_text(idx)).get("results", []):
                name = r.get("name")
                if not name or name in names:
                    continue
                names.add(name)
                add(
                    {
                        "name": name,
                        "display_name": "",
                        "description": (r.get("description") or "")[:240],
                        "version": "",
                        "path": r.get("filePath", ""),
                    },
                    f"builtin:{r.get('source', 'unknown')}",
                    10,
                    f"builtin:{name}",
                )
        except Exception:
            pass

    out = []
    for e in found.values():
        e.pop("priority", None)
        out.append(e)
    out.sort(key=lambda x: (0 if x["source"] == "user" else 1 if x["source"] == "project" else 2, x["name"]))
    return out


def scan_plugins(home: Path) -> list[dict]:
    path = home / "plugins" / "installed_plugins.json"
    if not path.is_file():
        return []
    try:
        data = json.loads(read_text(path))
    except Exception:
        return []
    plugins = []
    for pid, entries in (data.get("plugins") or {}).items():
        if not entries:
            continue
        first = entries[0]
        name, _, marketplace = pid.partition("@")
        plugins.append(
            {
                "id": pid,
                "name": name,
                "marketplace": marketplace,
                "version": first.get("version", ""),
                "scope": first.get("scope", ""),
                "installed_at": first.get("installedAt", ""),
                "updated_at": first.get("lastUpdated", ""),
                "install_path": first.get("installPath", ""),
            }
        )
    plugins.sort(key=lambda x: (x["marketplace"], x["name"]))
    return plugins


def scan_mcp_servers(home: Path) -> list[dict]:
    path = home / "mcp.json"
    if not path.is_file():
        return []
    try:
        data = json.loads(read_text(path))
    except Exception:
        return []
    servers = []
    for name, cfg in (data.get("mcpServers") or {}).items():
        env_keys = sorted((cfg.get("env") or {}).keys())
        entry = {
            "name": name,
            "type": cfg.get("type", "stdio"),
            "command": cfg.get("command", ""),
            "args": cfg.get("args", []),
            "url": cfg.get("url", ""),
            "env_keys": env_keys,
            "disabled": bool(cfg.get("disabled", False)),
        }
        servers.append(entry)
    servers.sort(key=lambda x: x["name"])
    return servers


def scan_host() -> dict:
    return {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "python": sys.version.split()[0],
        "node": run(["node", "--version"]) or "",
        "npm": run(["npm", "--version"]) or "",
        "git": run(["git", "--version"]) or "",
    }


CLI_CANDIDATES = ["git", "python", "node", "npm", "npx", "ffmpeg", "curl", "jq", "gh", "uv", "docker"]


def scan_cli() -> list[dict]:
    rows = []
    for c in CLI_CANDIDATES:
        p = shutil.which(c)
        rows.append({"name": c, "available": bool(p), "path": p or ""})
    return rows


# --------------------------------------------------------------------------- #
# 输出
# --------------------------------------------------------------------------- #
def md_escape(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ")


def build_markdown(catalog: dict) -> str:
    s = catalog["summary"]
    a = catalog["agent"]
    L: list[str] = []
    L.append("# 工具清单（TOOLS）")
    L.append("")
    L.append(f"> 自动生成于 {catalog['generated_at']}，请勿手工编辑；改动请修改 `scripts/` 后重新运行 `python scripts/scan_tools.py`。")
    L.append("")
    L.append("## 总览")
    L.append("")
    L.append("| 类别 | 数量 |")
    L.append("| --- | --- |")
    L.append(f"| 智能体原生工具 | {s['native_tools']} |")
    L.append(f"| 延迟加载工具（ToolSearch） | {s['deferred_tools']} |")
    L.append(f"| MCP 工具组（工具总数） | {s['mcp_tool_groups']}（{s['mcp_tools_total']}） |")
    L.append(f"| 技能（顶层 {s['skills']} 个，另有插件内嵌子技能 {s['skills_embedded']} 个） | {s['skills']} + {s['skills_embedded']} |")
    L.append(f"| 已安装插件 | {s['plugins']} |")
    L.append(f"| 本地 MCP 服务器 | {s['mcp_servers']} |")
    L.append(f"| 连接器 | {s['connectors']} |")
    L.append("")
    L.append("## 运行环境")
    L.append("")
    h = catalog["host"]
    L.append(f"- 系统：{h['os']}（{h['machine']}）")
    L.append(f"- Python：{h['python']}；Node：{h['node'] or '未安装'}；npm：{h['npm'] or '未安装'}；Git：{h['git'] or '未安装'}")
    avail = ", ".join(f"`{c['name']}`" for c in catalog["cli"] if c["available"]) or "无"
    missing = ", ".join(f"`{c['name']}`" for c in catalog["cli"] if not c["available"]) or "无"
    L.append(f"- 命令行可用：{avail}")
    L.append(f"- 命令行缺失：{missing}")
    L.append("")
    L.append("## 智能体原生工具（直接调用）")
    L.append("")
    L.append("| 工具 | 分类 | 说明 |")
    L.append("| --- | --- | --- |")
    for t in a["native_tools"]:
        L.append(f"| `{t['name']}` | {t['group']} | {md_escape(t['desc'])} |")
    L.append("")
    L.append("## 延迟加载工具（需先 ToolSearch 再 DeferExecuteTool）")
    L.append("")
    L.append("| 工具 | 分类 | 说明 |")
    L.append("| --- | --- | --- |")
    for t in a["deferred_tools"]:
        L.append(f"| `{t['name']}` | {t['group']} | {md_escape(t['desc'])} |")
    L.append("")
    L.append("## MCP 工具组")
    L.append("")
    for g in a["mcp_tool_groups"]:
        L.append(f"### {g['server']}（{len(g['tools'])}）")
        L.append("")
        L.append("`" + "` `".join(g["tools"]) + "`")
        L.append("")
    L.append("## 技能（Skills）")
    L.append("")
    L.append("| 技能 | 来源 | 说明 |")
    L.append("| --- | --- | --- |")
    for sk in catalog["skills"]:
        src = sk["source"]
        if sk.get("embedded"):
            src = sk["plugin"] + "（内嵌子技能）"
        if sk.get("also_in"):
            src += "；另见 " + ",".join(sk["also_in"])
        L.append(f"| `{sk['name']}` | {md_escape(src)} | {md_escape(sk['description'])} |")
    L.append("")
    L.append("## 已安装插件")
    L.append("")
    L.append("| 插件 | 市场 | 版本 | 作用域 | 更新时间 |")
    L.append("| --- | --- | --- | --- | --- |")
    for p in catalog["plugins"]:
        L.append(f"| `{p['name']}` | {p['marketplace']} | {p['version']} | {p['scope']} | {p['updated_at'][:10]} |")
    L.append("")
    L.append("## 本地 MCP 服务器")
    L.append("")
    L.append("| 名称 | 类型 | 启动命令 / 地址 |")
    L.append("| --- | --- | --- |")
    for m in catalog["mcp_servers"]:
        target = m["url"] or (m["command"] + " " + " ".join(m["args"])).strip()
        L.append(f"| `{m['name']}` | {m['type']} | {md_escape(target)} |")
    L.append("")
    L.append("## 连接器")
    L.append("")
    L.append("| 连接器 | 状态 | 说明 |")
    L.append("| --- | --- | --- |")
    for c in catalog["connectors"]:
        L.append(f"| `{c['name']}` | {c['status']} | {md_escape(c.get('note', ''))} |")
    L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=os.environ.get("WORKBUDDY_PROJECT") or os.getcwd())
    ap.add_argument("--home", default=os.environ.get("WORKBUDDY_HOME") or str(Path.home() / ".workbuddy"))
    args = ap.parse_args()

    home = Path(args.home).expanduser()
    project = Path(args.project).expanduser()

    surface = {}
    if SURFACE_FILE.is_file():
        try:
            surface = json.loads(read_text(SURFACE_FILE))
        except Exception:
            surface = {}

    catalog = {
        "schema": 1,
        "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "workbuddy_home": str(home),
        "host": scan_host(),
        "agent": {
            "native_tools": surface.get("native_tools", []),
            "deferred_tools": surface.get("deferred_tools", []),
            "mcp_tool_groups": surface.get("mcp_tool_groups", []),
        },
        "skills": scan_skills(home, project),
        "plugins": scan_plugins(home),
        "mcp_servers": scan_mcp_servers(home),
        "connectors": surface.get("connectors", []),
        "cli": scan_cli(),
    }
    top = [s for s in catalog["skills"] if not s.get("embedded")]
    embedded = len(catalog["skills"]) - len(top)
    catalog["summary"] = {
        "native_tools": len(catalog["agent"]["native_tools"]),
        "deferred_tools": len(catalog["agent"]["deferred_tools"]),
        "mcp_tool_groups": len(catalog["agent"]["mcp_tool_groups"]),
        "mcp_tools_total": sum(len(g["tools"]) for g in catalog["agent"]["mcp_tool_groups"]),
        "skills": len(top),
        "skills_embedded": embedded,
        "plugins": len(catalog["plugins"]),
        "mcp_servers": len(catalog["mcp_servers"]),
        "connectors": len(catalog["connectors"]),
    }

    # 发布态（tools.json）：紧凑、去本机前缀、顶层技能去重描述，便于存库与传输
    home_str = str(home)
    pub_skills = []
    for s in top:
        desc = s["description"]
        if len(desc) > 160:
            desc = desc[:157] + "..."
        pub_skills.append(
            {
                "name": s["name"],
                "source": s["source"],
                "description": desc,
                "path": s["path"].replace(home_str, "~/.workbuddy").replace("\\", "/"),
            }
        )
    pub = {
        "schema": 2,
        "generated_at": catalog["generated_at"],
        "host": catalog["host"],
        "summary": catalog["summary"],
        "agent": {
            "native_tools": catalog["agent"]["native_tools"],
            "deferred_tools": catalog["agent"]["deferred_tools"],
            "mcp_tools": {g["server"]: g["tools"] for g in catalog["agent"]["mcp_tool_groups"]},
        },
        "skills": pub_skills,
        "plugins": [
            {"name": p["name"], "marketplace": p["marketplace"], "version": p["version"], "scope": p["scope"]}
            for p in catalog["plugins"]
        ],
        "mcp_servers": catalog["mcp_servers"],
        "connectors": catalog["connectors"],
        "cli": [c for c in catalog["cli"] if c["available"]],
    }

    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    (CATALOG_DIR / "tools.json").write_text(
        json.dumps(pub, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    (CATALOG_DIR / "TOOLS.md").write_text(build_markdown(catalog), encoding="utf-8")

    print(json.dumps(catalog["summary"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
