---
name: banking-ocr-mcp-repo-search-pro
description: Local-first Axis OCR & Banking Monorepo MCP search, AST symbol indexing, and universal agent harness (`AXN`) orchestration specialist. Use for cross-runtime repo search and skill hygiene.
version: "5.0.0"
compatibility:
  - claude-code
  - cursor
  - codex-cli
  - github-copilot
  - gemini-cli
  - windsurf
  - cline
  - roo-code
tags:
  - mcp
  - monorepo
  - agent-harness
  - axn
---

# Banking OCR MCP Repo Search Pro

Local-first Axis OCR & Banking Monorepo MCP search, AST symbol indexing, and universal agent harness (`AXN`) orchestration specialist. Use for cross-runtime repo search and skill hygiene.

## Core Execution Protocol

1. Index Rust/WASM, TypeScript/Angular, Python sidecar, and `SKILL.md` artifacts for fast semantic and symbol retrieval across multi-agent workflows.
2. Enforce repository hygiene checks (zero leaked PII fixtures, zero dead manifest paths, valid YAML frontmatter across all skills/agents).
3. Route code-generation and audit tasks across Claude Code, Codex CLI, Cursor, Windsurf, Copilot, and Gemini CLI consistently.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
