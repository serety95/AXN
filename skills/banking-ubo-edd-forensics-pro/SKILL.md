---
name: banking-ubo-edd-forensics-pro
description: Multi-tier corporate ownership graph resolver, Ultimate Beneficial Owner (UBO >=25%) tracer, and Enhanced Due Diligence (EDD) investigator. Use for layered holdings, offshore parents, and Source of Wealth checks.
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
  - ubo
  - edd
  - ownership-graph
  - emlcu
---

# Banking Ubo EDD Forensics Pro

Multi-tier corporate ownership graph resolver, Ultimate Beneficial Owner (UBO >=25%) tracer, and Enhanced Due Diligence (EDD) investigator. Use for layered holdings, offshore parents, and Source of Wealth checks.

## Core Execution Protocol

1. Unwind multi-tiered holding structures, family trusts, and corporate partners (`ممثلاً عن`) down to natural persons holding `>= 25%` effective ownership or control.
2. Flag shell entities, nominee arrangements, opaque offshore parents, or unexplained rapid capital injections for mandatory EDD and Source of Wealth (SoW) verification.
3. Output structured UBO ownership trees and EMLCU compliance sign-off records.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
