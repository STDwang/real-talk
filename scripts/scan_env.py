#!/usr/bin/env python3
"""
real-talk 跨平台零依赖本机资产盘点脚本 (scan_env.py)

功能：
1. 采集操作系统、CPU、内存与磁盘基础信息（仅使用 Python 3 标准库）。
2. 检测本机已安装的常见开发 / AI / 创作 CLI 工具及路径。
3. 自动发现多平台 AI Agent（Antigravity / Claude Code / Cursor / Codex / WorkBuddy）
   的 MCP Server 配置，并严格脱敏（绝不输出任何 API Key、Token 或环境变量值）。
4. 自动发现全局与当前工作区已安装的 Agent Skills，识别可串联的生态伙伴。
5. 可选读取本地私有配置 `config/profile.local.md` 与外部知识库（如 Obsidian Vault）目录概览。
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

# 常见开发、AI、多媒体与创意 CLI 探测清单
COMMON_CLIS = [
    "git", "gh", "python", "python3", "uv", "uvx", "node", "npm", "pnpm", "bun",
    "docker", "ffmpeg", "rg", "fd", "fzf", "jq", "curl",
    "claude", "codex", "cursor", "agy", "ollama",
    "blender", "godot", "code", "obsidian",
]

# 已知可与 real-talk 接力协作的开源 Skill 生态伙伴
ECOSYSTEM_PARTNERS = {
    "superpowers": "Spec & TDD 开发流水线（适合在 real-talk 判决 SMALL BET 后接棒落地）",
    "gstack": "虚拟研发/高管团队工作流（适合代码评审与 QA 阶段接棒）",
    "obsidian-skills": "Obsidian 知识库读写技能（可直接联动沉淀决策账本）",
    "dream-loop": "后台持续演进/复盘技能",
    "archify": "架构图与代码库可视化技能",
    "redapp-cli": "小红书小工具发布与调试链路",
    "minitool-zip-builder": "小红书离线 H5 小工具打包链路",
}


def get_skill_root() -> Path:
    """获取当前 real-talk skill 根目录。"""
    return Path(__file__).resolve().parent.parent


def get_system_info() -> dict[str, Any]:
    """采集基础硬件与操作系统信息，零第三方依赖。"""
    info: dict[str, Any] = {
        "os": f"{platform.system()} {platform.release()}",
        "arch": platform.machine(),
        "python": platform.python_version(),
        "cpu_cores": os.cpu_count() or 0,
    }

    # 检查当前脚本所在磁盘的剩余空间（GB）
    try:
        usage = shutil.disk_usage(Path.home())
        info["home_disk_free_gb"] = round(usage.free / (1024 ** 3), 1)
    except OSError:
        info["home_disk_free_gb"] = None

    # 检测 GPU（仅当本机装有 nvidia-smi 时，超时 2 秒避免卡顿）
    if shutil.which("nvidia-smi"):
        try:
            out = subprocess.check_output(
                ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                stderr=subprocess.DEVNULL,
                timeout=2,
                text=True,
            ).strip()
            if out:
                info["gpu"] = [line.strip() for line in out.splitlines() if line.strip()]
        except Exception:
            pass

    return info


def scan_clis() -> list[dict[str, str]]:
    """探测 PATH 中可用的常见 CLI 工具。"""
    found: list[dict[str, str]] = []
    seen_paths: set[str] = set()

    for name in COMMON_CLIS:
        resolved = shutil.which(name)
        if not resolved:
            continue
        norm = os.path.normcase(os.path.realpath(resolved))
        if norm in seen_paths:
            continue
        seen_paths.add(norm)
        found.append({"name": name, "path": resolved})

    return found


def extract_mcp_servers(config_path: Path) -> list[dict[str, str]]:
    """
    安全解析 MCP 配置文件，仅提取 server 名称与传输方式（stdio/http/sse）。
    严禁提取 env / headers / args 中的敏感密钥信息。
    """
    if not config_path.is_file() or config_path.stat().st_size == 0:
        return []

    try:
        raw = config_path.read_text(encoding="utf-8", errors="ignore").strip()
        if not raw:
            return []
        data = json.loads(raw)
    except Exception:
        return []

    servers_obj = data.get("mcpServers") or data.get("servers") or {}
    if not isinstance(servers_obj, dict):
        return []

    results: list[dict[str, str]] = []
    for name, cfg in servers_obj.items():
        if not isinstance(cfg, dict):
            continue
        transport = "unknown"
        if "command" in cfg:
            transport = f"stdio ({Path(str(cfg['command'])).name})"
        elif "url" in cfg or "serverUrl" in cfg:
            transport = "http/sse"
        results.append({
            "name": str(name),
            "transport": transport,
            "source": str(config_path),
        })
    return results


def scan_mcps() -> list[dict[str, str]]:
    """扫描主流 AI Agent 工具链的 MCP 配置文件。"""
    home = Path.home()
    candidates = [
        home / ".gemini" / "config" / "mcp_config.json",
        home / ".claude.json",
        home / ".claude" / "settings.json",
        home / ".cursor" / "mcp.json",
        home / ".workbuddy" / "mcp.json",
        home / ".workbuddy" / "config" / "mcp.json",
        Path.cwd() / ".mcp.json",
    ]

    # macOS Claude Desktop 默认路径
    if platform.system() == "Darwin":
        candidates.append(
            home / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
        )
    # Windows Claude Desktop 默认路径
    elif platform.system() == "Windows":
        appdata = os.environ.get("APPDATA")
        if appdata:
            candidates.append(Path(appdata) / "Claude" / "claude_desktop_config.json")

    servers: list[dict[str, str]] = []
    for path in candidates:
        servers.extend(extract_mcp_servers(path))
    return servers


def scan_skills() -> list[dict[str, str]]:
    """扫描全局与当前工作区已安装的 Agent Skills（含子目录 SKILL.md）。"""
    home = Path.home()
    skill_roots = [
        ("global-antigravity", home / ".gemini" / "config" / "skills"),
        ("global-claude", home / ".claude" / "skills"),
        ("global-codex", home / ".codex" / "skills"),
        ("global-agents", home / ".agents" / "skills"),
        ("global-workbuddy", home / ".workbuddy" / "skills"),
        ("workspace", Path.cwd() / ".agents" / "skills"),
        ("workspace-claude", Path.cwd() / ".claude" / "skills"),
    ]

    skills: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()

    for scope, root in skill_roots:
        if not root.is_dir():
            continue
        try:
            for child in sorted(root.iterdir()):
                if not child.is_dir():
                    continue
                skill_md = child / "SKILL.md"
                if not skill_md.is_file():
                    continue
                key = (child.name, scope)
                if key in seen:
                    continue
                seen.add(key)
                skills.append({
                    "name": child.name,
                    "scope": scope,
                    "path": str(child),
                    "partner_note": ECOSYSTEM_PARTNERS.get(child.name, ""),
                })
        except OSError:
            continue

    return skills


def detect_vault_from_profile(profile_path: Path) -> Path | None:
    """尝试从 profile.local.md 中解析本地知识库（如 Obsidian Vault）路径。"""
    if not profile_path.is_file():
        return None
    text = profile_path.read_text(encoding="utf-8", errors="ignore")
    # 匹配形如 `F:\PenPenWiki\PenPenWiki` 或 `/Users/xxx/Vault` 的路径
    patterns = [
        r"(?:Vault|知识库)[^`\n]*`([^`\n]+)`",
        r"(?:Vault\s*/\s*Notes\s*Path)[^:\n]*:\s*`?([^`\n]+?)`?\s*$",
    ]
    for pat in patterns:
        match = re.search(pat, text, flags=re.IGNORECASE | re.MULTILINE)
        if match:
            candidate = Path(match.group(1).strip())
            if candidate.is_dir():
                return candidate
    return None


def scan_vault(vault_path: Path | None) -> dict[str, Any] | None:
    """概览用户配置的本地知识库顶层结构，不读取隐私正文。"""
    if not vault_path or not vault_path.is_dir():
        return None

    top_dirs: list[str] = []
    top_md: list[str] = []
    try:
        for item in sorted(vault_path.iterdir()):
            if item.name.startswith("."):
                continue
            if item.is_dir():
                top_dirs.append(item.name)
            elif item.suffix.lower() == ".md":
                top_md.append(item.name)
    except OSError:
        return None

    return {
        "path": str(vault_path),
        "folders": top_dirs,
        "root_notes": top_md,
    }


def build_report(vault_arg: str | None = None) -> dict[str, Any]:
    """汇总完整本机资产盘点报告。"""
    skill_root = get_skill_root()
    profile_local = skill_root / "config" / "profile.local.md"

    vault_path = Path(vault_arg) if vault_arg else detect_vault_from_profile(profile_local)

    return {
        "system": get_system_info(),
        "profile_local_found": profile_local.is_file(),
        "profile_local_path": str(profile_local) if profile_local.is_file() else None,
        "vault": scan_vault(vault_path),
        "clis": scan_clis(),
        "mcp_servers": scan_mcps(),
        "skills": scan_skills(),
    }


def format_markdown(report: dict[str, Any], verbose: bool = False) -> str:
    """将盘点结果渲染为精简、高信息密度的 Markdown 报告（默认折叠海量 Skills 节省 token）。"""
    lines: list[str] = ["# Local Inventory Snapshot (`real-talk`)", ""]

    sys_info = report["system"]
    lines.append("## 1. System & Hardware")
    lines.append(f"- **OS / Arch**: `{sys_info['os']}` ({sys_info['arch']})")
    lines.append(f"- **CPU / Python**: {sys_info['cpu_cores']} cores | Python `{sys_info['python']}`")
    if sys_info.get("home_disk_free_gb") is not None:
        lines.append(f"- **Home Disk Free**: {sys_info['home_disk_free_gb']} GB")
    if sys_info.get("gpu"):
        lines.append(f"- **GPU**: {', '.join(sys_info['gpu'])}")
    lines.append("")

    lines.append("## 2. Personal Context & Knowledge Base")
    if report["profile_local_found"]:
        lines.append(f"- **Local Profile**: `{report['profile_local_path']}` (loaded)")
    else:
        lines.append("- **Local Profile**: Not configured yet (copy `config/profile.example.md` -> `config/profile.local.md`)")

    vault = report.get("vault")
    if vault:
        lines.append(f"- **Knowledge Vault**: `{vault['path']}`")
        if vault["folders"]:
            lines.append(f"  - Folders: {', '.join(f'`{d}`' for d in vault['folders'])}")
        if vault["root_notes"]:
            lines.append(f"  - Root Notes: {', '.join(f'`{n}`' for n in vault['root_notes'])}")
    lines.append("")

    clis = report["clis"]
    lines.append(f"## 3. Detected CLIs ({len(clis)})")
    if clis:
        lines.append(", ".join(f"`{c['name']}`" for c in clis))
    else:
        lines.append("_None detected in PATH._")
    lines.append("")

    mcps = report["mcp_servers"]
    lines.append(f"## 4. Configured MCP Servers ({len(mcps)})")
    if mcps:
        lines.append("| Server | Transport | Source |")
        lines.append("| :--- | :--- | :--- |")
        for m in mcps:
            lines.append(f"| `{m['name']}` | `{m['transport']}` | `{m['source']}` |")
    else:
        lines.append("_No active MCP servers found in default config paths._")
    lines.append("")

    skills = report["skills"]
    unique_names = sorted({s["name"] for s in skills})
    lines.append(f"## 5. Installed Agent Skills ({len(unique_names)} unique / {len(skills)} entries)")
    if not skills:
        lines.append("_No user-installed skills detected._")
    elif verbose:
        lines.append("| Skill | Scope | Ecosystem Note |")
        lines.append("| :--- | :--- | :--- |")
        for s in skills:
            note = s["partner_note"] or "—"
            lines.append(f"| `{s['name']}` | `{s['scope']}` | {note} |")
    else:
        # 精简模式：按 scope 统计数量 + 高亮可串联生态伙伴，避免海量 Skill 撑爆上下文
        scope_counts: dict[str, int] = {}
        partners: dict[str, str] = {}
        for s in skills:
            scope_counts[s["scope"]] = scope_counts.get(s["scope"], 0) + 1
            if s["partner_note"]:
                partners[s["name"]] = s["partner_note"]
        summary = ", ".join(f"`{k}` ({v})" for k, v in scope_counts.items())
        lines.append(f"- **By Scope**: {summary}")
        if partners:
            lines.append("- **Ecosystem Partners Detected**:")
            for pname, pnote in sorted(partners.items()):
                lines.append(f"  - `{pname}`: {pnote}")
        lines.append("- _Tip: Run with `--verbose` to list all installed skill names._")

    return "\n".join(lines)


def main() -> int:
    """命令行入口。"""
    # 确保 Windows 终端输出 UTF-8 不乱码
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="real-talk 跨平台零依赖本机资产盘点脚本（CLI / MCP / Skills / 知识库）"
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="输出格式：markdown（默认）或 json",
    )
    parser.add_argument(
        "--vault",
        type=str,
        default=None,
        help="可选：手动指定本地知识库（如 Obsidian Vault）路径",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="在 markdown 输出中展开全部已安装 Skills 明细",
    )
    args = parser.parse_args()

    report = build_report(vault_arg=args.vault)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(report, verbose=args.verbose))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
