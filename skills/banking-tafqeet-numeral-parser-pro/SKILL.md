---
name: banking-tafqeet-numeral-parser-pro
description: Deterministic Arabic Tafqeet-to-Numeric parser, Eastern/Western numeral normalizer, and financial unit reconciliation engine. Use to catch dropped OCR zeros in capital and loan amounts.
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
  - tafqeet
  - arabic-numerals
  - parser
  - validation
---

# Banking Tafqeet Numeral Parser Pro

Deterministic Arabic Tafqeet-to-Numeric parser, Eastern/Western numeral normalizer, and financial unit reconciliation engine. Use to catch dropped OCR zeros in capital and loan amounts.

## Core Execution Protocol

1. Parse complex written Arabic currency amounts (`فقط خمسة ملايين ومائتان وخمسون ألف جنيه مصري لا غير`) into exact numeric values and compare against OCR digit strings to catch dropped zeros.
2. Normalize Eastern Arabic-Indic digits (`٠-٩`), thousands separators (`٬`), and decimal points (`٫`) while preserving exact BiDi display runs.
3. Trigger `TAFQEET_MISMATCH` hard review whenever parsed text and numeric digits diverge.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
