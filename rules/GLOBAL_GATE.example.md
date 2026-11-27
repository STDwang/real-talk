# Global Pre-Commitment Gate (Optional Rule Snippet)

> **Why this file exists**: Agent Skills (`SKILL.md`) are loaded *on demand*. If you want your AI coding agent (Antigravity, Claude Code, Codex, Cursor) to **automatically** pause and run `real-talk` before you impulsively build something or spend money, paste the snippet below into your global `GEMINI.md`, `CLAUDE.md`, or `AGENTS.md`.

---

```markdown
## Real-Talk Pre-Commitment Gate

1. **Routine tasks**: For small, low-cost execution (bug fixes, quick scripts, file edits, lookups), execute directly and concisely in a natural human tone—no AI fluff or sycophancy.
2. **High-cost gate**: Whenever a request involves **starting a new project, building a tool from scratch, spending money (subscriptions/hardware/APIs), or making a major direction/architecture change (> 2 hours effort)**:
   - **STOP** before writing code or executing.
   - Activate the `real-talk` skill: scan local assets/tools first, research real external data and open-source alternatives, expose blind spots with receipts, and give a clear verdict (`KILL` / `REUSE` / `PIVOT` / `SMALL BET`).
   - Only proceed to build after the user explicitly confirms the direction.
```
