#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 GitHub REST API（api.github.com）把当前仓库一次性提交到远端。

用途：当本机 git 无法访问 github.com 时，改用 api.github.com 的 Git Data API 写入。

用法:
    GITHUB_TOKEN=ghp_xxx python scripts/sync_github.py <owner> <repo> [branch] [message]

可选环境变量:
    PROXY / HTTPS_PROXY  走代理
    NO_VERIFY=1          跳过 TLS 校验（仅调试用）
"""
from __future__ import annotations

import base64
import json
import os
import ssl
import subprocess
import sys
import urllib.request

API = "https://api.github.com"


def req(method: str, path: str, token: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    r = urllib.request.Request(API + path, data=data, method=method)
    r.add_header("Authorization", "Bearer " + token)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("Content-Type", "application/json")
    r.add_header("User-Agent", "workbuddy-toolbox-sync")
    ctx = ssl._create_unverified_context() if os.environ.get("NO_VERIFY") == "1" else None
    try:
        with urllib.request.urlopen(r, timeout=120, context=ctx) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        raise SystemExit(f"{method} {path} -> HTTP {e.code}: {detail}")


def repo_files() -> list[tuple[str, bytes]]:
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
    files = []
    for p in out.split(b"\0"):
        if not p:
            continue
        files.append((p.decode("utf-8"), open(p, "rb").read()))
    return files


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    owner, repo = sys.argv[1], sys.argv[2]
    branch = sys.argv[3] if len(sys.argv) > 3 else "main"
    message = sys.argv[4] if len(sys.argv) > 4 else "chore: sync workbuddy toolbox"
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        raise SystemExit("GITHUB_TOKEN 未设置")

    info = req("GET", f"/repos/{owner}/{repo}", token)
    default = info.get("default_branch") or branch
    branch = branch or default
    files = repo_files()
    print(f"files={len(files)} repo={owner}/{repo} branch={branch}")

    # 以 base64 内联内容直接构造 tree（一步完成 blob + tree）
    tree = [
        {"path": p, "mode": "100644", "type": "blob", "content": data.decode("utf-8")}
        for p, data in files
    ]

    parent_sha = None
    try:
        ref = req("GET", f"/repos/{owner}/{repo}/git/ref/heads/{branch}", token)
        parent_sha = ref["object"]["sha"]
    except SystemExit:
        # 空仓库无法直接建 tree：先用 Contents API 建一个初始化提交
        boot = req(
            "PUT",
            f"/repos/{owner}/{repo}/contents/README.md",
            token,
            {"message": "chore: init", "content": base64.b64encode(b"init\n").decode()},
        )
        parent_sha = boot["commit"]["sha"]

    parent_commit = req("GET", f"/repos/{owner}/{repo}/git/commits/{parent_sha}", token)
    tree_payload = {"base_tree": parent_commit["tree"]["sha"], "tree": tree}
    tree_sha = req("POST", f"/repos/{owner}/{repo}/git/trees", token, tree_payload)["sha"]
    commit_body = {"message": message, "tree": tree_sha, "parents": [parent_sha] if parent_sha else []}
    commit_sha = req("POST", f"/repos/{owner}/{repo}/git/commits", token, commit_body)["sha"]

    if parent_sha:
        req("PATCH", f"/repos/{owner}/{repo}/git/refs/heads/{branch}", token, {"sha": commit_sha, "force": True})
    else:
        req("POST", f"/repos/{owner}/{repo}/git/refs", token, {"ref": f"refs/heads/{branch}", "sha": commit_sha})

    print(f"pushed commit={commit_sha} tree={tree_sha} url={info.get('html_url')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
