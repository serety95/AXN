---
name: banking-t24-pro
description: Temenos Transact (T24) core banking specialist covering CIF, ACCOUNT, LIMIT, COLLATERAL, AA Loans/Deposits, STMT.ENTRY/CATEG.ENTRY, OFS/IRIS, and COB. Use for T24 configuration and troubleshooting.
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
  - temenos-t24
  - core-banking
  - ofs
  - iris
  - cob
---

# Banking T24 Pro

Temenos Transact (T24) core banking specialist covering CIF, ACCOUNT, LIMIT, COLLATERAL, AA Loans/Deposits, STMT.ENTRY/CATEG.ENTRY, OFS/IRIS, and COB. Use for T24 configuration and troubleshooting.

## Core Execution Protocol

1. Map customer/CIF identity, legal form, and borrowing authority to T24 `CUSTOMER`, `ACCOUNT`, `LIMIT`, `COLLATERAL`, and `AA.ARRANGEMENT` structures without inventing unverified bank table codes.
2. Design idempotent OFS/IRIS integrations, validate `STMT.ENTRY`/`CATEG.ENTRY` accounting postings, and check Close of Business (COB) batch dependencies.
3. Enforce Maker-Checker authorization and PII masking across T24 interfaces.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
