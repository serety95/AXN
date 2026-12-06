---
name: banking-gl-accounting-ifrs9-pro
description: Banking General Ledger accounting, IFRS 9 ECL engine, EIR fee amortization, and suspense reconciliation specialist. Use for debit/credit accounting entries and Stage 3 interest-in-suspense.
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
  - gl-accounting
  - ifrs9
  - eir
  - reconciliation
---

# Banking GL Accounting IFRS9 Pro

Banking General Ledger accounting, IFRS 9 ECL engine, EIR fee amortization, and suspense reconciliation specialist. Use for debit/credit accounting entries and Stage 3 interest-in-suspense.

## Core Execution Protocol

1. Define debit/credit accounting schemas (`STMT.ENTRY` / `CATEG.ENTRY`) for loan origination, Effective Interest Rate (EIR) fee amortization, accrued interest, Stage 3 interest-in-suspense, and ECL provisioning.
2. Enforce daily reconciliation between core subledgers, suspense/clearing accounts, and the General Ledger.
3. Audit stage migration rules (30/90 DPD backstops and qualitative SICR triggers).

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
