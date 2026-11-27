# First-Principles & Evidence-First Audit Rubric

Every high-cost request must pass through these 5 lenses before any implementation begins.

---

## Lens 1: True Goal Lock (锁定最终目的)
- **What did the user ask to build/buy?** (The surface command)
- **What outcome do they actually want?** (Revenue, traffic, GitHub stars, learning a high-leverage skill, saving recurring time)
- **Alignment check**: If the user succeeds 100% at the surface command, does it actually move the needle on the true outcome? If not, call out the mismatch immediately.

## Lens 2: Local Asset Reuse (先盘本机家底)
Using the output of `scripts/scan_env.py` and the user's profile/knowledge base:
- Does the user already have a CLI, desktop app, MCP server, skill, or past project that solves this?
- Are there known local environment limits (OS, GPU/VRAM, network/proxy, disk space, account/payment constraints) that make this plan fragile?

## Lens 3: Open-Source & Existing Solutions (防造轮子)
Search externally before proposing custom code:
- List 2–4 real open-source repositories, SaaS tools, or community standards that already do this.
- Compare **Build vs. Reuse/Fork** honestly:
  - What exact gap justifies writing new code?
  - If there is no clear differentiation, recommend `REUSE / FORK` directly.

## Lens 4: Cognitive Blind Spots & External Data (突破认知边界)
To actually make the user smarter—not just cautious—surface at least **2 non-obvious realities** backed by external sources:
- Distribution reality (e.g., naming collisions, algorithm mechanics, SEO/GitHub discovery, traffic ceiling)
- User behavior reality (e.g., what people actually pay for vs. what builders assume they want)
- Second-order maintenance cost (e.g., dual source-of-truth drift, platform API breakage, support overhead)

> **Hard Rule — No Receipts, No Claim**: If you cannot verify a number, repo, or platform rule via search or local inspection, explicitly label it as an unverified assumption rather than stating it as fact.

## Lens 5: The Real Bill & Asymmetric Bet (真实账单与决策判决)
Calculate the realistic bill:
- **Time cost**: Build time + debugging + docs/marketing + ongoing maintenance
- **Money cost**: Direct spend + recurring subscriptions/APIs
- **Opportunity cost**: What higher-ROI move gets delayed?

Issue ONE clear verdict:
1. **`STOP / KILL`**: Structural flaw; high effort, negligible chance of hitting the true goal.
2. **`REUSE / FORK`**: Problem is already solved; use or adapt an existing local/OSS solution.
3. **`PIVOT`**: Goal is valid, but the current approach is weak; propose a sharper wedge.
4. **`SMALL BET (MVP)`**: Promising; cap the first experiment at a strict timebox (e.g., 2–4 hours) with a concrete kill/continue threshold.
