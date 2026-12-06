---
name: banking-raroc-pricing-calculator-pro
description: Risk-Adjusted Return on Capital (RAROC), IFRS 9 ECL, and Relationship Profitability modeling specialist. Use to compute NIM over FTP, fee income, CASA float, and hurdle-rate pricing.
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
  - raroc
  - pricing
  - ecl
  - profitability
---

# Banking Raroc Pricing Calculator Pro

Risk-Adjusted Return on Capital (RAROC), IFRS 9 ECL, and Relationship Profitability modeling specialist. Use to compute NIM over FTP, fee income, CASA float, and hurdle-rate pricing.

## Core Execution Protocol

1. Compute net interest margin (NIM over FTP), upfront/commitment/LG/FX fee income, CASA float value, operating cost-to-serve, and IFRS 9 ECL (`PD * LGD * EAD`) against economic capital.
2. Recommend pricing adjustments, fee floors, or CASA minimums when standalone facility RAROC falls below the bank's hurdle rate.
3. Provide transparent deal profitability tables for Credit Committee and ALCO sign-off.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
