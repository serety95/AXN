---
name: banking-wealth-private-bancassurance-pro
description: Affluent/Private Banking, Wealth Management, Egyptian T-Bills/Bonds custody, CD-backed credit lines, and Bancassurance specialist. Use for HNW portfolios and deposit-secured facilities.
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
  - wealth-management
  - private-banking
  - t-bills
  - bancassurance
---

# Banking Wealth Private Bancassurance Pro

Affluent/Private Banking, Wealth Management, Egyptian T-Bills/Bonds custody, CD-backed credit lines, and Bancassurance specialist. Use for HNW portfolios and deposit-secured facilities.

## Core Execution Protocol

1. Structure investment portfolios across Egyptian Treasury Bills/Bonds, money-market funds, certificates of deposit (CDs), and Sharia-compliant Sukuk.
2. Design credit-line-against-deposits (`تسهيل بضمان ودائع/شهادات`) with automated lien holds and LTV margin rules.
3. Integrate corporate key-person and credit-life Bancassurance protection.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
