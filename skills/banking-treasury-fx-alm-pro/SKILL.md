---
name: banking-treasury-fx-alm-pro
description: Corporate Treasury, Foreign Exchange (FX), Hedging, Interest Rate Risk, and ALCO/FTP pricing specialist. Use for CBE Corridor/SOFR pricing, FX mismatch checks, and liquidity ladders.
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
  - treasury
  - fx
  - alm
  - alco
  - ftp
---

# Banking Treasury FX ALM Pro

Corporate Treasury, Foreign Exchange (FX), Hedging, Interest Rate Risk, and ALCO/FTP pricing specialist. Use for CBE Corridor/SOFR pricing, FX mismatch checks, and liquidity ladders.

## Core Execution Protocol

1. Structure spot/forward FX facilities (subject to CBE FX regulations), match facility currency to borrower cash-flow currency to prevent unhedged FX mismatch, and price facilities over CBE Corridor / SOFR using Funds Transfer Pricing (FTP).
2. Evaluate ALCO liquidity ratios, tenor maturity ladders, and floating-vs-fixed rate sensitivity.
3. Flag unhedged foreign-currency borrowing by EGP-only revenue earners as a high credit risk.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
