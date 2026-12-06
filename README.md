<div align="center">

```text
    ___   _  __ _   __
   /   | | |/ // | / /
  / /| | |   //  |/ / 
 / ___ |/   |/ /|  /  
/_/  |_/_/|_/_/ |_/   
```

# AXN — Agent eXecution Network

**The multi-runtime agent harness operating system.**  
*Your agent can write code, but AXN gives it a coordinated engineering system: it plans before it builds, verifies every edit, blocks destructive actions, and persists instincts across sessions.*

[![Stars](https://img.shields.io/github/stars/serety95/AXN?style=flat-square&color=00F0FF&labelColor=0D1117)](https://github.com/serety95/AXN/stargazers)
[![Forks](https://img.shields.io/github/forks/serety95/AXN?style=flat-square&color=white&labelColor=0D1117)](https://github.com/serety95/AXN/network/members)
[![License: MIT](https://img.shields.io/badge/license-MIT-white?style=flat-square&labelColor=0D1117)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-native-D97757?style=flat-square&labelColor=0D1117)](#runtime-matrix)
[![Cursor](https://img.shields.io/badge/Cursor-native-00A8E8?style=flat-square&labelColor=0D1117)](#runtime-matrix)
[![Codex CLI](https://img.shields.io/badge/Codex%20CLI-native-10A37F?style=flat-square&labelColor=0D1117)](#runtime-matrix)

[Quickstart](#-quickstart) · [The AXN Loop](#-the-axn-engineering-loop) · [Starter Modules](#-starter-modules) · [Security & Shield](#-security--agent-shield) · [Runtime Matrix](#-runtime-matrix) · [Architecture](#-architecture) · [Guides](#-guides--docs)

</div>

---

> [!WARNING]
> **Official sources only.** Install AXN exclusively from `github.com/serety95/AXN`. Third-party re-uploads and unofficial mirrors are not maintained or reviewed and may contain malicious hooks or prompt injections.

---

## Why AXN?

Modern AI coding workflows break down in four predictable ways: configs drift across tools, agents burn tens of thousands of tokens grepping blindly, LLMs declare *"Done!"* on broken builds, and hard-won session lessons vanish the moment you close the chat.

AXN solves this at the **harness layer**—optimizing your active context window while persisting skills, instincts, memory, and deterministic verification outside ephemeral chat history:

*   **Zero-Drift Symlink Sync:** Edit a skill, agent persona, or hook once in `~/.axn`. It is immediately live across `~/.claude`, `~/.cursor`, and `~/.codex`.
*   **Deterministic Guardrails:** Move safety rules, linters, secret scans, and test gates out of natural-language prompts and into fast, zero-token shell hooks.
*   **Continuous Learning & Instincts:** Extract recurring bug fixes, codebase conventions, and architectural decisions into durable, reusable instincts instead of re-prompting from scratch.
*   **Progressive Context Disclosure:** Keep `SKILL.md` files lean (`<500` lines) with on-demand references and compressed `.ai/MAP.md` indexes so your context window stays sharp.
*   **Atomic & Reversible:** Existing non-symlink files are automatically backed up before linking, and `--uninstall` cleanly removes only symlinks owned by AXN.

---

## The AXN Engineering Loop

AXN standardizes autonomous development around a closed, self-healing 7-stage ROI loop:

```text
Preflight ──▶ Rank ──▶ Route ──▶ Verify ──▶ Escalate ──▶ Attribute ──▶ Distill/Prune
```

1.  **Preflight:** Read `.ai/MAP.md`, consult `instincts/INDEX.md`, and check repo/rate/quota limits before deep reads.
2.  **Rank:** Prioritize highest-ROI tasks and define failing test cases or acceptance gates up front.
3.  **Route:** Query `scripts/learn-router.py --recommend` to pick the lowest expected-cost safe tier (falling back to `config/cost-tiers.yaml`).
4.  **Verify:** Execute edits under `PreToolUse` blast-radius protection, `PostToolUse` scoped typechecks (`auto-verify-loop`), and `stop-gate-verifier` (`.ai/verify.cmd`).
5.  **Escalate:** Step reasoning effort (`low -> medium -> high`) before upgrading tier after 2 failed attempts on the same root cause.
6.  **Attribute:** Emit concrete `AXN_TELEMETRY` (with `instincts_used`) so `orchestrator-feedback.sh` records deterministic outcome and failure signatures.
7.  **Distill & Prune:** Run `scripts/learn-router.py --roi-report` to promote recurring failure signatures into `instincts/` or `hooks/` and prune unused instincts.

---

## Single Source of Orchestration (Global -> Local -> Project)

AXN orchestrates all AI agents from **one canonical precedence stack** validated by `schemas/orchestrator.schema.json` and executed by `scripts/orchestrator.py`:

1. **Global (`config/orchestrator.json`):** Canonical suites (`core`, `security`, `axis-cv-math`, `banking-pro-suite`), routing rules, and `immutable_guardrails`.
2. **Local (`~/.axn/local.orchestrator.json`):** Machine-specific active runtimes, profile, and local parallelism/hardware overrides.
3. **Project (`<repo>/.axn/orchestrator.json`):** Repo-committed enabled suites, lead orchestrator, verify command, and project-local agent/skill directories.
4. **Project-Local (`<repo>/.axn/orchestrator.local.json`):** Personal gitignored project overrides.

```bash
# Scaffold a project orchestrator manifest (presets: general | axis-ocr | banking | security)
python3 ~/.axn/scripts/orchestrator.py init-project /path/to/repo --preset axis-ocr

# Resolve the merged Global -> Local -> Project plan
python3 ~/.axn/scripts/orchestrator.py resolve --project /path/to/repo --json

# Deterministically route a task to lead agent, specialists, skills, tier, and guardrails
python3 ~/.axn/scripts/orchestrator.py route --task "Calibrate RCPS and McNemar paired CER gate" --project /path/to/repo

# Validate referential integrity and immutable guardrail preservation
python3 ~/.axn/scripts/orchestrator.py check --project /path/to/repo
```

---

## Quickstart

### 1. One-Line Install

```bash
git clone https://github.com/serety95/AXN.git ~/.axn && ~/.axn/scripts/sync.sh --wire-hooks
```

*(Defaults to `--profile core` and safely merges AXN's 6 lifecycle hooks into `~/.claude/settings.json`. Use `--profile full` to link all 350+ skills and commands.)*

### 2. Optional CLI Alias

Add this to your `~/.zshrc` or `~/.bashrc`:

```bash
alias axn="~/.axn/scripts/sync.sh"
```

### 3. Targeted Sync, Dry-Run & Safe Rollback

```bash
# Preview every symlink & hook-wiring action without modifying your filesystem
axn --dry-run --wire-hooks

# Sync all skills/commands/rules (Developer / Full profile)
axn --profile full --wire-hooks

# Sync specific runtimes only
axn --claude --codex

# Cleanly unlink AXN symlinks and unwire AXN hooks
axn --uninstall --wire-hooks
```

> [!NOTE]
> **Avoid stacking duplicate installs.** Choose either AXN's symlink sync or a native runtime plugin—do not stack a manual copy on top of a symlinked target. Existing non-symlink files are automatically backed up to `<target>.bak.<timestamp>`.

---

## Starter Modules

AXN ships with **6 core starter modules** (4 deterministic lifecycle hooks + 2 high-leverage skills, plus `config-protection` & `orchestrator-feedback`) ready on Day 1:

| Module | Type | Trigger / Invocation | Core Problem Solved |
| :--- | :--- | :--- | :--- |
| **`blast-radius-guard`** | `PreToolUse` Hook | Before `Bash`, `Write`, `Edit`, `Read` | Hard-blocks destructive shell commands (`rm -rf /`, `--force` push, `DROP TABLE`, `chmod 777`) and `.env` leaks before execution. |
| **`token-budget-guard`** | `PreToolUse` Hook | Before `Read` or `Bash` | Blocks unbounded reads of lockfiles, minified/vendor noise, and massive files while allowing bounded `offset`/`limit` slices. |
| **`auto-verify-loop`** | `PostToolUse` Hook | After `Edit` or `Write` | Runs scoped `tsc`, `biome`, `ruff`, or `cargo check` on modified files and feeds errors back so the agent self-heals in the same turn. |
| **`stop-gate-verifier`** | `Stop` Hook | When agent attempts to finish | Checks `git status` and runs your fast test suite (`.ai/verify.cmd`); blocks completion until tests pass. |
| **`repo-map-compressor`** | Skill | *"Map this repo"* / onboarding | Extracts exported symbols, routes, and boundaries into a `<1,500`-token `.ai/MAP.md` index to slash codebase exploration burn. |
| **`adversarial-diff-audit`** | Skill | *"Audit my diff"* / pre-PR | Zero-praise, staff-level review of `git diff` targeting auth flaws, race conditions, N+1 leaks, and unhandled error paths. |

### How the Self-Healing Hook Loop Works

```text
Agent proposes tool call
        │
        ▼
[PreToolUse]  blast-radius-guard.sh  ──(destructive?)──▶ Exit 2 (Hard Block + Reason)
        │ (safe)
        ▼
Tool executes (Edit / Write / Bash)
        │
        ▼
[PostToolUse] auto-verify-loop.sh    ──(lint/type err)─▶ Feeds stderr back to Agent
        │ (clean)
        ▼
Agent attempts to finish turn
        │
        ▼
[Stop]        stop-gate-verifier.sh  ──(tests fail?)───▶ Exit 2 (Forces fix loop)
        │ (green)
        ▼
Task complete ✓
```

---

## Security & Agent Shield

Autonomous agents with shell and MCP access expand your attack surface. AXN enforces security by default:

*   **Zero-Token Command Blocking:** `blast-radius-guard` intercepts destructive commands and secret reads deterministically before they hit your OS.
*   **Config & MCP Hygiene:** Keep machine-local `settings.json`, `config.toml`, and API keys out of version control; pin MCP server versions instead of using `@latest`.
*   **Pre-Merge Security Audits:** `adversarial-diff-audit` scans staged diffs for injection vectors, broken auth checks, and leaked credentials before code leaves your machine.

---

## Runtime Matrix

AXN maps a single unified repository layout into the native paths expected by each runtime:

| Monorepo Source | Claude Code (`~/.claude`) | Cursor (`~/.cursor`) | Codex CLI (`~/.codex`) |
| :--- | :--- | :--- | :--- |
| `skills/<name>/` | `~/.claude/skills/<name>` | `~/.cursor/skills/<name>` | `~/.codex/skills/<name>` |
| `agents/<name>.md` | `~/.claude/agents/<name>.md` | `~/.cursor/rules/<name>.mdc` | *(loaded via `AGENTS.md`)* |
| `commands/` | `~/.claude/commands` | `~/.cursor/commands` | *Roadmap* |
| `rules/` | `~/.claude/rules` | *Claude-only (`rules/`)* | *Roadmap* |
| `contexts/` | `~/.claude/contexts` | *Roadmap* | *Roadmap* |
| `hooks/` | `~/.claude/hooks` | `~/.cursor/hooks` | *Roadmap* |
| `templates/GLOBAL_AGENTS.md` | `~/.claude/CLAUDE.md` | `~/.cursor/rules/global.mdc` | `~/.codex/AGENTS.md` |

| Harness | Skills (`SKILL.md`) | Sub-Agents / Rules | Lifecycle Hooks | Status |
| :--- | :---: | :---: | :---: | :--- |
| **Claude Code** | Native | Full | Full | **Supported** |
| **Cursor** | Native | Agents + `global.mdc` | Full | **Supported** |
| **Codex CLI** | Native | Via `AGENTS.md` | Planned | **Supported** |
| **Gemini CLI / OpenCode / Zed** | Planned | Planned | Planned | **Roadmap** |

---

## Architecture

```text
AXN/
├── agents/                     # Sub-agent personas (pinned to T0-T3 cost tiers)
├── config/                     # Multi-provider 4-tier cost routing (cost-tiers.yaml)
├── skills/                     # Progressive-disclosure skills (<500 lines in SKILL.md, 350+ modules)
├── commands/                   # Slash commands (99 workflows for TDD, plan, review, verify)
├── rules/                      # Always-loaded common & language-specific rules (122 rules)
├── contexts/                   # Mode-specific context profiles (dev, research, review)
├── hooks/                      # Deterministic lifecycle guardrails (.sh hooks + route-skills.mjs)
│   ├── pre-tool-use/
│   │   ├── blast-radius-guard.sh
│   │   ├── config-protection.sh
│   │   └── token-budget-guard.sh
│   ├── post-tool-use/
│   │   └── auto-verify-loop.sh
│   └── stop/
│       ├── orchestrator-feedback.sh
│       └── stop-gate-verifier.sh
├── instincts/                  # Persistent cross-session learnings (INDEX.md + TEMPLATE.md)
├── manifests/                  # Selective install profiles, modules & runtime matrix
├── schemas/                    # JSON schemas for manifests, hooks, and skills
├── tests/                      # Regression tests for manifests, sync, hooks & learn-router
├── tools/                      # Pinned MCP server templates (no unpinned @latest)
├── templates/                  # Shared GLOBAL_AGENTS.md, MAP.md, contexts & project starters
└── scripts/
    ├── learn-router.py         # Expected-cost & ROI EMA routing learner (linked as axn-router)
    ├── sync.sh                 # Idempotent multi-runtime symlink manager + --wire-hooks (+ sync.ps1)
    └── validate.sh             # CI check: syntax, permissions, manifests, tests, paths, Unicode & JSON
```

---

## Configuration

### 1. Why Machine-Local Configs Are Not Symlinked

AXN deliberately **does not symlink** `~/.claude/settings.json` or `~/.codex/config.toml`. Those files contain machine-local auth state, model preferences, and permissions. Keep them local and point their hook entries at your synced `~/.claude/hooks/` paths.

### 2. Wiring Hooks in Claude Code (`~/.claude/settings.json`)

Run `~/.axn/scripts/sync.sh --wire-hooks` (or `.\scripts\sync.ps1 -WireHooks` on Windows) to merge all 6 AXN hooks into `~/.claude/settings.json` automatically with timestamped backup, or merge manually:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|Write|Edit|Read",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/pre-tool-use/blast-radius-guard.sh"
          }
        ]
      },
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/pre-tool-use/config-protection.sh"
          }
        ]
      },
      {
        "matcher": "Read|Bash",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/pre-tool-use/token-budget-guard.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/post-tool-use/auto-verify-loop.sh"
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/stop/stop-gate-verifier.sh"
          },
          {
            "type": "command",
            "command": "~/.claude/hooks/stop/orchestrator-feedback.sh"
          }
        ]
      }
    ]
  }
}
```

### 3. Per-Project Test Gate (`.ai/verify.cmd`)

Drop a single-line verification command in `.ai/verify.cmd` at any repository root to activate `stop-gate-verifier`:

```bash
# TypeScript / Node
npm run typecheck && npm test -- --run

# Python
pytest -q

# Rust
cargo test --quiet
```

### 4. 4-Tier Multi-Provider Cost Routing (`config/cost-tiers.yaml`)

AXN routes work across **4 cost tiers** for Claude Code, Codex CLI, Cursor, Gemini CLI, OpenCode, and Local `$0` models (MLX / LM Studio `Qwen3.5-9B`, Ollama):

| Tier | Claude Code | Codex CLI | Cursor | Gemini CLI | OpenCode | Local ($0) | Primary Tasks |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T0 Local** | — | — | — | — | — | MLX / LM Studio `Qwen3.5-9B`, Ollama | `commit_msg`, `docstring`, `log_summary`, `simple_transform` |
| **T1 Scout** | `haiku` (`claude-haiku-5-5`) | `gpt-6-luna` | `cost` / `Composer 2.5` | `flash-lite` / `flash` | `fast` | — | `explore`, `grep`, `repo_map`, `lint_fix`, `boilerplate` |
| **T2 Builder** | `sonnet` (`claude-sonnet-5-5`) | `gpt-6-sol` | `balance` / `sonnet` | `pro` / `medium` | `standard` | — | `feature_impl`, `unit_tests`, `refactor`, `api_endpoint` |
| **T3 Architect** | `opus` (`claude-opus-5-5` / `fable`) | `gpt-6-astra` | `intelligence` / `opus` / `Grok 4.7` | `pro` / `deep` | `frontier` | — | `architecture_plan`, `security_audit`, `race_condition_debug` |

- **Effort-Before-Tier:** Step up reasoning effort (`low -> medium -> high`) before upgrading to a higher tier.
- **2-Strike Escalation Gate:** Start implementation at **T2 Builder**; escalate to **T3 Architect** only after `auto-verify-loop` or `stop-gate-verifier` fails twice on the same root cause.
- **Expected-Cost & ROI Smart Learning (`scripts/learn-router.py`):** Minimizes expected cost `E[cost] = cost(tier) + (1 - p_eff) * escalation_cost(tier)` using `relative_cost` (`T0=0, T1=1, T2=20, T3=40`) from `config/cost-tiers.yaml`, task safety floors (`0.90` for `security_audit`/`architecture_plan`/`race_condition_debug`, `0.75` otherwise), cold-start EMA (`alpha=0.4` for `<3` tier samples, `0.2` thereafter), and `14`-day staleness re-probing. Tracks `instincts_used` pass-rate lift and sanitized `failure_signatures`:
  ```bash
  # Query lowest expected-cost safe tier (falls back to config/cost-tiers.yaml when null)
  axn-router --recommend --task-type feature_impl --stack typescript

  # Inspect cost savings vs always-T2/T3, instinct lift/bloat, and recurring failure promotion candidates
  axn-router --roi-report

  # Inspect raw weights or replay routing-ledger.jsonl (also available via ~/.axn/scripts/learn-router.py)
  python3 ~/.axn/scripts/learn-router.py --summary
  python3 ~/.axn/scripts/learn-router.py --recompute
  ```

---

## Authoring Custom Modules

### Adding a Skill

Create `skills/<skill-name>/SKILL.md` with valid YAML frontmatter:

```markdown
---
name: my-skill-name
description: Concise trigger description explaining when the agent should load this skill.
---

# Skill Instructions
Keep SKILL.md under 500 lines. Move heavy reference docs to `references/` and executable logic to `scripts/`.
```

### Adding a Hook

1.  Place your script in `hooks/pre-tool-use/`, `hooks/post-tool-use/`, or `hooks/stop/`.
2.  Mark it executable in Git so fresh clones work immediately:
    ```bash
    git update-index --chmod=+x hooks/<event>/<your-hook>.sh
    ```
3.  Exit `0` to allow, or exit `2` (with a clear reason on `stderr`) to hard-block and feed instructions back to the agent.

### Validation

Run the validation suite locally before committing or opening a PR:

```bash
./scripts/validate.sh
```

---

## Guides & Docs

*   `docs/shortform-guide.md` — 5-minute setup and daily workflow cheat sheet
*   `docs/security-guide.md` — Hardening hooks, MCP permissions, and secret boundaries
*   `TROUBLESHOOTING.md` — Resolving symlink conflicts, hook exit codes, and runtime quirks

---

## Roadmap

*   [ ] **Manifest-driven selective installs** (`install-plan` / `install-apply` + `doctor` / `repair` state tracking)
*   [ ] **Project-level sync mode** (`axn --project ./my-app`) for per-repo `.claude/` and `.cursor/` overrides
*   [ ] **Continuous learning pipeline** to automatically extract recurring session fixes into `instincts/`
*   [ ] **Expanded harness adapters** for Gemini CLI, OpenCode, Zed, and GitHub Copilot
*   [ ] **Built-in Security Scanner** (`axn shield`) to audit prompts, hooks, and MCP configs for leaks

---

## Contributing

Pull requests for new high-signal skills, deterministic hooks, and runtime adapters are welcome.

1.  Fork the repository and create your feature branch (`git checkout -b feat/my-skill`).
2.  Keep skills focused, tool-agnostic where possible, and under 500 lines.
3.  Run `./scripts/validate.sh` and ensure all checks pass.
4.  Open a Pull Request describing the exact pain point your module solves.

## License

Released under the [MIT License](LICENSE). Open-source forever—fork it, adapt it, and ship faster.
