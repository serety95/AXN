---
name: banking-cashflow-bank-statement-pro
description: Forensic corporate/SME bank statement analyzer detecting window dressing, round-tripping, cash intensity, and banking penetration. Use for 6-12 month bank statement reconciliation and AML inflow checks.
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
  - bank-statements
  - cashflow
  - forensics
  - aml
---

# Banking Cashflow Bank Statement Pro

Forensic corporate/SME bank statement analyzer detecting window dressing, round-tripping, cash intensity, and banking penetration. Use for 6-12 month bank statement reconciliation and AML inflow checks.

## Core Execution Protocol

1. Verify mathematical reconciliation (`Opening + Credits - Debits == Closing` within `0.01`) across 6-12 months of multi-bank statements.
2. Compute annualized credit turnover vs. declared financial statement revenue (`Banking Penetration %`, flagging `>30%` gaps), average daily/monthly balances, and inward/outward returned checks.
3. Detect circular/related-party transfers, end-of-month window dressing, `>50%` cash deposit AML triggers, and `>40%` single-counterparty concentration.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
