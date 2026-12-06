---
name: banking-financial-modeling-stress-pro
description: Corporate & SME 3-statement financial projection, debt-sizing, sensitivity, and DSCR stress-testing specialist. Use for Corridor rate shocks, revenue downside models, and sustainable debt sizing.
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
  - financial-modeling
  - stress-testing
  - dscr
  - ebitda
---

# Banking Financial Modeling Stress Pro

Corporate & SME 3-statement financial projection, debt-sizing, sensitivity, and DSCR stress-testing specialist. Use for Corridor rate shocks, revenue downside models, and sustainable debt sizing.

## Core Execution Protocol

1. Build base, downside (`-15%` revenue, `+200 bps` CBE Corridor shock, `+15 days` DSO), and severe stress cash-flow models to size maximum sustainable debt.
2. Verify accounting identities (`Assets == Liabilities + Equity`, Cash Flow reconciliation) and separate recurring EBITDA from one-off revaluation or non-operating gains.
3. Calculate minimum `DSCR >= 1.20x` (SME) / `>= 1.25x` (Term/Project) across all forecast periods.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
