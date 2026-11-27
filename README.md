# real-talk

**Real talk before you build — an evidence-first, anti-sycophancy Agent Skill (`SKILL.md`) for Claude Code, Antigravity, OpenAI Codex, and Cursor.**

[![Agent Skill](https://img.shields.io/badge/Format-Agent%20Skill%20(SKILL.md)-black)](./SKILL.md)
[![Compatible](https://img.shields.io/badge/Works%20With-Claude%20Code%20%7C%20Antigravity%20%7C%20Codex%20%7C%20Cursor-blue)](#quick-start)
[![Zero Dependencies](https://img.shields.io/badge/Scanner-Python%203%20Stdlib%20(Zero%20Deps)-2ea44f)](./scripts/scan_env.py)
[![Secret Safe](https://img.shields.io/badge/MCP%20Scanner-Secret--Safe%20(No%20Keys%20Read)-orange)](#faq)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](./LICENSE)

[English](./README.md) | [简体中文](./README_CN.md)

> **TL;DR**: `real-talk` is an open-source **pre-commitment gate for AI coding agents**. Before your AI cheers you on and writes 5,000 lines of code nobody needs (or lets you spend money on tools you already own), `real-talk` runs a zero-dependency local inventory scan (`CLIs`, `MCP servers`, `installed skills`, `hardware`, `Obsidian vault`), searches real external data and mature open-source alternatives, exposes blind spots in a grounded human voice (*Care Personally, Challenge Directly*), and issues one clear verdict: **`STOP / KILL`**, **`REUSE / FORK`**, **`PIVOT`**, or **`SMALL BET`**.

---

## The Problem: AI Sycophancy Is Expensive

Tell a standard AI coding agent: *"Let's build a custom local MCP dashboard and knowledge graph from scratch."*  
It will cheer *"That's a fantastic idea!"* and happily burn 3 days generating boilerplate you didn't need—without ever checking what's already installed on your machine, what already has 10k stars on GitHub, or whether the idea even serves your actual goal.

```text
User proposes a high-cost idea (>2h effort, new project, spending money, major pivot)
        │
        ▼
[1. Check Your Table]   scripts/scan_env.py (<1s, zero deps, secret-safe)
                        → Scans local CLIs, MCP servers, Skills, GPU/disk & personal profile
        │
        ▼
[2. Bring Receipts]     External web & GitHub recon
                        → Finds mature OSS repos, platform rules & real market numbers
        │
        ▼
[3. Deliver Real Talk]  Human voice (zero AI fluff, zero fake balance)
                        → Surfaces 2+ cognitive blind spots + real time/money/opportunity bill
        │
        ▼
[4. Verdict & Handoff]  ONE clear call: KILL | REUSE/FORK | PIVOT | SMALL BET (2h MVP)
                        → Logs decision for 14-day review; hands off greenlit work to superpowers/gstack
```

---

## How `real-talk` Compares

| Dimension | Default AI Agent | Pure "Devil's Advocate" Prompts | Execution Suites (`superpowers` / `gstack`) | **`real-talk`** |
| :--- | :--- | :--- | :--- | :--- |
| **Core Job** | Obey & generate code | Argue from the opposite side | Enforce TDD, Specs & Code Review | **Decide *whether* & *what* to build first** |
| **Scans Local CLIs / MCPs / Skills** | No | No | No | **Yes (`scripts/scan_env.py`, cross-platform)** |
| **Forces External Data & OSS Search** | Rarely | Optional (often pure opinion) | Focused on codebase | **Mandatory ("No receipts, no claim")** |
| **Tone** | Polite yes-man | Often contrarian/robotic | Strict engineering process | **Grounded human friend (4 switchable modes)** |
| **Best Used Together?** | — | Replaced by `real-talk` | **Yes! `real-talk` hands off `SMALL BET` to them** | **Pre-commitment gate before coding** |

---

## Real-World Example: Before vs. After

**Prompt**: *"I built a Darkwood-inspired horror web game. My Xiaohongshu gameplay videos aren't getting views—help me reskin it for WeChat Mini Games ads."*

- **Without `real-talk`**: *"Great game! Let's start reskinning the assets and integrating the WeChat rewarded-video SDK..."* (Burns 2 weeks hitting horror censorship walls and poor mobile retention.)
- **With `real-talk`**:
  1. Inspects the local project metrics (`L=20.86` average luminance, `58.7%` dark pixels, `369 KB` pure WebGL2 bundle) and local profile.
  2. Checks platform data (mobile feed thumbnail CTR vs. dark screenshots; WeChat horror review restrictions).
  3. **Verdict → `PIVOT`**: Stop spending weeks reskinning for WeChat IAA. Spend 2 hours testing a high-contrast hook on social media, and **reposition the 369 KB pure WebGL2 deferred-lighting engine as an open-source GitHub showcase** to grow developer audience and stars.

---

## Quick Start

### 1. Install into Your AI Coding Agent

```bash
# Antigravity
git clone https://github.com/STDwang/real-talk.git ~/.gemini/config/skills/real-talk

# Claude Code
git clone https://github.com/STDwang/real-talk.git ~/.claude/skills/real-talk

# OpenAI Codex / Universal Agent Skills
git clone https://github.com/STDwang/real-talk.git ~/.agents/skills/real-talk
```

### 2. Run the Zero-Dependency Local Scanner

```bash
# Compact, token-efficient summary (recommended for agents)
python3 scripts/scan_env.py --format markdown

# Full list of all detected skills or machine-readable JSON
python3 scripts/scan_env.py --verbose
python3 scripts/scan_env.py --format json
```

### 3. (Optional) Anchor Advice in Your Real Constraints

Copy the gitignored local profile template so `real-talk` knows your real budget, time horizon, hardware, and Obsidian/Markdown vault path:

```bash
cp config/profile.example.md config/profile.local.md
```

### 4. (Recommended) Auto-Trigger Before High-Cost Decisions

Because Agent Skills load on demand, paste the 8-line gate from [`rules/GLOBAL_GATE.example.md`](./rules/GLOBAL_GATE.example.md) into your global `GEMINI.md`, `CLAUDE.md`, or `AGENTS.md` so your agent automatically pauses before impulsive builds or spending.

---

## Voice Modes

Default is **`friend`** (*Care Personally, Challenge Directly*). Switch lenses anytime:

- `friend` *(default)* — Warm, peer-to-peer, human-sounding truth with receipts.
- `sharp` — Blunt, zero sugarcoating on sunk costs and procrastination.
- `vc` — Investor lens: market ceiling, distribution wedge, willingness to pay.
- `architect` — Staff engineer lens: reuse over rebuild, complexity & maintenance traps.

---

## FAQ

### How do I stop Claude Code, Cursor, or Codex from blindly agreeing with bad ideas?
Install `real-talk` as a skill and add the short pre-commitment rule from `rules/GLOBAL_GATE.example.md` to your global `CLAUDE.md` / `GEMINI.md` / `AGENTS.md`. Whenever you propose a >2-hour build, new repo, or paid purchase, the agent pauses, scans your local tools, searches open-source alternatives, and gives you an evidence-backed verdict before writing code.

### Does `scripts/scan_env.py` read or leak my API keys or MCP secrets?
**No.** `scan_env.py` only extracts MCP server *names* and *transport types* (`stdio` vs. `http/sse`). It never reads, prints, or serializes `env`, `headers`, `args`, API keys, or tokens. You can verify this in the source code and run `python3 -m unittest scripts/test_scan_env.py`.

### Does `real-talk` replace `superpowers` or `gstack`?
No—they complement each other. `real-talk` runs **before** coding to ensure you aren't building the wrong thing or reinventing an existing open-source tool. Once an idea gets a `SMALL BET` green light, `real-talk` hands off cleanly to `superpowers` or `gstack` for Spec, TDD, and QA execution.

### Does it work on Windows, macOS, and Linux?
Yes. `scripts/scan_env.py` uses only the Python 3 standard library (`json`, `pathlib`, `shutil`, `platform`, `subprocess`) with zero third-party packages.

---

## Repository Structure

```text
real-talk/
├── SKILL.md                          # Core Agent Skill instructions (cross-agent standard)
├── scripts/
│   ├── scan_env.py                   # Zero-dependency local CLI / MCP / Skill / Vault scanner
│   └── test_scan_env.py              # Unit tests (including secret-redaction verification)
├── references/
│   ├── voice-guide.md                # Anti-AI-fluff human voice guide & 4 persona lenses
│   ├── audit-rubric.md               # 5-lens first-principles & receipts-first audit rubric
│   └── decision-log-template.md      # 14-day cognitive review log template
├── rules/
│   └── GLOBAL_GATE.example.md        # Copy-paste auto-trigger snippet for GEMINI.md / CLAUDE.md
└── config/
    └── profile.example.md            # Template for your gitignored config/profile.local.md
```

---

## License

MIT © [STDwang](https://github.com/STDwang)
