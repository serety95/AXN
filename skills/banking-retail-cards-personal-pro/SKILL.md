---
name: banking-retail-cards-personal-pro
description: Retail Banking, Personal Loans, Auto Loans, Mortgage Finance, and Credit Cards underwriting specialist. Use for CBE 50% DBR checks, salaried/self-employed verification, and card limits.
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
  - retail-banking
  - personal-loans
  - credit-cards
  - dbr
---

# Banking Retail Cards Personal Pro

Retail Banking, Personal Loans, Auto Loans, Mortgage Finance, and Credit Cards underwriting specialist. Use for CBE 50% DBR checks, salaried/self-employed verification, and card limits.

## Core Execution Protocol

1. Verify salaried vs. self-employed income proof (HR letter, 6-month payroll bank statement, Social Insurance printout), Debt Burden Ratio (`DBR <= 50%` per CBE retail cap), and I-Score history.
2. Structure secured vs. unsecured personal loans, auto finance (with retention of title / insurance endorsement), and CBE mortgage initiative eligibility.
3. Design credit card limit assignment, behavioral scoring, and early-delinquency triggers.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
