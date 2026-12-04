<div align="center">

```text
    ___   _  __ _   __
   /   | | |/ // | / /
  / /| | |   //  |/ / 
 / ___ |/   |/ /|  /  
/_/  |_/_/|_/_/ |_/   
```

# AXN — Agent eXecution Network

**Verification hooks and shared workflows for AI coding agents.**

AXN feeds failures from your repository's checks back to Claude Code and shares skills and instructions across Claude Code, Cursor, and Codex CLI.

[![Stars](https://img.shields.io/github/stars/serety95/AXN?style=flat-square&color=00F0FF&labelColor=0D1117)](https://github.com/serety95/AXN/stargazers)
[![Forks](https://img.shields.io/github/forks/serety95/AXN?style=flat-square&color=white&labelColor=0D1117)](https://github.com/serety95/AXN/network/members)
[![License: MIT](https://img.shields.io/badge/license-MIT-white?style=flat-square&labelColor=0D1117)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-native-D97757?style=flat-square&labelColor=0D1117)](#runtime-matrix)
[![Cursor](https://img.shields.io/badge/Cursor-native-00A8E8?style=flat-square&labelColor=0D1117)](#runtime-matrix)
[![Codex CLI](https://img.shields.io/badge/Codex%20CLI-native-10A37F?style=flat-square&labelColor=0D1117)](#runtime-matrix)

[Quickstart](#quickstart) · [Verification demo](#verification-demo) · [The AXN Loop](#the-axn-engineering-loop) · [Starter Modules](#starter-modules) · [Security & Shield](#security--agent-shield) · [Runtime Matrix](#runtime-matrix) · [Architecture](#architecture) · [Guides](#guides--docs)

</div>

---

> [!WARNING]
> **Official sources only.** Install AXN exclusively from `github.com/serety95/AXN`. Third-party re-uploads and unofficial mirrors are not maintained or reviewed and may contain malicious hooks or prompt injections.

---

## Why AXN?

Modern AI coding workflows break down in four predictable ways: configs drift across tools, agents burn tens of thousands of tokens grepping blindly, LLMs declare *"Done!"* on broken builds, and hard-won session lessons vanish the moment you close the chat.

AXN solves this at the **harness layer**—optimizing your active context window while persisting skills, instincts, memory, and deterministic verification outside ephemeral chat history:

*   **Shared configuration.** Edit a linked skill or instruction in your AXN checkout and each supported agent reads the same file.
*   **Deterministic Guardrails:** Move safety rules, linters, secret scans, and test gates out of natural-language prompts and into fast, zero-token shell hooks.
*   **Continuous Learning & Instincts:** Extract recurring bug fixes, codebase conventions, and architectural decisions into durable, reusable instincts instead of re-prompting from scratch.
*   **Progressive Context Disclosure:** Keep `SKILL.md` files lean (`<500` lines) with on-demand references and compressed `.ai/MAP.md` indexes so your context window stays sharp.
*   **Preview and backups.** Review the changes before applying them. The installer backs up existing files before replacing them with links.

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

## Quickstart

Start with Claude Code and the default `core` profile. Install Git and Python 3 for the setup. On Windows, use PowerShell for installation and Git Bash for the hooks. See [Windows symlink permissions](TROUBLESHOOTING.md#2-windows-symlink-permissions) if Windows blocks link creation.

### macOS and Linux

Preview the links and hook settings from a fresh checkout. If you already have an AXN checkout, use its path.

```bash
git clone https://github.com/serety95/AXN.git ~/.axn
~/.axn/scripts/sync.sh --claude --wire-hooks --dry-run
```

Apply the previewed setup.

```bash
~/.axn/scripts/sync.sh --claude --wire-hooks
```

### Windows PowerShell

```powershell
$axnPath = Join-Path $env:USERPROFILE '.axn'
git clone https://github.com/serety95/AXN.git $axnPath
& (Join-Path $axnPath 'scripts\sync.ps1') -Claude -WireHooks -DryRun
```

Apply the previewed setup in the same PowerShell session.

```powershell
& (Join-Path $axnPath 'scripts\sync.ps1') -Claude -WireHooks
```

### Set a repository check

In your project, add one fast Bash command to `.ai/verify.cmd`, such as `npm run typecheck && npm test`. Start a Claude Code session in the repository. When Claude first tries to finish, AXN runs the command and feeds any failure back for correction.

### Add runtimes or remove AXN

Add `--cursor` or `--codex` to the Bash install command, or `-Cursor` or `-Codex` in PowerShell. Use `--profile full` or `-Profile full` to link the full catalog.

To remove the Claude Code links and hook entries, run the matching uninstall command from your AXN checkout. Restore your previous files from the `.bak.<timestamp>` paths printed during installation.

```bash
./scripts/sync.sh --claude --uninstall --wire-hooks
```

```powershell
.\scripts\sync.ps1 -Claude -Uninstall -WireHooks
```

> [!NOTE]
> **Avoid stacking duplicate installs.** Choose either AXN's symlink sync or a native runtime plugin—do not stack a manual copy on top of a symlinked target. Existing non-symlink files are automatically backed up to `<target>.bak.<timestamp>`.

---

## Verification demo

From the AXN checkout, run this smoke test with Git, Bash, and Python 3. On macOS and Linux, use `python3` if your executable has that name.

```text
python -B -m unittest discover -s tests -k test_stop_gate_and_feedback_e2e -v
```

The test creates a temporary repository, confirms that a failing check returns exit code `2`, then fixes the fixture and confirms that the same check returns `0`. A passing run ends with `OK`.

---

## Starter Modules

AXN ships with **6 core starter modules** (4 deterministic lifecycle hooks + 2 high-leverage skills, plus `config-protection` & `orchestrator-feedback`) ready on Day 1:

| Module | Type | Trigger / Invocation | Core Problem Solved |
| :--- | :--- | :--- | :--- |
| **`blast-radius-guard`** | `PreToolUse` Hook | Before `Bash`, `Write`, `Edit`, `Read` | Hard-blocks destructive shell commands (`rm -rf /`, `--force` push, `DROP TABLE`, `chmod 777`) and `.env` leaks before execution. |
| **`token-budget-guard`** | `PreToolUse` Hook | Before `Read` or `Bash` | Blocks unbounded reads of lockfiles, minified/vendor noise, and massive files while allowing bounded `offset`/`limit` slices. |
| **`auto-verify-loop`** | `PostToolUse` Hook | After `Edit` or `Write` | Runs scoped `tsc`, `biome`, `ruff`, or `cargo check` on modified files and feeds errors back so the agent self-heals in the same turn. |
| **`stop-gate-verifier`** | `Stop` Hook | When the agent first attempts to finish | Runs the command configured in `.ai/verify.cmd` and feeds a failure back for correction. |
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
| **Claude Code** | Native | Full | Wired with `--wire-hooks` or `-WireHooks` | **Supported** |
| **Cursor** | Native | Agents + `global.mdc` | Hook files linked | **Supported** |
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

Run `~/.axn/scripts/sync.sh --claude --wire-hooks` or `.\scripts\sync.ps1 -Claude -WireHooks` on Windows to merge the six AXN hooks into `~/.claude/settings.json`. An existing settings file is backed up before changes are written. You can also merge the entries below manually.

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

Put one Bash command in `.ai/verify.cmd` at the repository root. The hook runs the first nonblank, noncomment line from that directory, so combine checks on one line when needed.

| Project | Example command |
| --- | --- |
| TypeScript / Node | `npm run typecheck && npm test` |
| Python | `pytest -q` |
| Rust | `cargo test --quiet` |

The hook skips the follow-up stop attempt once Claude Code is responding to a stop hook, which lets the turn exit without an endless retry.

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

On Windows PowerShell, run the same suite through Git Bash.

```powershell
.\scripts\validate.ps1
```

---

## Guides & Docs

*   [Shortform guide](docs/shortform-guide.md) for setup and daily use
*   [Security guide](docs/security-guide.md) for hooks, MCP permissions, and secrets
*   [Troubleshooting](TROUBLESHOOTING.md) for symlink conflicts, hook exit codes, and runtime-specific setup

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
