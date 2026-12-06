---
name: banking-syndication-corporate-pro
description: Large Corporate (>200M EGP), syndicated loan, club deal, and multi-bank facility structuring specialist. Use for corporate rerouting, RCFs, pari-passu intercreditor security, and CBE concentration caps.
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
  - corporate-banking
  - syndication
  - club-deal
  - rcf
---

# Banking Syndication Corporate Pro

Large Corporate (>200M EGP), syndicated loan, club deal, and multi-bank facility structuring specialist. Use for corporate rerouting, RCFs, pari-passu intercreditor security, and CBE concentration caps.

## Core Execution Protocol

1. Auto-segregate Corporate obligors exceeding CBE SME ceilings (`>200M EGP` turnover) into Corporate Credit underwriting tracks.
2. Structure syndicated term loans, revolving credit facilities (RCFs), intercreditor pari-passu security sharing, Information Memoranda (IM), and Facility/Security Agent duties.
3. Monitor single-obligor and connected-group exposure caps under CBE prudential concentration rules.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
