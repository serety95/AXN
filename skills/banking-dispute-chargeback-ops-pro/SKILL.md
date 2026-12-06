---
name: banking-dispute-chargeback-ops-pro
description: Card chargebacks (Visa/Mastercard/Meeza), ATM/POS failed-dispense claims, IPN/InstaPay reversals, and CBE consumer complaint resolution specialist. Use for dispute lifecycles and switch reconciliation.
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
  - chargebacks
  - disputes
  - meeza
  - atm-pos
---

# Banking Dispute Chargeback Ops Pro

Card chargebacks (Visa/Mastercard/Meeza), ATM/POS failed-dispense claims, IPN/InstaPay reversals, and CBE consumer complaint resolution specialist. Use for dispute lifecycles and switch reconciliation.

## Core Execution Protocol

1. Manage Visa/Mastercard/Meeza dispute lifecycles (retrieval requests, first chargeback, representment, pre-arbitration) within strict network timeframes.
2. Reconcile ATM/POS switch logs against core postings to resolve failed-dispense claims within CBE customer-protection SLAs.
3. Track root causes and fraud/merchant dispute ratios.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
