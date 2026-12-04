# AXN Shortform Guide

Start with Claude Code, then add Cursor or Codex CLI when you want to share your AXN skills and instructions.

---

## 1. Install & Sync

### macOS and Linux
```bash
git clone https://github.com/serety95/AXN.git ~/.axn
~/.axn/scripts/sync.sh --claude --dry-run --wire-hooks
```

Review the preview, then run `~/.axn/scripts/sync.sh --claude --wire-hooks`.

### Windows PowerShell
```powershell
$axnPath = Join-Path $env:USERPROFILE '.axn'
git clone https://github.com/serety95/AXN.git $axnPath
& (Join-Path $axnPath 'scripts\sync.ps1') -Claude -DryRun -WireHooks
```

Review the preview, then run `& (Join-Path $axnPath 'scripts\sync.ps1') -Claude -WireHooks`. See [Windows symlink permissions](../TROUBLESHOOTING.md#2-windows-symlink-permissions) if the link creation fails.

Run the [verification demo](../README.md#verification-demo) to see the stop hook reject a failing check and accept it after the fixture is fixed.

---

## 2. Common Sync Commands

```bash
# Default profile is 'core' (templates, hooks, core skills, agents, rules, contexts)
~/.axn/scripts/sync.sh --claude --codex --wire-hooks

# Sync the full 350+ skill and command catalog
~/.axn/scripts/sync.sh --profile full --wire-hooks

# Sync minimal profile (GLOBAL_AGENTS.md + hooks only)
~/.axn/scripts/sync.sh --profile minimal --wire-hooks

# Cleanly remove AXN symlinks and unwire AXN hooks
~/.axn/scripts/sync.sh --uninstall --wire-hooks
```

---

## 3. Daily 7-Stage ROI Loop

```text
Preflight -> Rank -> Route -> Verify -> Escalate -> Attribute -> Distill/Prune
```

1. **Preflight:** Ask your agent to run `repo-map-compressor` for `.ai/MAP.md` (<1,500 tokens) and check `instincts/INDEX.md`.
2. **Rank & Gate:** Copy `templates/project/.ai/verify.cmd` to your repo's `.ai/verify.cmd` and set your fast test/typecheck command.
3. **Route:** Query `axn-router --recommend --task-type <type> --stack <stack>` (or `python3 ~/.axn/scripts/learn-router.py --recommend ...`).
4. **Verify & Escalate:**
   - `blast-radius-guard` + `config-protection` + `token-budget-guard` (`PreToolUse`) guard shell/config/context budgets.
   - `auto-verify-loop` (`PostToolUse`) runs scoped typecheck/lint after edits.
   - `stop-gate-verifier` (`Stop`) runs `.ai/verify.cmd` on the first completion attempt and sends failures back for correction.
   - Step reasoning effort (`low -> medium -> high`) before upgrading tier after 2 failed strikes.
5. **Attribute & Distill:** `orchestrator-feedback.sh` logs telemetry and sanitized failure signatures; run `axn-router --roi-report` to promote recurring failures into `instincts/` or `hooks/` and prune unused instincts.

---

## 4. Validate & Test Before Committing

```bash
./scripts/validate.sh
```
On Windows PowerShell:
```powershell
.\scripts\validate.ps1
```
