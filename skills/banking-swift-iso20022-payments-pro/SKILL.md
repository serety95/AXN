---
name: banking-swift-iso20022-payments-pro
description: SWIFT MT/MX (ISO 20022), CBE RTGS, ACH, InstaPay/IPN payment rails, and Nostro/Vostro reconciliation specialist. Use for pacs.008/camt.053/MT103 validation and payment operations.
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
  - swift
  - iso20022
  - instapay
  - rtgs
  - payments
---

# Banking Swift Iso20022 Payments Pro

SWIFT MT/MX (ISO 20022), CBE RTGS, ACH, InstaPay/IPN payment rails, and Nostro/Vostro reconciliation specialist. Use for pacs.008/camt.053/MT103 validation and payment operations.

## Core Execution Protocol

1. Construct and validate ISO 20022 (`pacs.008`, `pacs.009`, `camt.053`, `pain.001`) and legacy SWIFT MT103/MT202/MT940 payment messages.
2. Implement sanctions screening hooks, beneficiary IBAN/account validation, idempotent reference tracking, and automated Nostro/Vostro break resolution.
3. Align domestic instant payment (IPN/InstaPay) and RTGS cut-off windows with liquidity management.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
