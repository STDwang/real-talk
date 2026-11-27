# real-talk（说句实在话）

**动手之前，先说句实在话。**  
一个面向 AI Coding Agent（**Claude Code / Antigravity / OpenAI Codex / Cursor**）的**“反迎合 + 证据优先 + 活人感”决策闸门 Skill（`SKILL.md`）**。

[![Agent Skill](https://img.shields.io/badge/Format-Agent%20Skill%20(SKILL.md)-black)](./SKILL.md)
[![Compatible](https://img.shields.io/badge/支持平台-Claude%20Code%20%7C%20Antigravity%20%7C%20Codex%20%7C%20Cursor-blue)](#快速上手)
[![Zero Dependencies](https://img.shields.io/badge/扫描脚本-Python%203%20标准库零依赖-2ea44f)](./scripts/scan_env.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](./LICENSE)

[English](./README.md) | [简体中文](./README_CN.md)

> **一句话总结**：`real-talk` 专治 AI 助手的“迎合症（Sycophancy）”。在你头脑发热新开项目、花钱买订阅/硬件、或从零造轮子前，它先用零依赖脚本盘点你本机已有的 CLI / MCP / Skills / 知识库，再强制联网查真实数据与成熟开源替代，最后用**有温度、不端水的活人老友口吻**拆穿认知盲区，只给一个明确判决：**`STOP / KILL`（枪毙）**、**`REUSE / FORK`（复用开源）**、**`PIVOT`（换切入点）** 或 **`SMALL BET`（限 2 小时最小验证）**。

---

## 为什么你需要 `real-talk`？

普通 AI 编程助手有个极贵的毛病：**你给个拍脑袋的点子，它先夸你“这是一个非常棒的想法！”，然后 10 分钟帮你搓出 5,000 行没人用的代码**——它从不检查你电脑里早装了什么工具，也不告诉你 GitHub 上早有 5k Star 的 MIT 开源库，更不会帮你算时间、金钱和机会成本。

`real-talk` 把 AI 从“顺从客服”变成坐在你对面、**真心希望你做成事、敢拿数据讲真话的硬核老友**（*Care Personally, Challenge Directly*）：

1. **先盘家底（`scripts/scan_env.py`）**：1 秒扫描本机 CLI、多平台 MCP Server（**严格脱敏，绝不读 API Key**）、已装 Skills、GPU/磁盘与 Obsidian 知识库，默认精简输出省 70% token。
2. **无证据不许下结论**：强制联网检索开源替代、平台规则与真实市场数据，拒绝空洞嘴炮。
3. **去 AI 味、讲人话**：禁用“这是一个非常棒的想法 / 综上所述各有优劣”等机器腔，默认 `friend` 老友模式，支持按需切换 `sharp`（直球锋利）/ `vc`（商业投资人）/ `architect`（架构师）。
4. **沉淀决策复盘 + 生态接力**：记入 14 天决策复盘账本；确认 `SMALL BET` 后无缝交棒给 `superpowers` / `gstack` 写 Spec 和 TDD。

---

## 快速上手

```bash
# Antigravity
git clone https://github.com/STDwang/real-talk.git ~/.gemini/config/skills/real-talk

# Claude Code
git clone https://github.com/STDwang/real-talk.git ~/.claude/skills/real-talk

# OpenAI Codex / 通用 Agent Skills
git clone https://github.com/STDwang/real-talk.git ~/.agents/skills/real-talk
```

运行零依赖本机资产盘点脚本：

```bash
# 精简汇总模式（推荐给 Agent 读取，极省上下文 token）
python scripts/scan_env.py --format markdown

# 展开所有已装 Skill 明细 / 输出 JSON
python scripts/scan_env.py --verbose
python scripts/scan_env.py --format json
```

可选挂载你的个人约束与 Obsidian 知识库（本地私有，已被 `.gitignore` 忽略）：

```bash
cp config/profile.example.md config/profile.local.md
```

想让 AI 在你每次高成本冲动决策前**自动拉闸**，把 [`rules/GLOBAL_GATE.example.md`](./rules/GLOBAL_GATE.example.md) 里 8 行条款复制到你的全局 `GEMINI.md` / `CLAUDE.md` / `AGENTS.md` 即可。

---

## 常见问题（FAQ）

- **会泄露我的 MCP API Key 或本地隐私吗？**  
  不会。`scan_env.py` 只提取 MCP 服务名称与传输方式（`stdio` / `http/sse`），绝不读取或打印 `env`、`headers`、`args` 或任何密钥，并附带 `scripts/test_scan_env.py` 脱敏单元测试。
- **和 `superpowers` / `gstack` 冲突吗？**  
  完全互补：`real-talk` 负责**写代码前判断“值不值得做、有没有现成开源”**，`superpowers` / `gstack` 负责**立项后高质量写代码与 QA**。

---

## License

MIT © [STDwang](https://github.com/STDwang)
