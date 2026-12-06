---
name: banking-nbfi-leasing-factoring-pro
description: FRA-regulated Non-Banking Financial Institution (NBFI) specialist for Financial Leasing (Law 176/2018), Recourse/Non-Recourse Factoring, and SME Finance. Use to structure asset-backed or invoice-backed alternatives.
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
  - nbfi
  - fra
  - financial-leasing
  - factoring
---

# Banking NBFI Leasing Factoring Pro

FRA-regulated Non-Banking Financial Institution (NBFI) specialist for Financial Leasing (Law 176/2018), Recourse/Non-Recourse Factoring, and SME Finance. Use to structure asset-backed or invoice-backed alternatives.

## Core Execution Protocol

1. Structure Financial Leasing (`التأجير التمويلي` - Law 176/2018) for CAPEX/equipment/real estate with asset-title retention, LTV haircuts, and tax-depreciation alignment.
2. Structure Recourse and Non-Recourse Factoring (`التخصيم`) anchored on verified B2B invoices, debtor credit quality, dilution reserves (`10%-20%`), and formal assignment notices.
3. Route collateral-light or high-leverage bank turn-downs to tailored NBFI structures where asset/receivable control mitigates balance-sheet gaps.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
