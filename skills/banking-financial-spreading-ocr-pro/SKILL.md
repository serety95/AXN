---
name: banking-financial-spreading-ocr-pro
description: Automated financial statement and trial balance spreading specialist converting Arabic/English PDFs into standardized EAS/IFRS line items. Use for 3-year balance sheet spreading and auditor opinion checks.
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
  - financial-spreading
  - eas
  - ifrs
  - trial-balance
---

# Banking Financial Spreading OCR Pro

Automated financial statement and trial balance spreading specialist converting Arabic/English PDFs into standardized EAS/IFRS line items. Use for 3-year balance sheet spreading and auditor opinion checks.

## Core Execution Protocol

1. Normalize Egyptian Accounting Standards (EAS) and IFRS Balance Sheets, Income Statements, and Cash Flow Statements across 3 fiscal years (`units_multiplier`: `1` vs `1000`).
2. Reconcile sub-notes (fixed assets, debt schedule, related-party balances, tax provisions) and flag qualified/adverse/disclaimer auditor opinions.
3. Enforce deterministic balance checks (`Total Assets == Total Liabilities + Equity`) before releasing spread ratios to underwriting.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
