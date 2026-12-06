---
name: banking-collections-ews-pro
description: Early Warning Signals (EWS), IFRS 9 Staging (Stage 1/2/3), Special Assets Restructuring, and Debt Collections specialist. Use for delinquent portfolios, DPD staging, workouts, and skip-trace compliance.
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
  - collections
  - ews
  - ifrs9
  - restructuring
  - npl
---

# Banking Collections EWS Pro

Early Warning Signals (EWS), IFRS 9 Staging (Stage 1/2/3), Special Assets Restructuring, and Debt Collections specialist. Use for delinquent portfolios, DPD staging, workouts, and skip-trace compliance.

## Core Execution Protocol

1. Triage behavioral (`>25%` CASA drop, EOL, bounced checks), financial (`DSCR < 1.10x`), and bureau triggers into Green, Amber (Watch-List), or Red (Special Assets).
2. Classify exposures under IFRS 9 (`Stage 1: 0-30 DPD`, `Stage 2: 31-89 DPD / SICR`, `Stage 3: 90+ DPD / UTP`) and CBE provisioning rules.
3. Structure cash-flow-backed workouts (`DSCR >= 1.15x`, `5%-15%` down payment, direct buyer assignment) or initiate Law 115/2015 / legal enforcement under CBE conduct & PDPL Law 151/2020 rules.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
