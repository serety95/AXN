---
name: banking-bidi-rtl-typography-pro
description: Unicode BiDi (UAX #9) mixed Arabic/English typography, tabular-numeral alignment, and zero-mojibake UI engineer. Use to stop number reversal in RTL banking tables, IBANs, and dates.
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
  - bidi
  - rtl
  - arabic-ui
  - typography
---

# Banking Bidi RTL Typography Pro

Unicode BiDi (UAX #9) mixed Arabic/English typography, tabular-numeral alignment, and zero-mojibake UI engineer. Use to stop number reversal in RTL banking tables, IBANs, and dates.

## Core Execution Protocol

1. Prevent digit reversal, parenthesis flipping, and slash misordering in mixed RTL/LTR banking tables, IBANs, dates, and currency amounts.
2. Enforce `font-variant-numeric: tabular-nums`, `IBM Plex Sans Arabic` + `JetBrains Mono` font stacks, and strict UTF-8 encoding hygiene.
3. Verify bidirectional layout parity across desktop and tablet underwriting screens.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
