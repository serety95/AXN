---
name: banking-pdpl-law151-privacy-pro
description: Egyptian Data Protection Law No. 151 of 2020 (PDPL) and CBE Banking Secrecy (Law 194/2020) privacy architect. Use for local-first zero-egress boundaries, PII redaction, and DPO compliance audits.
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
  - pdpl-151
  - privacy
  - banking-secrecy
  - zero-egress
---

# Banking Pdpl Law151 Privacy Pro

Egyptian Data Protection Law No. 151 of 2020 (PDPL) and CBE Banking Secrecy (Law 194/2020) privacy architect. Use for local-first zero-egress boundaries, PII redaction, and DPO compliance audits.

## Core Execution Protocol

1. Enforce strict local-first processing boundaries so customer PII (14-digit NIDs, IBANs, balances, CR extracts) never egresses to unauthorized external cloud endpoints.
2. Implement purpose limitation, lawful consent verification, retention/disposal schedules, and Shadow Protocol PII redaction across logs, UIs, and exports.
3. Verify Cross-Border Data Transfer controls and Data Protection Officer (DPO) audit trails.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
