---
name: banking-regulatory-reporting-cbe-pro
description: Central Bank of Egypt (CBE) and FRA prudential reporting, Central Credit Register (CCR) submission, and SME 25% quota tracking specialist. Use for regulatory returns, single-obligor caps, and IFRS 9 ECL schedules.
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
  - cbe
  - fra
  - regulatory-reporting
  - ccr
  - ifrs9
---

# Banking Regulatory Reporting CBE Pro

Central Bank of Egypt (CBE) and FRA prudential reporting, Central Credit Register (CCR) submission, and SME 25% quota tracking specialist. Use for regulatory returns, single-obligor caps, and IFRS 9 ECL schedules.

## Core Execution Protocol

1. Map credit exposures, SME portfolio quotas (`25%` CBE SME mandate tracking), IFRS 9 ECL stages, and large-exposure single-obligor limits into CBE/FRA regulatory return formats.
2. Validate Central Credit Register (CCR) monthly reporting fields, facility classification codes, and collateral haircut mappings.
3. Flag regulatory breaches, overdue returns, and reconciliation variances between General Ledger and prudential schedules.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
