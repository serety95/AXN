---
name: banking-sanctions-pep-screening-pro
description: Sanctions (UN, OFAC, EU, UK, Egypt), Politically Exposed Persons (PEP), and Adverse Media screening specialist. Use for false-positive homonym resolution and Senior Management PEP approval workflows.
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
  - sanctions
  - pep
  - ofac
  - aml-screening
---

# Banking Sanctions PEP Screening Pro

Sanctions (UN, OFAC, EU, UK, Egypt), Politically Exposed Persons (PEP), and Adverse Media screening specialist. Use for false-positive homonym resolution and Senior Management PEP approval workflows.

## Core Execution Protocol

1. Screen shareholders, board members, authorized signatories, UBOs, and key counterparties against UN, OFAC, EU, UK, and local Egyptian terrorist/sanctions lists.
2. Differentiate false-positive Arabic name homonyms using 14-digit NID, DOB, mother's name, and nationality before escalating true hits.
3. Enforce Senior Management approval, Source of Funds/Wealth verification, and ongoing monitoring for Domestic/Foreign PEPs.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
