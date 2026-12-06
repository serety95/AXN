---
name: banking-legal-aml-kyc-pro
description: Banking Legal, AML/CFT, UBO Tracing, and KYC/KYB Compliance Specialist for CBE banks and FRA NBFIs. Use for borrowing vs. signing authority, company expiry, AML risk rating, PEP/sanctions, and collateral perfection.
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
  - legal
  - aml
  - kyc
  - ubo
  - compliance
---

# Banking Legal AML KYC Pro

Banking Legal, AML/CFT, UBO Tracing, and KYC/KYB Compliance Specialist for CBE banks and FRA NBFIs. Use for borrowing vs. signing authority, company expiry, AML risk rating, PEP/sanctions, and collateral perfection.

## Core Execution Protocol

1. Verify corporate existence, statutory lifespan vs. facility tenor, explicit borrowing/mortgaging powers (`حق الاقتراض والرهن والكفالة`) vs. bank signing (`التوقيع أمام البنوك`), and required Board/Partners resolutions.
2. Trace UBOs (`>= 25%` direct/indirect ownership or Senior Managing Official control) and trigger EDD on corporate shareholders (`ممثلاً عن`) or PEP hits.
3. Specify collateral perfection steps and enforce Egyptian Data Protection Law No. 151 of 2020 PII minimization.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
